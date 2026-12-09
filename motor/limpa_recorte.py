"""Limpa a borda de um recorte (PNG com alfa): tira a franja da cor do fundo antigo e o serrilhado.

uso: /usr/bin/python3 limpa_recorte.py <recorte.png> [saida.png] [--choke 1] [--pena 0.8] [--lo 0.3 --hi 0.85]

1. descontamina: nos pixels de borda (alfa < 98%) e nos fios opacos da borda que pegaram o tom do fundo
   (medido na franja) troca a cor pela cor de dentro da pessoa mais próxima, então o halo roxo some do cabelo;
2. níveis do alfa (lo..hi) apertam a faixa semitransparente; choke come 1 px da borda (onde o Vision deixou o fundo grudado);
3. pena: suaviza a borda (desfaz o serrilhado da orelha e do cabelo);
4. ilhas: apaga manchas soltas pequenas e quase transparentes longe do corpo.
Precisa de numpy (o /usr/bin/python3 do macOS tem).
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image


def caixa(x, r):
    """Desfoque de caixa separável (r em px), bordas replicadas."""
    if r < 1:
        return x
    k = 2 * r + 1
    for eixo in (0, 1):
        p = np.pad(x, [(r + 1, r) if e == eixo else (0, 0) for e in range(2)], mode="edge")
        c = np.cumsum(p, axis=eixo, dtype=np.float64)
        if eixo == 0:
            x = (c[k:] - c[:-k]) / k
        else:
            x = (c[:, k:] - c[:, :-k]) / k
    return x


def gauss(x, sigma):
    r = max(1, int(round(sigma * 1.2)))
    for _ in range(3):
        x = caixa(x, r)
    return x


def minimo(a, r):
    """Erosão quadrada de raio r."""
    out = a.copy()
    h, w = a.shape
    p = np.pad(a, r, mode="edge")
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            out = np.minimum(out, p[r + dy:r + dy + h, r + dx:r + dx + w])
    return out


def limpa(src, dst, choke=1, pena=0.8, nivel=(0.3, 0.85)):
    im = Image.open(src).convert("RGBA")
    arr = np.asarray(im).astype(np.float64) / 255.0
    rgb, a = arr[..., :3], arr[..., 3]

    # 0. tom do fundo antigo, medido na franja semitransparente (ex.: papel violeta do estúdio).
    #    Fios opacos da borda que pegaram esse tom também são repintados com a cor de dentro.
    franja = (a > 0.03) & (a < 0.5)
    tinto = np.zeros_like(a, dtype=bool)
    if franja.sum() > 200:
        m = rgb[franja].mean(0)
        sat_m = (m.max() - m.min()) / max(m.max(), 1e-6)
        if sat_m > 0.12:  # fundo colorido (não preto, não cinza)
            opaco = (a >= 0.98).astype(np.float64)
            faixa = (opaco > 0) & (minimo(opaco, 6) < 1)  # 6 px de dentro da borda
            dir_m = (m - m.mean()) / (np.linalg.norm(m - m.mean()) + 1e-6)
            dev = rgb - rgb.mean(-1, keepdims=True)
            proj = (dev * dir_m).sum(-1)  # quanto o pixel puxa para o tom do fundo
            tinto = faixa & (proj > 0.035)

    # 1. descontaminação: cor de dentro, espalhada para a borda em várias escalas
    dentro = minimo((a >= 0.98).astype(np.float64), 2) * (~tinto)
    cor = rgb.copy()
    falta = (a < 0.98) | tinto
    feito = ~falta
    for s in (3, 8, 20, 50):
        den = gauss(dentro, s)
        ok = falta & ~feito & (den > 0.02)
        if ok.any():
            for c in range(3):
                num = gauss(rgb[..., c] * dentro, s)
                cor[..., c][ok] = (num[ok] / den[ok])
            feito |= ok
    rgb = np.where(falta[..., None], cor, rgb)

    # 2. aperta a faixa semitransparente larga do Vision (o brilho do fundo antigo em volta do cabelo)
    lo, hi = nivel
    a = np.clip((a - lo) / (hi - lo), 0, 1)
    # choke e 3. pena
    if choke:
        a = np.minimum(a, minimo(a, int(choke)))
    if pena:
        a = np.clip(gauss(a, pena), 0, 1) * (a > 0.01)

    # 4. ilhas: poeira quase transparente longe do corpo
    perto = gauss((arr[..., 3] >= 0.9).astype(np.float64), 12) > 0.01
    a = np.where(perto, a, 0)

    out = np.dstack([rgb, a])
    Image.fromarray((np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8)).save(dst, optimize=True)
    return dst


if __name__ == "__main__":
    argv, args, op = sys.argv[1:], [], {}
    while argv:
        x = argv.pop(0)
        if x.startswith("--"):
            op[x] = float(argv.pop(0))
        else:
            args.append(x)
    if not args:
        sys.exit(__doc__)
    src = Path(args[0])
    dst = Path(args[1]) if len(args) > 1 else src
    limpa(src, dst, choke=int(op.get("--choke", 1)), pena=op.get("--pena", 0.8),
          nivel=(op.get("--lo", 0.3), op.get("--hi", 0.85)))
    print(f"✓ borda limpa: {dst}")
