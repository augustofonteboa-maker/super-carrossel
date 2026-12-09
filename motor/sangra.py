#!/usr/bin/env python3
"""Foto de fundo sangrando: acha `pessoa {escala, x, y}` de cada slide com a foto cobrindo a tela inteira.

Regra (Augusto, 08/12): fora do papel da galeria, a foto de fundo NUNCA encolhe. Ela cobre a tela,
e a pessoa fica grande. O espaço do texto vem do vazio da própria cena. Se a cabeça bate no texto,
amplia e desce (escala > 1, y > 0). Se nem assim couber, a cena tem de ser gerada de novo já enquadrada.

uso: python3 motor/sangra.py <pasta> [--slide N] [--max 1.36] [--estende 400] [--grava]
  precisa de <pasta>/banca.json (rode motor/banca.py antes: dele saem as caixas do texto)
  --max    zoom máximo. Cena de 1080 px: 1.1 · de 1700 px: ~1.3 · de 2K (2271 px): ~1.6
  --estende N  deixa descer a pessoa até N px além do zoom: o topo da cena fica à mostra e o motor continua o
               próprio fundo por cima (fundo_ext ligado; só para cena com fundo liso no topo). Laterais e base sempre sangram.
               Com ele, a escolha é: menor zoom, depois a menor descida (cabeça logo a 64 px do texto).
  --grava  escreve a `pessoa` sugerida no slides.json (só nos slides que couberam)

Travas por slide (campos opcionais no slides.json):
  "manter": 1200        linha da cena (espaço de 1080 de largura) que tem de continuar na tela: o adereço de baixo
  "dedo": [Fx, Fy]      ponta do dedo na cena (espaço 1080); no CTA ela vai para a borda esquerda do selo
Topo da pessoa: >= 64 px abaixo do texto onde passa por baixo dele (54 da banca + 10 de margem), 40 px ao lado. Na capa, a cabeça
pode morder só os 40% de baixo da palavra gigante. Olhos <= 1000. Dedo: faixa de 80 px na beira esquerda do selo.
Motor (preso embaixo no centro): X' = 540 + (X-540)*escala + x*10.8 · Y' = 1350 - (1350-Y)*escala + y
Sangra quando escala >= 1, |x| <= 50*(escala-1) e 0 <= y <= 1350*(escala-1).
Precisa de numpy (o /usr/bin/python3 do macOS tem).
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

AQUI = Path(__file__).resolve().parent
TEXTO = {"numero", "titulo", "apoio", "rotulo", "destaque", "itens"}


def perfil(recorte):
    a = np.array(Image.open(recorte).convert("RGBA"))[:, :, 3] > 128
    k = 1080 / a.shape[1]
    a = a[::4, ::4]
    tem = a.any(axis=0)
    return np.arange(a.shape[1]) * 4 * k, tem, np.where(tem, a.argmax(axis=0) * 4 * k, 9999)


def olhos(foto):
    try:
        r = json.loads(subprocess.run(["swift", str(AQUI / "rosto.swift"), str(foto)], capture_output=True, text=True).stdout)
        f = max(r["rostos"], key=lambda z: z["w"])
        return f["olhos_y"] * 1080 / r["w"]
    except Exception:
        return None


def caixas(medida):
    """caixas de tinta [x0, y0, x1, y1] do texto (sem moldura, marca, gigante e selo) e da palavra gigante."""
    tx, gg, acao = [], [], []
    for i in medida["itens"]:
        x, y, w, h = i["tinta"]
        if i["papel"] in TEXTO:
            tx.append((x, y, x + w, y + h))
        elif i["papel"] == "gigante":
            gg.append((x, y, x + w, y + h))
        elif i["papel"] == "acao":
            acao.append((x, y, x + w, y + h))
    return tx, gg, acao


def livre(Xp, Tp, tem, boxes, folga_y=54, folga_x=40):
    for x0, y0, x1, y1 in boxes:
        sob = tem & (Xp >= x0 - folga_x) & (Xp <= x1 + folga_x)
        if sob.any() and Tp[sob].min() < y1 + folga_y:
            return False
    return True


def resolve(recorte, texto, gigante=(), olho=None, manter=None, dedo=None, smax=1.36, estende=0):
    cols, tem, topo = perfil(recorte)
    # a cabeça pode morder só os 40% de baixo da palavra gigante
    gg = [(x0, y0, x1, y0 + 0.6 * (y1 - y0) - 54) for x0, y0, x1, y1 in gigante]
    for s in np.arange(1.0, smax + 1e-6, 0.02):
        xr = 50 * (s - 1)
        if dedo:  # a ponta do dedo pode cair numa faixa de 80 px na beira esquerda do selo
            Fx, Fy, Tx, Ty = dedo
            cand = [((tx - 540 - (Fx - 540) * s) / 10.8, Ty - 1350 + (1350 - Fy) * s) for tx in np.arange(Tx - 40, Tx + 41, 10)]
        else:
            cand = [(xp, y) for y in np.arange(0, 1350 * (s - 1) + estende + 1e-6, 5) for xp in np.arange(-xr, xr + 1e-6, 0.5)]
        boas = []
        for xp, y in cand:
            if abs(xp) > xr + 1e-6 or y < -1e-6 or y > 1350 * (s - 1) + estende + 1e-6:
                continue
            Xp = 540 + (cols - 540) * s + xp * 10.8
            Tp = 1350 - (1350 - topo) * s + y
            # 64 = mínimo da banca (54) + 10 de margem: a conta para no limite, e no limite o olho lê "encostado"
            if not livre(Xp, Tp, tem, texto, folga_y=64) or not livre(Xp, Tp, tem, gg, folga_y=54, folga_x=0):
                continue
            oy = 1350 - (1350 - olho) * s + y if olho else 860
            if oy > 1000:  # cabeça grande (~25%) desce a linha dos olhos
                continue
            if manter is not None and 1350 - (1350 - manter) * s + y > 1320:
                continue
            exp = max(0.0, y - 1350 * (s - 1))
            boas.append(((exp, abs(xp)) if estende else (abs(oy - 860), abs(xp)), 0, dict(escala=round(float(s), 2), x=round(float(xp), 1), y=int(round(y))), round(float(oy))))
        if boas:
            b = min(boas, key=lambda z: z[0])
            return b[2], b[3]
    return None


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    pasta = Path(args[0]).resolve()
    op = sys.argv
    so = int(op[op.index("--slide") + 1]) if "--slide" in op else None
    smax = float(op[op.index("--max") + 1]) if "--max" in op else 1.36
    estende = float(op[op.index("--estende") + 1]) if "--estende" in op else 0
    cj = json.loads((pasta / "slides.json").read_text(encoding="utf-8"))
    bj = pasta / "banca.json"
    if not bj.exists():
        sys.exit("✗ falta banca.json: rode motor/banca.py <pasta> antes (as caixas do texto saem dele)")
    med = json.loads(bj.read_text(encoding="utf-8"))["medidas"]
    if cj.get("look") == "galeria":
        print("look galeria: a pessoa é recorte no papel, não foto de fundo; nada a fazer")
        return
    mudou = False
    for n, s in enumerate(cj["slides"], 1):
        if (so and n != so) or not s.get("foto") or s.get("impresso") or s.get("sem_foto"):
            continue
        rec = s.get("recorte")
        if not rec or str(n) not in med:
            print(f"s{n:02d} sem recorte ou sem medida: pulei")
            continue
        foto, rec = (pasta / s["foto"]).resolve(), (pasta / rec).resolve()
        texto, gig, acao = caixas(med[str(n)])
        dedo = None
        if s.get("dedo") and acao:
            ax = min(a[0] for a in acao); ay = (min(a[1] for a in acao) + max(a[3] for a in acao)) / 2
            dedo = (s["dedo"][0], s["dedo"][1], ax - 70, ay)
        r = resolve(rec, texto, gig, olhos(foto), s.get("manter"), dedo, smax, s.get("estende", estende))
        atual = s.get("pessoa")
        if r:
            print(f"s{n:02d} {Path(s['foto']).name:24} atual {atual} → pessoa {r[0]} · olhos em {r[1]}")
            if "--grava" in op:
                s["pessoa"] = r[0]
                s.pop("cor_fundo", None)
                s.pop("fundo_ext", None)
                mudou = True
        else:
            lim = max([b[3] + 54 for b in texto] + [b[1] + 0.6 * (b[3] - b[1]) for b in gig] + [0])
            print(f"s{n:02d} {Path(s['foto']).name:24} NÃO CABE até {smax}×: gere a cena de novo com o topo do cabelo em "
                  f"~{lim / 13.5 + 2:.0f}% da altura e a cabeça com ~25% (referencias/diagramacao.md §5)")
    if mudou:
        (pasta / "slides.json").write_text(json.dumps(cj, ensure_ascii=False, indent=1), encoding="utf-8")
        print("✓ slides.json gravado")


if __name__ == "__main__":
    main()
