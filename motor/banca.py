#!/usr/bin/env python3
"""super-carrossel · banca técnica: mede cada slide já desenhado e aponta erro de leitura e de acabamento.

Uso: python3 banca.py <pasta-do-carrossel> [--slide N]
Lê <pasta>/html/slide-NN.html (feitos pelo `super.py desenhar`). Grava na pasta:
  banca.md     relatório por slide (✖ erro · ⚠ aviso · nota técnica 0–10)
  banca.json   as medidas
  banca/       cada slide com os problemas marcados (vermelho = erro, laranja = aviso)
  celular.jpg  todos os slides no tamanho real do feed (390 px de largura)

O que mede (tudo no PNG de verdade, não no código):
  contraste    texto × o que está atrás dele (o slide fotografado SEM o texto), pior 10% dos pixels
  fundo        fundo agitado atrás de texto pequeno
  pessoa       texto pequeno em cima da pessoa (o recorte fotografado sozinho); a moldura fixa na roupa lisa e legível é só aviso
  margem       texto a menos de 48 px da borda (gigante e marca d'água podem sangrar)
  encosto      blocos de texto se tocando ou a menos de 14 px
  celular      tamanho do texto no feed (1080 → 390 px): abaixo de 24 px no slide é erro, abaixo de 30 é aviso
  linhas       título com a 1ª linha muito maior que a 2ª, ou última linha com uma palavra sozinha
  escala       palavra dominante menos de 3× maior que o texto de apoio; tamanhos e famílias demais
  palavras     capa com mais de 14 palavras, miolo com mais de 32
  sangra       foto de fundo encolhida ou com borda à mostra (fora da galeria): a foto cobre a tela, escala >= 1
Erro derruba 2 pontos da nota; aviso, 0,5. Saída 2 quando sobra erro.
"""
import json
import os
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

AQUI = Path(__file__).resolve().parent
COFRE = Path(os.environ.get("CARROSSEL_MACHINE",
                            "~/Cofres/Agency-Machine/.claude/skills/carrossel-machine")).expanduser()
sys.path.insert(0, str(COFRE / "motor"))
sys.path.insert(0, str(AQUI))
import super as sp  # noqa: E402  (aplica os remendos do invólucro: PNG pintado, glob sem "._")
cm = sp.cm

W, H = 1080, 1350
FEED = 390
# grade do motor revista (5ª versão): margens 90/180/108, 6 colunas 135+18, 6 linhas 162+18
MARGEM = 90
COLUNAS = [90 + k * 153 for k in range(6)]          # 90 243 396 549 702 855
LINHAS = [180 + k * 180 for k in range(6)]          # 180 360 540 720 900 1080 (pendurar)
FINS = [342 + k * 180 for k in range(6)]            # 342 522 702 882 1062 1242 (sentar)

COLETA = r"""
(() => {
  const papelDe = (el) => {
    if (el.closest('.rv-marca')) return 'marca';
    if (el.closest('.rv-gig, .rv-mon, .rv-aspas')) return 'gigante';
    if (el.closest('.rv-sig, .rv-quadro, .rv-arrasta, .rv-meta, [data-papel="meta"]')) return 'meta';
    const z = el.closest('[data-zona]');
    if (z) {
      if (el.closest('.rv-apoio')) return 'apoio';
      if (el.closest('.rv-acao, .rv-coment')) return 'acao';
      if (el.closest('.rv-num')) return 'numero';
      return z.dataset.zona || 'texto';
    }
    return 'outro';
  };
  const itens = [];
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = tw.nextNode())) {
    const t = n.textContent.replace(/\s+/g, ' ').trim();
    if (!t) continue;
    const el = n.parentElement;
    if (!el || el.closest('script,style')) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    let op = 1, e = el;
    while (e && e !== document.documentElement) { op *= parseFloat(getComputedStyle(e).opacity || 1); e = e.parentElement; }
    if (op < 0.05) continue;
    const r = document.createRange(); r.selectNodeContents(n);
    const rects = [...r.getClientRects()].filter(q => q.width > 1 && q.height > 1)
      .map(q => [Math.round(q.left), Math.round(q.top), Math.round(q.width), Math.round(q.height)]);
    if (!rects.length) continue;
    const fs = parseFloat(cs.fontSize);
    const bb = el.getBoundingClientRect();
    const esc = el.offsetHeight > 0 ? bb.height / el.offsetHeight : 1;
    const preenche = cs.webkitTextFillColor || cs.color;
    el.dataset.bancaPapel = papelDe(el);
    const fx = !!el.closest('[class*="rv-fx-"]');
    const pilha = !!el.closest('.rv-l');
    itens.push({ t, papel: papelDe(el), fx, pilha, fs: Math.round(fs * (isFinite(esc) && esc > 0 ? esc : 1)),
                 ff: cs.fontFamily.split(',')[0].replace(/["']/g, '').trim(), fw: cs.fontWeight,
                 cor: preenche, op: Math.round(op * 100) / 100, rects });
  }
  const blocos = [...document.querySelectorAll('[data-zona]')].map(z => {
    const b = z.getBoundingClientRect();
    return { papel: z.dataset.zona, r: [Math.round(b.left), Math.round(b.top), Math.round(b.width), Math.round(b.height)] };
  });
  const titulos = [...document.querySelectorAll('.rv-tit')].map(t => {
    const pilha = t.querySelectorAll('.rv-l').length > 0;
    const r = document.createRange(); r.selectNodeContents(t);
    const fr = [...r.getClientRects()].filter(q => q.width > 2 && q.height > 2);
    const linhas = [];
    fr.forEach(q => {
      const l = linhas.find(x => Math.abs(x.y - (q.top + q.height / 2)) < q.height * 0.45);
      if (l) { l.x0 = Math.min(l.x0, q.left); l.x1 = Math.max(l.x1, q.right); }
      else linhas.push({ y: q.top + q.height / 2, x0: q.left, x1: q.right });
    });
    linhas.sort((a, b) => a.y - b.y);
    return { pilha, texto: t.textContent.replace(/\s+/g, ' ').trim(), larguras: linhas.map(l => Math.round(l.x1 - l.x0)) };
  });
  const ret = (el) => { if (!el) return null; const r = el.getBoundingClientRect(); return [r.left, r.top, r.width, r.height].map(v => Math.round(v * 10) / 10); };
  const grade = [...document.querySelectorAll('[data-zona]')].map(z => ({
    papel: z.dataset.zona, grade: z.dataset.grade || '', ancora: z.classList.contains('rv-z-base') ? 'base' : 'topo', r: ret(z),
    kids: [...z.children].filter(c => c.offsetWidth || c.offsetHeight).map(c => ({ cls: String(c.className), r: ret(c), al: getComputedStyle(c).textAlign }))
  }));
  const tit = document.querySelector('.rv-tit');
  const sistema = { tit: tit ? parseFloat(getComputedStyle(tit).fontSize) : null, titCls: tit ? String(tit.className) : '',
    titR: ret(tit), numR: ret(document.querySelector('.rv-num')) };
  return { itens, blocos, titulos, grade, sistema, temPessoa: !!document.querySelector('.rv-pessoa'),
           claro: !!document.querySelector('.rv-claro') };
})()
"""

APAGA = ("color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;"
         "-webkit-text-stroke-color:transparent!important;text-decoration-color:transparent!important;"
         "caret-color:transparent!important")


def so_grupo(papel=None):
    """deixa visível só o texto do grupo `papel` (None = nenhum texto)."""
    sel = "[data-banca-papel]" + (f':not([data-banca-papel="{papel}"])' if papel else "")
    css = f"{sel},{sel}::before,{sel}::after{{{APAGA}}}"
    return ("(() => { document.getElementById('banca-grupo')?.remove();"
            "const st = document.createElement('style'); st.id = 'banca-grupo';"
            f"st.textContent = {json.dumps(css)}; document.head.appendChild(st);"
            "return new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => r(1)))); })()")


SO_PESSOA = r"""
(() => {
  document.getElementById('banca-grupo')?.remove();
  // slide sem recorte na composição mas com recorte da cena: põe no lugar da foto só para medir
  if (!document.querySelector('.rv-pessoa') && window.SC && SC.X && SC.X.recorte) {
    const f = document.querySelector('.rv-fundo'), rv = document.querySelector('.rv');
    if (f && rv) { const im = document.createElement('img'); im.className = 'rv-pessoa'; im.src = SC.X.recorte;
      im.setAttribute('style', f.getAttribute('style') || ''); rv.appendChild(im); }
  }
  const st = document.createElement('style'); st.id = 'banca-pessoa';
  st.textContent = `html,body{background:#fff!important} body *{visibility:hidden!important}
    .rv-pessoa{visibility:visible!important;filter:brightness(0)!important;opacity:1!important}`;
  document.head.appendChild(st);
  const im = document.querySelector('.rv-pessoa');
  if (!im) return 0;
  return (im.decode ? im.decode() : Promise.resolve()).catch(() => 0)
    .then(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => r(1)))));
})()
"""


def lum_rgb(r, g, b):
    def c(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * c(r) + 0.7152 * c(g) + 0.0722 * c(b)


def cor_css(s):
    s = (s or "").strip()
    if s.startswith("color(srgb"):
        p = s[s.index("srgb") + 4:s.index(")")].replace("/", " ").split()
        v = [float(x) * 255 for x in p[:3]] + ([float(p[3])] if len(p) > 3 else [])
    elif s.startswith("rgb"):
        p = s[s.index("(") + 1:s.index(")")].replace("/", ",").replace(" ", ",").split(",")
        v = [float(x) for x in p if x.strip()]
    else:
        return None
    if len(v) >= 4 and v[3] < 0.15:
        return None
    return v[:3]


def pixels(img):
    f = getattr(img, "get_flattened_data", None)
    return list(f() if f else img.getdata())


def recorta(img, r, pad=0):
    x, y, w, h = r
    x0, y0 = max(0, x - pad), max(0, y - pad)
    x1, y1 = min(W, x + w + pad), min(H, y + h + pad)
    if x1 <= x0 or y1 <= y0:
        return None
    return img.crop((x0, y0, x1, y1))


def mede_fundo(fundo_l, r, cor):
    """contraste (pior 10% e mediana) e agitação do fundo dentro do retângulo."""
    reg = recorta(fundo_l, r)
    if reg is None:
        return None
    reg = reg.resize((max(1, reg.width // 3), max(1, reg.height // 3)))
    px = pixels(reg)
    if not px:
        return None
    lt = lum_rgb(*cor)
    lums = sorted(lum_rgb(*p[:3]) for p in px)
    crs = sorted((max(lt, lb) + 0.05) / (min(lt, lb) + 0.05) for lb in lums)
    media = sum(lums) / len(lums)
    desvio = (sum((v - media) ** 2 for v in lums) / len(lums)) ** 0.5
    return {"p10": round(crs[len(crs) // 10], 2), "med": round(crs[len(crs) // 2], 2), "agita": round(desvio, 3)}


def cobertura(masc, r):
    reg = recorta(masc, r)
    if reg is None:
        return 0
    reg = reg.resize((max(1, reg.width // 4), max(1, reg.height // 4)))
    px = pixels(reg)
    return sum(1 for v in px if v < 100) / max(1, len(px))


def inter(a, b, folga=0):
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    dx = min(ax + aw + folga, bx + bw + folga) - max(ax - folga, bx - folga)
    dy = min(ay + ah + folga, by + bh + folga) - max(ay - folga, by - folga)
    return dx > 0 and dy > 0


def mascara(grupo, fundo):
    """onde o slide com só este grupo de texto difere do slide sem texto nenhum."""
    return ImageChops.difference(grupo.convert("RGB"), fundo.convert("RGB")).convert("L").point(lambda v: 255 if v > 38 else 0)


def tinta(masc, r):
    """caixa da tinta de verdade dentro do retângulo (não a caixa da letra)."""
    x, y, w, h = r
    x0, y0, x1, y1 = max(0, x - 6), max(0, y - 6), min(W, x + w + 6), min(H, y + h + 6)
    if masc is None or x1 <= x0 or y1 <= y0:
        return None
    bb = masc.crop((x0, y0, x1, y1)).getbbox()
    if not bb:
        return None
    return [x0 + bb[0], y0 + bb[1], bb[2] - bb[0], bb[3] - bb[1]]


def uniao(rs):
    x0 = min(r[0] for r in rs); y0 = min(r[1] for r in rs)
    x1 = max(r[0] + r[2] for r in rs); y1 = max(r[1] + r[3] for r in rs)
    return [x0, y0, x1 - x0, y1 - y0]


def julga(n, d, fundo, masc, grupos, capa=False):
    erros, avisos, marcas = [], [], []

    def erro(msg, r=None):
        erros.append(msg)
        if r: marcas.append((r, "#ff1f3d"))

    def aviso(msg, r=None):
        avisos.append(msg)
        if r: marcas.append((r, "#ff9d00"))

    fundo_rgb = fundo.convert("RGB")
    itens = [i for i in d["itens"] if i["papel"] != "marca"]
    for i in itens:
        tt = [t for t in (tinta(grupos.get(i["papel"]), r) for r in i["rects"]) if t]
        i["tintas"] = tt
        i["tinta"] = uniao(tt) if tt else None
    texto_util = [i for i in itens if i["papel"] not in ("meta",)]
    # ---- por trecho de texto
    for i in itens:
        cor = cor_css(i["cor"])
        caixa = uniao(i["rects"])
        ink = i["tinta"]
        rotulo = f'"{i["t"][:28]}"'
        pequeno = i["fs"] < 44 and i["papel"] != "gigante"
        # celular
        if i["papel"] not in ("gigante",):
            lim_e, lim_a = (16, 19) if i["papel"] == "meta" else (24, 30)
            if i["fs"] < lim_e:
                erro(f'{rotulo} com {i["fs"]} px vira {i["fs"] * FEED / W:.0f} pt no feed: ilegível', caixa)
            elif i["fs"] < lim_a:
                aviso(f'{rotulo} com {i["fs"]} px ({i["fs"] * FEED / W:.1f} pt no feed): no limite da leitura', caixa)
        # contraste
        if cor:
            m = mede_fundo(fundo_rgb, caixa, cor)
            if m:
                i["contraste"] = m
                if i["papel"] == "gigante":
                    if m["med"] < 1.35:
                        aviso(f'{rotulo} (gigante) quase some no fundo (contraste {m["med"]})', caixa)
                elif pequeno:
                    if m["p10"] < 3:
                        erro(f'{rotulo}: contraste {m["p10"]} (pede 4,5)', caixa)
                    elif m["p10"] < 4.5:
                        aviso(f'{rotulo}: contraste {m["p10"]} (pede 4,5)', caixa)
                    if m["agita"] > 0.16:
                        aviso(f'{rotulo}: fundo agitado atrás de texto pequeno ({m["agita"]})', caixa)
                else:
                    if m["p10"] < 2:
                        erro(f'{rotulo}: contraste {m["p10"]} (pede 3)', caixa)
                    elif m["p10"] < 3:
                        aviso(f'{rotulo}: contraste {m["p10"]} (pede 3)', caixa)
        # pessoa
        if masc is not None and i["papel"] != "gigante" and ink:
            c = cobertura(masc, ink)
            i["sobre_pessoa"] = round(c, 2)
            ct = i.get("contraste") or {}
            if pequeno and c > 0.06 and i["papel"] == "meta" and ct.get("p10", 0) >= 4.5 and ct.get("agita", 1) <= 0.16:
                # moldura fixa (Arrasta, @, contador) não foge da pessoa grande que sangra: na roupa lisa e legível, só aviso
                aviso(f'{rotulo} passa na roupa da pessoa ({c:.0%}), legível (contraste {ct["p10"]}, fundo calmo)', caixa)
            elif pequeno and c > 0.06:
                erro(f'{rotulo} em cima da pessoa ({c:.0%} da área)', caixa)
            elif not pequeno and c > 0.22:
                aviso(f'{rotulo} cobre a pessoa ({c:.0%} da área)', caixa)
        # margem
        if i["papel"] not in ("gigante",) and ink:
            x, y, w, h = ink
            if x < 48 or y < 44 or x + w > W - 48 or y + h > H - 44:
                erro(f'{rotulo} fora da margem segura (48 px)', ink)
    # ---- encosto entre grupos, no pixel
    nomes = [g for g in grupos if g not in ("marca",)]
    largas = {}
    for g in nomes:
        pq = grupos[g].resize((W // 2, H // 2))
        largas[g] = pq.filter(ImageFilter.MaxFilter(7)).resize((W, H))
    for a in range(len(nomes)):
        for b in range(a + 1, len(nomes)):
            ga, gb = nomes[a], nomes[b]
            toca = ImageChops.multiply(grupos[ga], grupos[gb]).getbbox()
            if toca:
                r = [toca[0], toca[1], toca[2] - toca[0], toca[3] - toca[1]]
                if "gigante" in (ga, gb):
                    aviso(f'{ga} passa por cima de {gb}', r)
                else:
                    erro(f'{ga} encosta em {gb}', r)
                continue
            if "gigante" in (ga, gb) or not ({ga, gb} & {"apoio", "acao", "meta"}):
                continue
            perto = ImageChops.multiply(largas[ga], grupos[gb]).getbbox()
            if perto:
                aviso(f'{ga} a menos de 14 px de {gb}', [perto[0], perto[1], perto[2] - perto[0], perto[3] - perto[1]])
    # ---- entrelinha do título no pixel: a tinta de uma linha não pode chegar a menos de 8 px da de baixo (9 é a Anton apertada de cartaz, ok)
    # (banca visual 09/12: "é IA" encostando em "IA boa" passou batido; acento de maiúscula e descendente são o caso comum)
    mt = grupos.get("titulo")
    if mt is not None:
        rs = sorted((r for i in itens if i["papel"] == "titulo" and not i.get("fx") for r in i["rects"]), key=lambda r: r[1] + r[3] / 2)
        linhas = []
        for r in rs:
            c = r[1] + r[3] / 2
            if linhas and abs(linhas[-1]["c"] - c) < r[3] * 0.45:
                L = linhas[-1]; L["x0"] = min(L["x0"], r[0]); L["x1"] = max(L["x1"], r[0] + r[2])
            else:
                linhas.append({"c": c, "x0": r[0], "x1": r[0] + r[2]})
        for a_, b_ in zip(linhas, linhas[1:]):
            x0, x1 = int(max(a_["x0"], b_["x0"])), int(min(a_["x1"], b_["x1"]))
            y0, y1 = int(a_["c"]), int(b_["c"])
            if x1 - x0 < 20 or y1 - y0 < 20:
                continue
            band = mt.crop((x0, y0, x1, y1))
            bw, bh = band.size
            px = band.load()
            menor = None
            for x in range(0, bw, 2):
                if not px[x, 0] or not px[x, bh - 1]:
                    continue
                top = 0
                while top < bh and px[x, top]:
                    top += 1
                bot = bh - 1
                while bot >= 0 and px[x, bot]:
                    bot -= 1
                g = max(0, bot - top + 1)
                menor = g if menor is None else min(menor, g)
            if menor is not None and menor < 8:
                (erro if menor == 0 else aviso)(f'linhas do título {"encostam" if menor == 0 else f"a {menor} px uma da outra"}: abra a entrelinha (campo "entrelinha": 122)',
                                                [x0, y0, x1 - x0, y1 - y0])
    # ---- linhas do título
    for t in d["titulos"]:
        L = t["larguras"]
        if t["pilha"] or len(L) < 2:
            continue
        if L[0] > 1.6 * L[1]:
            aviso(f'título "{t["texto"][:30]}": 1ª linha {L[0] / L[1]:.1f}× a 2ª (equilibrar)')
        if L[-1] < 0.3 * max(L):
            aviso(f'título "{t["texto"][:30]}": última linha muito curta (viúva)')
    # ---- escala, tamanhos, famílias, palavras
    base = [i for i in texto_util if not i.get("fx") and not i.get("pilha")]
    pil = [i["fs"] for i in texto_util if i.get("pilha")]
    tamanhos = sorted({round(i["fs"] / 6) * 6 for i in base} | ({round(max(pil) / 6) * 6} if pil else set()))
    grandes = [i["fs"] for i in texto_util if i["papel"] in ("titulo", "gigante", "numero")]
    apoios = [i["fs"] for i in texto_util if i["papel"] in ("apoio",)]
    if grandes and apoios and max(grandes) < 3 * max(apoios):
        aviso(f'pouca escala: maior texto {max(grandes)} px só {max(grandes) / max(apoios):.1f}× o apoio')
    if len(tamanhos) > 5:
        aviso(f'{len(tamanhos)} tamanhos de letra diferentes (máx. 5)')
    familias = {i["ff"] for i in texto_util if not i.get("fx")}
    if len(familias) > 3:
        aviso(f'{len(familias)} famílias no slide ({", ".join(sorted(familias))})')
    palavras = sum(len(i["t"].split()) for i in texto_util if i["papel"] != "gigante")
    if capa and palavras > 14:
        aviso(f'capa com {palavras} palavras (forte: 5–12)')
    elif not capa and palavras > 32:
        aviso(f'{palavras} palavras no slide (máx. 32)')
    # ---- grade (referencias/diagramacao.md): coluna, linha de pendurar/sentar, alinhamento, margem da grade
    for z in d.get("grade", []):
        if not z["kids"]:
            continue
        x = z["r"][0]
        if min(abs(x - c) for c in COLUNAS) > 2:
            erro(f'bloco "{z["papel"]}" fora das colunas da grade (x = {x:.0f}; colunas em {COLUNAS})', [int(x), int(z["r"][1]), 40, 40])
        if z["ancora"] == "topo":
            topo = z["kids"][0]["r"][1]
            if min(abs(topo - y) for y in LINHAS) > 3:
                erro(f'bloco "{z["papel"]}" não pendura numa linha da grade (topo da maiúscula em y = {topo:.0f})', [int(x), int(topo), 300, 8])
        else:
            k = z["kids"][-1]["r"]
            fim = k[1] + k[3]
            if min(abs(fim - y) for y in FINS) > 3:
                erro(f'bloco "{z["papel"]}" não senta numa linha da grade (base em y = {fim:.0f})', [int(x), int(fim) - 8, 300, 8])
        for k in z["kids"]:
            if k["al"] not in ("left", "start", "-webkit-left"):
                erro(f'texto alinhado {k["al"]} no bloco "{z["papel"]}": na grade, tudo alinha à esquerda', [int(k["r"][0]), int(k["r"][1]), int(k["r"][2]), int(k["r"][3])])
    for i in itens:
        if i["papel"] in ("gigante", "meta", "marca") or not i.get("tinta") or i.get("fx"):
            continue
        x, y, w, h = i["tinta"]
        if x < MARGEM - 12 or x + w > W - MARGEM + 12:
            aviso(f'"{i["t"][:24]}" passa da margem da grade ({MARGEM} px)', i["tinta"])
    nota = max(0.0, 10 - 2 * len(erros) - 0.5 * len(avisos))
    return {"slide": n, "nota": nota, "erros": erros, "avisos": avisos, "palavras": palavras,
            "tamanhos": tamanhos, "familias": sorted(familias)}, marcas


def sangra_confere(pasta, n, r):
    """Foto de fundo sangra e nunca encolhe (Augusto, 08/12): fora do papel da galeria, a foto cobre a tela inteira.
    Com o motor preso embaixo no centro, isso é escala >= 1, |x| <= 50*(escala-1) % e 0 <= y <= 1350*(escala-1)."""
    try:
        cj = json.loads((pasta / "slides.json").read_text(encoding="utf-8"))
        s = cj["slides"][n - 1]
    except Exception:
        return
    if cj.get("look") == "galeria" or not s.get("foto") or s.get("impresso") or s.get("sem_foto"):
        return
    pe = s.get("pessoa") or {}
    e, x, y = float(pe.get("escala", 1)), float(pe.get("x", 0)), float(pe.get("y", 0))
    # em cima, o fundo liso da cena pode continuar (o motor o estende, fundo_ext); com cor chapada vira faixa
    topo_ok = y <= 1350 * (e - 1) + 0.5 or s.get("fundo_ext", True) is not False
    if e < 0.999 or abs(x) > 50 * (e - 1) + 0.05 or y < -0.5 or not topo_ok:
        r["erros"].append(f"foto de fundo encolhida ou com borda à mostra (escala {e:g}, x {x:g}, y {y:g}): a foto sangra nas "
                          f"laterais e embaixo, escala ≥ 1 com |x| ≤ {50 * max(e - 1, 0):.1f} e y ≥ 0; em cima só o próprio fundo "
                          "da cena continua (fundo_ext ligado); rode motor/sangra.py ou gere a cena já enquadrada")
        r["nota"] = max(0.0, 10 - 2 * len(r["erros"]) - 0.5 * len(r["avisos"]))


def confere_sistema(pasta, medidas, pngs):
    """O que precisa ser igual em todo o carrossel: eixos, linha do título, tamanho do título, lugar do número, plano da pessoa."""
    erros, avisos, info = [], [], []
    ns = sorted(medidas)
    if len(ns) < 2:
        return {"erros": erros, "avisos": avisos, "info": info}
    miolo = ns[1:-1] if len(ns) > 2 else ns
    tits = {n: next((z for z in medidas[n].get("grade", []) if z["papel"] == "titulo" and z["kids"]), None) for n in ns}
    eixos = sorted({round(z["r"][0]) for z in tits.values() if z})
    if len(eixos) > 3:
        erros.append(f"{len(eixos)} eixos de texto no carrossel ({eixos}): use 1, no máximo 2")
    elif len(eixos) > 2:
        avisos.append(f"{len(eixos)} eixos de texto no carrossel ({eixos}): o forte é 1, no máximo 2")
    base = [n for n in miolo if tits.get(n) and tits[n]["ancora"] == "base"]
    topo = [n for n in miolo if tits.get(n) and tits[n]["ancora"] == "topo"]
    if base and topo and len(base) > 1:
        avisos.append(f"o título muda de zona no miolo (embaixo nos slides {base}): uma zona só, a outra no máximo uma vez")
    alturas = sorted({round(tits[n]["kids"][0]["r"][1]) for n in topo})
    if len(alturas) > 1:
        avisos.append(f"o título pendura em {len(alturas)} alturas no miolo ({alturas}): o forte é uma linha só")
    tam = {n: medidas[n]["sistema"]["tit"] for n in ns if medidas[n].get("sistema", {}).get("tit") and "rv-tit-capa " not in medidas[n]["sistema"]["titCls"] + " "}
    if len(set(round(v) for v in tam.values())) > 1:
        erros.append(f"o tamanho do título muda entre slides ({ {n: round(v) for n, v in tam.items()} }): um tamanho só")
    offs = set()
    for n in ns:
        sm = medidas[n].get("sistema", {})
        if sm.get("numR") and sm.get("titR"):
            nr, tr = sm["numR"], sm["titR"]
            offs.add((round(nr[0] - tr[0]), round(tr[1] - (nr[1] + nr[3]))))
    if len(offs) > 1:
        erros.append(f"o número da lista muda de lugar em relação ao título ({sorted(offs)}): sempre no mesmo lugar")
    # páginas só de texto (linha-editorial.md): cada uma precisa de uma jogada tipográfica, e no carrossel misto
    # não passam de 2 seguidas (o ritmo foto/página é o que faz o misto respirar)
    try:
        sl = json.loads((pasta / "slides.json").read_text(encoding="utf-8")).get("slides", [])
    except Exception:
        sl = []
    if sl:
        texto = [k + 1 for k, s in enumerate(sl) if not s.get("foto") and not s.get("impresso")]
        jogada = ("monumento", "indice", "riscado", "gigante", "arte", "degraus", "ponte")
        sem = [k for k in texto if not any(sl[k - 1].get(c) for c in jogada) and sl[k - 1].get("pagina") != "citacao"]
        if sem:
            avisos.append(f"página só de texto sem jogada tipográfica nos slides {sem}: a letra é a imagem "
                          "(monumento, citação, sumário, verbete, revisão, gigante ou tratamento de arte)")
        if texto and len(texto) < len(sl):
            seq, maior = 1, 1
            for a_, b_ in zip(texto, texto[1:]):
                seq = seq + 1 if b_ == a_ + 1 else 1
                maior = max(maior, seq)
            if maior > 2:
                avisos.append(f"{maior} páginas só de texto seguidas num carrossel misto: alterne com foto (no máximo 2 seguidas)")
            info.append(f"carrossel misto: páginas só de texto nos slides {texto}")
        elif texto:
            info.append("carrossel só de texto")
    # plano da pessoa: tamanho do rosto e linha dos olhos (Vision do macOS)
    try:
        import subprocess
        r = subprocess.run(["swift", str(AQUI / "rosto.swift")] + [str(p) for p in pngs], capture_output=True, text=True, timeout=120)
        rostos = {}
        for ln in r.stdout.splitlines():
            if ln.startswith("{"):
                j = json.loads(ln)
                fs = sorted(j.get("rostos", []), key=lambda f: -f["h"])
                if fs:
                    rostos[int(Path(j["arq"]).name[:2])] = fs[0]
        if rostos:
            info.append("rosto por slide (altura · linha dos olhos): " + " · ".join(f"{n}: {f['h']}·{f['olhos_y']}" for n, f in sorted(rostos.items())))
            alts = sorted(f["h"] for f in rostos.values())
            med = alts[len(alts) // 2]
            planos = json.loads((pasta / "slides.json").read_text(encoding="utf-8")).get("slides", []) if (pasta / "slides.json").exists() else []
            abertos = {k + 1 for k, s in enumerate(planos) if s.get("plano") in ("aberto", "detalhe")}
            fora = [n for n, f in sorted(rostos.items()) if n not in abertos and n != ns[0] and not (0.6 * med <= f["h"] <= 1.6 * med)]
            if fora:
                avisos.append(f"pessoa fora do plano do carrossel nos slides {fora} (rosto mediano {med} px): mesmo plano em todos, "
                              "ou marque \"plano\": \"aberto\" no slide em que a distância é a ideia")
            olhos = [f["olhos_y"] for n, f in rostos.items() if n not in abertos and n not in (ns[0], ns[-1])]
            if olhos and max(olhos) - min(olhos) > 270:
                avisos.append(f"linha dos olhos pula {max(olhos) - min(olhos)} px no miolo: o forte é a mesma faixa (±1 linha da grade)")
    except Exception as e:  # sem Swift/Vision: segue sem essa medida
        info.append(f"(rosto não medido: {e})")
    return {"erros": erros, "avisos": avisos, "info": info}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    pasta = Path(args[0]).resolve()
    so = int(sys.argv[sys.argv.index("--slide") + 1]) if "--slide" in sys.argv else None
    htmls = sorted(p for p in (pasta / "html").glob("slide-*.html") if not p.name.startswith("._"))
    if so:
        htmls = [p for p in htmls if p.stem == f"slide-{so:02d}"]
    if not htmls:
        sys.exit(f"✗ nada em {pasta / 'html'}: desenhe antes (super.py desenhar)")
    (pasta / "banca").mkdir(exist_ok=True)
    tmp = pasta / "banca" / "_tmp"
    tmp.mkdir(exist_ok=True)
    resultados, medidas = [], {}
    with cm.Navegador(cm.acha_chrome()) as nav:
        for h in htmls:
            n = int(h.stem.split("-")[1])
            alvo, s = nav.abre(h.as_uri())
            nav.avalia(s, "document.fonts.ready.then(()=>1)")
            cheio = tmp / f"{n:02d}-cheio.png"
            nav.png(s, cheio)
            d = nav.avalia(s, COLETA)
            nav.avalia(s, so_grupo(None))
            fundo_p = tmp / f"{n:02d}-fundo.png"
            nav.png(s, fundo_p)
            fundo_im = Image.open(fundo_p).convert("RGB")
            grupos = {}
            for g in sorted({i["papel"] for i in d["itens"]} - {"marca"}):
                nav.avalia(s, so_grupo(g))
                gp = tmp / f"{n:02d}-g-{g}.png"
                nav.png(s, gp)
                grupos[g] = mascara(Image.open(gp), fundo_im)
            masc = None
            if nav.avalia(s, SO_PESSOA):
                mp = tmp / f"{n:02d}-pessoa.png"
                nav.png(s, mp)
                masc = Image.open(mp).convert("L")
            nav.fecha(alvo)
            r, marcas = julga(n, d, fundo_im, masc, grupos, capa=(n == 1))
            sangra_confere(pasta, n, r)
            resultados.append(r)
            medidas[n] = d
            im = Image.open(cheio).convert("RGB")
            dr = ImageDraw.Draw(im)
            for (x, y, w, hh), c in marcas:
                dr.rectangle([x - 4, y - 4, x + w + 4, y + hh + 4], outline=c, width=5)
            im.resize((540, 675), Image.LANCZOS).save(pasta / "banca" / f"slide-{n:02d}.jpg", quality=85)
    # celular: tamanho real do feed
    pngs = [tmp / f"{r['slide']:02d}-cheio.png" for r in resultados]
    alt = int(FEED * H / W)
    fol = Image.new("RGB", (len(pngs) * (FEED + 8) + 8, alt + 16), "#ffffff")
    for k, p in enumerate(pngs):
        fol.paste(Image.open(p).convert("RGB").resize((FEED, alt), Image.LANCZOS), (8 + k * (FEED + 8), 8))
    fol.save(pasta / "celular.jpg", quality=88)
    # sistema: o que tem de ser igual em todos os slides
    sistema = confere_sistema(pasta, medidas, pngs)
    # relatório
    media = sum(r["nota"] for r in resultados) / len(resultados)
    total_e = sum(len(r["erros"]) for r in resultados)
    total_a = sum(len(r["avisos"]) for r in resultados)
    linhas = [f"# Banca técnica · {pasta.name}", "",
              f"Nota técnica média **{media:.1f}** · {total_e} erro(s) · {total_a} aviso(s)", ""]
    linhas.append("## Sistema (o carrossel inteiro)")
    linhas += [f"- ✖ {e}" for e in sistema["erros"]] + [f"- ⚠ {a}" for a in sistema["avisos"]] + [f"- {x}" for x in sistema["info"]]
    if not sistema["erros"] and not sistema["avisos"]:
        linhas.append("- ✓ eixos, linhas, tamanhos e número iguais em todos os slides")
    linhas.append("")
    total_e += len(sistema["erros"])
    total_a += len(sistema["avisos"])
    linhas[2] = f"Nota técnica média **{media:.1f}** · {total_e} erro(s) · {total_a} aviso(s)"
    for r in resultados:
        linhas.append(f"## Slide {r['slide']:02d} · {r['nota']:.1f}")
        linhas += [f"- ✖ {e}" for e in r["erros"]] + [f"- ⚠ {a}" for a in r["avisos"]]
        if not r["erros"] and not r["avisos"]:
            linhas.append("- ✓ limpo")
        linhas.append(f"- {r['palavras']} palavras · tamanhos {r['tamanhos']} · {', '.join(r['familias'])}")
        linhas.append("")
    (pasta / "banca.md").write_text("\n".join(linhas), encoding="utf-8")
    (pasta / "banca.json").write_text(json.dumps({"resultados": resultados, "sistema": sistema, "medidas": medidas},
                                                 ensure_ascii=False, indent=1), encoding="utf-8")
    shutil.rmtree(tmp, ignore_errors=True)
    print("\n".join(linhas))
    print(f"✓ {pasta / 'banca.md'} · {pasta / 'celular.jpg'}")
    sys.exit(2 if total_e else 0)


if __name__ == "__main__":
    main()
