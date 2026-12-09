"""super-carrossel · ENGENHARIA REVERSA de referências (raio-x).

Uso:
  python3 raio_x.py <entrada> <pasta-de-saida> [--look nome] [--max 200]
    <entrada> = link do Pinterest (pasta, seção, pin ou pin.it) · pasta com imagens · imagens soltas (separe por vírgula)
    --look nome   além do raio-x, cria looks/<nome>/ (look.css, look.js, look.md) com a cor, o peso e a escala medidos

Sai em <pasta-de-saida>:
  raio-x.html   folha para o humano: o DNA medido + cada referência anotada (texto, rosto, olhar, margens, paleta)
  raio-x.md     o DNA em texto, para o Code (é daqui que sai a ficha de referencias/engenharia-reversa.md)
  raio-x.json   tudo medido, por imagem e no conjunto
  anotadas/     cada referência com as marcações

O que é medido (Vision do Mac + pixels, nada sai do computador): margens, eixo/alinhamento de cada bloco, níveis de
tamanho e razão título/apoio, peso e largura da letra (pela tinta e pela largura por caractere), caixa alta, palavras por
slide, área de texto, zona do título, esquema da grade (A/B/C/D/T), pessoa (escala do rosto, lado, linha dos olhos),
onde o olhar cai, fundo (foto/chapado, claro/escuro), paleta com fundo/tinta/destaque, consistência entre os slides de
um mesmo carrossel e a copy (gancho, CTA, palavras, legenda do pin). O que o número não pega (qual fonte, direção de
arte, tom) a leitura qualitativa completa: referencias/engenharia-reversa.md.
"""
import json
import os
import re
import statistics as st
import subprocess
import sys
from html import escape
from pathlib import Path

try:
    import numpy as np
    from PIL import Image, ImageDraw
except ImportError:  # o python do sistema tem numpy e PIL
    if sys.executable != "/usr/bin/python3" and Path("/usr/bin/python3").exists():
        os.execv("/usr/bin/python3", ["/usr/bin/python3", *sys.argv])
    sys.exit("✗ precisa de numpy e Pillow (pip3 install numpy pillow)")

AQUI = Path(__file__).resolve().parent
SKILL = AQUI.parent
BIN = Path.home() / ".cache" / "super-carrossel" / "raio"
EXT = {".jpg", ".jpeg", ".png", ".webp", ".heic"}
W0 = 1080  # tudo é medido na escala de um slide de 1080 px de largura
CTA_VERBOS = ("comenta", "comente", "salva", "salve", "compartilha", "compartilhe", "segue", "siga", "manda", "mande",
              "clica", "clique", "link", "direct", "dm", "chama", "envia", "baixa", "baixe", "garanta", "inscreva")


# ------------------------------------------------------------------ coleta
def junta_imagens(entrada, saida, maximo):
    if entrada.startswith("http") or "pin.it" in entrada:
        sys.path.insert(0, str(AQUI))
        import pinterest
        indice = pinterest.baixa(entrada, saida, maximo)
        grupos = [[saida / "img" / a for a in p["slides"]] for p in indice["pins"] if p["slides"]]
        return grupos, indice
    if entrada.endswith(".txt") and Path(entrada).expanduser().exists():  # lista de URLs (plano B: pasta privada colhida no Chrome)
        import urllib.request
        (saida / "img").mkdir(parents=True, exist_ok=True)
        urls = [u.strip() for u in Path(entrada).expanduser().read_text().splitlines() if u.strip().startswith("http")][:maximo]
        for i, u in enumerate(urls, 1):
            destino = saida / "img" / f"{i:03d}.jpg"
            if not destino.exists():
                try:
                    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
                    destino.write_bytes(urllib.request.urlopen(req, timeout=30).read())
                except Exception as e:
                    print(f"  ⚠ {u}: {e}")
        entrada = str(saida)
    caminhos = [Path(x.strip()).expanduser() for x in entrada.split(",")]
    arqs = []
    for c in caminhos:
        if c.is_dir():
            base = c / "img" if (c / "img").is_dir() else c
            arqs += sorted(p for p in base.iterdir() if p.suffix.lower() in EXT and not p.name.startswith("._"))
            if (c / "indice.json").exists():
                indice = json.loads((c / "indice.json").read_text(encoding="utf-8"))
                grupos = [[base / a for a in p["slides"]] for p in indice["pins"] if p["slides"]]
                return grupos, indice
        elif c.suffix.lower() in EXT:
            arqs.append(c)
    # sem índice: agrupa por prefixo (001s1, 001s2… = um carrossel)
    grupos = {}
    for a in arqs[:maximo]:
        grupos.setdefault(re.sub(r"s\d+$", "", a.stem), []).append(a)
    return list(grupos.values()), {"fonte": entrada, "nome": Path(caminhos[0]).name, "pins": []}


def vision(arqs):
    if not BIN.exists() or BIN.stat().st_mtime < (AQUI / "raio.swift").stat().st_mtime:
        BIN.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["swiftc", "-O", str(AQUI / "raio.swift"), "-o", str(BIN)], check=True, capture_output=True)
    out = {}
    for i in range(0, len(arqs), 25):
        r = subprocess.run([str(BIN), *map(str, arqs[i:i + 25])], capture_output=True, text=True)
        for ln in r.stdout.splitlines():
            if ln.startswith("{"):
                try:
                    d = json.loads(ln)
                    out[d["arq"]] = d
                except json.JSONDecodeError:
                    pass
    return out


# ------------------------------------------------------------------ cor
def lum(c):
    c = np.asarray(c, float) / 255
    c = np.where(c <= .03928, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    return .2126 * c[..., 0] + .7152 * c[..., 1] + .0722 * c[..., 2]


def contraste(a, b):
    la, lb = lum(a), lum(b)
    return (max(la, lb) + .05) / (min(la, lb) + .05)


def satur(c):
    c = np.asarray(c, float)
    mx, mn = c.max(-1), c.min(-1)
    return np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)


def kmeans(px, k=6, it=12):
    rng = np.random.default_rng(7)
    cen = px[rng.choice(len(px), k, replace=False)].astype(float)
    for _ in range(it):
        d = ((px[:, None, :] - cen[None]) ** 2).sum(-1)
        lab = d.argmin(1)
        for j in range(k):
            if (lab == j).any():
                cen[j] = px[lab == j].mean(0)
    d = ((px[:, None, :] - cen[None]) ** 2).sum(-1)
    lab = d.argmin(1)
    return cen, lab


def hexa(c):
    return "#%02X%02X%02X" % tuple(int(round(v)) for v in c)


def paleta(img):
    p = img.convert("RGB").resize((96, max(1, int(96 * img.height / img.width))))
    a = np.asarray(p).reshape(-1, 3)
    cen, lab = kmeans(a, 6)
    parte = np.bincount(lab, minlength=len(cen)) / len(lab)
    arr = np.asarray(p)
    borda = np.concatenate([arr[0], arr[-1], arr[:, 0], arr[:, -1]])
    lb = ((borda[:, None, :] - cen[None]) ** 2).sum(-1).argmin(1)
    fundo = int(np.bincount(lb, minlength=len(cen)).argmax())
    ordem = list(np.argsort(-parte))
    cores = [{"hex": hexa(cen[j]), "parte": round(float(parte[j]), 3), "sat": round(float(satur(cen[j])), 2),
              "lum": round(float(lum(cen[j])), 3)} for j in ordem]
    cand = [j for j in ordem if j != fundo and parte[j] > .012 and satur(cen[j]) > .35 and contraste(cen[j], cen[fundo]) > 1.6]
    destaque = hexa(cen[max(cand, key=lambda j: satur(cen[j]) * parte[j] ** .5)]) if cand else None
    g = np.asarray(p.convert("L"), float)
    textura = float(np.abs(np.diff(g, axis=0)).mean() + np.abs(np.diff(g, axis=1)).mean()) / 2
    return {"cores": cores, "fundo": hexa(cen[fundo]), "destaque": destaque,
            "escuro": bool(lum(cen[fundo]) < .18), "textura": round(textura, 1),
            "tipo_fundo": "chapado" if parte[fundo] > .55 and textura < 6 else ("foto" if textura > 9 else "textura")}


# ------------------------------------------------------------------ texto
def blocos_de(linhas):
    linhas = sorted(linhas, key=lambda l: l["y"])
    blocos = []
    for l in linhas:
        for b in blocos:
            ult = b["linhas"][-1]
            vao = l["y"] - (ult["y"] + ult["h"])
            cruza = min(b["x1"], l["x"] + l["w"]) - max(b["x0"], l["x"]) > 0
            if cruza and -ult["h"] * .3 < vao < max(ult["h"], l["h"]) * .95:
                b["linhas"].append(l)
                b["x0"], b["x1"] = min(b["x0"], l["x"]), max(b["x1"], l["x"] + l["w"])
                b["y1"] = l["y"] + l["h"]
                break
        else:
            blocos.append({"linhas": [l], "x0": l["x"], "x1": l["x"] + l["w"], "y0": l["y"], "y1": l["y"] + l["h"]})
    return blocos


def eixo(b, larg):
    ls = b["linhas"]
    if len(ls) >= 2:
        e = st.pstdev([l["x"] for l in ls])
        c = st.pstdev([l["x"] + l["w"] / 2 for l in ls])
        d = st.pstdev([l["x"] + l["w"] for l in ls])
        m = min(e, c, d)
        if m == c and c + 6 < e:
            return "centro"
        return "esq" if m == e else ("dir" if m == d else "centro")
    me, md = b["x0"], larg - b["x1"]
    if abs(me - md) < 40 and me > 120:
        return "centro"
    return "esq" if me <= md else "dir"


def peso_e_largura(img, l, fundo):
    """peso pela tinta dentro da caixa (fração de pixels longe do fundo); largura pela largura por caractere."""
    x, y, w, h = (int(v) for v in (l["x"], l["y"], l["w"], l["h"]))
    if w < 8 or h < 8:
        return None, None
    a = np.asarray(img.convert("RGB").crop((x, y, x + w, y + h)), float)
    f = np.asarray([int(fundo[i:i + 2], 16) for i in (1, 3, 5)], float)
    tinta = (np.sqrt(((a - f) ** 2).sum(-1)) > 60).mean()
    n = max(1, len(re.sub(r"\s", "", l["t"])))
    largura = w / (n * h)
    return round(float(tinta), 3), round(float(largura), 3)


def analisa(arq, v, img):
    s = W0 / v["w"]
    H = v["h"] * s
    pal = paleta(img)
    ls = []
    for l in v.get("linhas", []):
        if l["c"] < .3 or l["h"] * s < 10 or not l["t"].strip():
            continue
        p, lg = peso_e_largura(img, l, pal["fundo"])
        ls.append({"t": l["t"], "x": l["x"] * s, "y": l["y"] * s, "w": l["w"] * s, "h": l["h"] * s, "peso": p, "larg": lg})
    bl = blocos_de(ls)
    for b in bl:
        b["eixo"] = eixo(b, W0)
        b["tam"] = max(l["h"] for l in b["linhas"])
        b["texto"] = " ".join(l["t"] for l in b["linhas"])
    tams = sorted(l["h"] for l in ls)
    niveis = []
    for t in tams:
        if not niveis or t / niveis[-1][-1] > 1.18:
            niveis.append([t])
        else:
            niveis[-1].append(t)
    titulo = max(bl, key=lambda b: b["tam"] * (1 + .15 * len(b["linhas"]))) if bl else None
    corpo = [l["h"] for l in ls if titulo and l["h"] < titulo["tam"] * .62]
    r = {"arq": Path(arq).name, "w": v["w"], "h": v["h"], "proporcao": round(v["h"] / v["w"], 3), "paleta": pal,
         "n_linhas": len(ls), "palavras": sum(len(l["t"].split()) for l in ls),
         "niveis": len(niveis), "blocos": [{k: (round(b[k], 1) if isinstance(b[k], float) else b[k])
                                           for k in ("x0", "x1", "y0", "y1", "eixo", "tam", "texto")} for b in bl],
         "linhas": [{k: (round(l[k], 1) if isinstance(l[k], float) else l[k]) for k in l} for l in ls]}
    if ls:
        r["margens"] = {"esq": round(min(l["x"] for l in ls)), "dir": round(W0 - max(l["x"] + l["w"] for l in ls)),
                        "topo": round(min(l["y"] for l in ls)), "base": round(H - max(l["y"] + l["h"] for l in ls))}
        r["area_texto"] = round(sum(l["w"] * l["h"] for l in ls) / (W0 * H), 3)
        r["caixa_alta"] = round(sum(1 for l in ls if l["t"].upper() == l["t"] and re.search(r"[A-Za-zÀ-ÿ]", l["t"])) / len(ls), 2)
    if titulo:
        tl = max(titulo["linhas"], key=lambda l: l["h"])
        cx, cy = (titulo["x0"] + titulo["x1"]) / 2 / W0, (titulo["y0"] + titulo["y1"]) / 2 / H
        r["titulo"] = {"tam": round(titulo["tam"]), "topo": round(titulo["y0"]), "topo_pct": round(titulo["y0"] / H, 3),
                       "eixo": titulo["eixo"], "largura_pct": round((titulo["x1"] - titulo["x0"]) / W0, 2),
                       "zona_v": "topo" if cy < .38 else ("base" if cy > .62 else "meio"),
                       "zona_h": "esq" if cx < .42 else ("dir" if cx > .58 else "centro"),
                       "peso": tl["peso"], "larg": tl["larg"], "texto": titulo["texto"]}
        if corpo:
            r["apoio_tam"] = round(st.median(corpo))
            r["razao"] = round(titulo["tam"] / st.median(corpo), 2)
    rostos = sorted(v.get("rostos", []), key=lambda f: -f["h"])
    if rostos:
        f = rostos[0]
        cx = (f["x"] + f["w"] / 2) / v["w"]
        r["pessoa"] = {"rostos": len(rostos), "rosto_pct": round(f["h"] / v["h"], 3), "olhos_pct": round(f["olhos_y"] / v["h"], 3),
                       "lado": "esq" if cx < .42 else ("dir" if cx > .58 else "centro"), "cx": round(cx, 2)}
    if v.get("olhar"):
        o = max(v["olhar"], key=lambda o: o["w"] * o["h"])
        r["olhar"] = {"cx": round((o["x"] + o["w"] / 2) / v["w"], 2), "cy": round((o["y"] + o["h"] / 2) / v["h"], 2)}
    r["esquema"] = esquema(r)
    return r


def esquema(r):
    t, p = r.get("titulo"), r.get("pessoa")
    if not t:
        return "imagem"
    if not p:
        return "T"
    if t["zona_v"] == "base":
        return "D"
    if t["largura_pct"] > .72:
        return "C"
    if p["lado"] == "esq" and t["zona_h"] in ("dir", "centro"):
        return "B"
    return "A"


# ------------------------------------------------------------------ conjunto
def mediana(xs, nd=0):
    xs = [x for x in xs if x is not None]
    return (round(st.median(xs), nd) if nd else int(round(st.median(xs)))) if xs else None


def quant(h):
    """agrupa cores quase iguais (passo de 24 por canal) para contar fundos e destaques"""
    return "#%02X%02X%02X" % tuple(min(255, round(int(h[i:i + 2], 16) / 24) * 24) for i in (1, 3, 5))


def conta(xs):
    xs = [x for x in xs if x]
    tot = len(xs) or 1
    out = {}
    for x in xs:
        out[x] = out.get(x, 0) + 1
    return {k: round(v / tot, 2) for k, v in sorted(out.items(), key=lambda kv: -kv[1])}


def copy_do_grupo(grupo_r, pin):
    limpa = lambda s: " ".join(w for w in s.split() if not w.startswith("@") and "." not in w.strip(".,!?…") )
    textos = [limpa(" ".join(b["texto"] for b in r["blocos"])) for r in grupo_r]
    ult = textos[-1].lower() if textos else ""
    leg = (pin or {}).get("legenda", "")
    return {"slides": len(grupo_r), "gancho": textos[0][:160] if textos else "", "fecho": textos[-1][:160] if len(textos) > 1 else "",
            "cta": [v for v in CTA_VERBOS if re.search(rf"\b{v}\b", ult)],
            "palavras_slide": mediana([r["palavras"] for r in grupo_r]),
            "legenda": leg[:400], "hashtags": len(re.findall(r"#\w+", leg)), "titulo_pin": (pin or {}).get("titulo", "")}


def consistencia(grupo_r):
    tit = [r["titulo"]["topo"] for r in grupo_r if r.get("titulo")]
    esq = [r["margens"]["esq"] for r in grupo_r if r.get("margens")]
    tam = [r["titulo"]["tam"] for r in grupo_r if r.get("titulo")]
    if len(tit) < 3:
        return None
    return {"titulo_topo_desvio": round(st.pstdev(tit)), "margem_desvio": round(st.pstdev(esq)) if len(esq) > 1 else None,
            "titulo_tam_desvio": round(st.pstdev(tam)), "eixos": len({r["titulo"]["eixo"] for r in grupo_r if r.get("titulo")}),
            "sistema_fixo": st.pstdev(tit) < 60 and st.pstdev(tam) < 18}


def paleta_geral(imgs):
    amostras = []
    for img in imgs:
        p = img.convert("RGB").resize((48, max(1, int(48 * img.height / img.width))))
        amostras.append(np.asarray(p).reshape(-1, 3))
    a = np.concatenate(amostras)
    cen, lab = kmeans(a, 8, 15)
    parte = np.bincount(lab, minlength=len(cen)) / len(lab)
    return [{"hex": hexa(cen[j]), "parte": round(float(parte[j]), 3), "sat": round(float(satur(cen[j])), 2)} for j in np.argsort(-parte)]


def dna(rs, grupos_r, pins):
    tit = [r["titulo"] for r in rs if r.get("titulo")]
    mg = [r["margens"] for r in rs if r.get("margens")]
    pes = [r["pessoa"] for r in rs if r.get("pessoa")]
    pesos = [t["peso"] for t in tit if t.get("peso") is not None]
    largs = [t["larg"] for t in tit if t.get("larg") is not None]
    cons = [c for c in (consistencia(g) for g in grupos_r) if c]
    copys = [copy_do_grupo(g, pins.get(i)) for i, g in enumerate(grupos_r, 1)]
    destaques = [r["paleta"]["destaque"] for r in rs if r["paleta"]["destaque"]]
    peso_med = mediana(pesos, 3)
    larg_med = mediana(largs, 3)
    return {
        "n_imagens": len(rs), "n_carrosseis": sum(1 for g in grupos_r if len(g) > 1),
        "proporcao": mediana([r["proporcao"] for r in rs], 2),
        "grade": {"margem_esq": mediana([m["esq"] for m in mg]), "margem_dir": mediana([m["dir"] for m in mg]),
                  "margem_topo": mediana([m["topo"] for m in mg]), "margem_base": mediana([m["base"] for m in mg]),
                  "eixo_titulo": conta([t["eixo"] for t in tit]), "zona_titulo": conta([t["zona_v"] + "-" + t["zona_h"] for t in tit]),
                  "esquemas": conta([r["esquema"] for r in rs])},
        "tipografia": {"titulo_tam": mediana([t["tam"] for t in tit]), "apoio_tam": mediana([r.get("apoio_tam") for r in rs]),
                       "razao": mediana([r.get("razao") for r in rs], 2), "niveis": mediana([r["niveis"] for r in rs]),
                       "peso_tinta": peso_med, "peso": None if peso_med is None else ("pesado (black/heavy)" if peso_med > .36 else ("negrito" if peso_med > .26 else ("regular" if peso_med > .17 else "leve"))),
                       "largura": larg_med, "corte": None if larg_med is None else ("condensada" if larg_med < .5 else ("larga" if larg_med > .68 else "normal")),
                       "caixa_alta": mediana([r.get("caixa_alta") for r in rs], 2),
                       "palavras_slide": mediana([r["palavras"] for r in rs]), "area_texto": mediana([r.get("area_texto") for r in rs], 3)},
        "cor": {"fundo_escuro": round(sum(r["paleta"]["escuro"] for r in rs) / max(1, len(rs)), 2),
                "tipo_fundo": conta([r["paleta"]["tipo_fundo"] for r in rs]),
                "fundos": conta([quant(r["paleta"]["fundo"]) for r in rs]), "destaques": conta([quant(x) for x in destaques]), "geral": None},
        "pessoa": {"presenca": round(len(pes) / max(1, len(rs)), 2), "rosto_pct": mediana([p["rosto_pct"] for p in pes], 3),
                   "olhos_pct": mediana([p["olhos_pct"] for p in pes], 3), "lado": conta([p["lado"] for p in pes])},
        "olhar": {"cy": mediana([r["olhar"]["cy"] for r in rs if r.get("olhar")], 2)},
        "sistema": {"carrosseis_medidos": len(cons), "fixos": sum(1 for c in cons if c["sistema_fixo"]),
                    "titulo_topo_desvio": mediana([c["titulo_topo_desvio"] for c in cons]),
                    "eixos": mediana([c["eixos"] for c in cons])},
        "copy": {"slides_por_carrossel": mediana([c["slides"] for c in copys if c["slides"] > 1]),
                 "palavras_slide": mediana([c["palavras_slide"] for c in copys]),
                 "com_cta": round(sum(1 for c in copys if c["cta"]) / max(1, sum(1 for c in copys if c["slides"] > 1)), 2),
                 "ctas": conta([v for c in copys for v in c["cta"]]),
                 "hashtags_legenda": mediana([c["hashtags"] for c in copys if c["legenda"]]),
                 "exemplos": [c for c in copys if c["gancho"]][:40]},
    }


# ------------------------------------------------------------------ saídas
COR_EIXO = {"esq": (40, 220, 120), "centro": (255, 150, 40), "dir": (60, 140, 255)}


def anota(img, r, destino):
    s = 540 / img.width
    im = img.convert("RGB").resize((540, int(img.height * s)))
    d = ImageDraw.Draw(im, "RGBA")
    k = 540 / W0
    for b in r["blocos"]:
        c = COR_EIXO.get(b["eixo"], (200, 200, 200))
        d.rectangle([b["x0"] * k, b["y0"] * k, b["x1"] * k, b["y1"] * k], outline=c + (255,), width=3 if r.get("titulo", {}).get("texto") == b["texto"] else 1)
    if r.get("margens"):
        m = r["margens"]
        d.line([(m["esq"] * k, 0), (m["esq"] * k, im.height)], fill=(255, 0, 140, 150), width=1)
        d.line([(540 - m["dir"] * k, 0), (540 - m["dir"] * k, im.height)], fill=(255, 0, 140, 150), width=1)
    for f in [r.get("pessoa")] if r.get("pessoa") else []:
        y = f["olhos_pct"] * im.height
        d.line([(0, y), (540, y)], fill=(255, 0, 255, 160), width=1)
    if r.get("olhar"):
        x, y = r["olhar"]["cx"] * 540, r["olhar"]["cy"] * im.height
        d.ellipse([x - 9, y - 9, x + 9, y + 9], outline=(255, 230, 0, 255), width=3)
    tira = Image.new("RGB", (540, 26), (20, 20, 20))
    dt = ImageDraw.Draw(tira)
    x = 0
    for c in r["paleta"]["cores"]:
        w = max(4, int(540 * c["parte"]))
        dt.rectangle([x, 0, x + w, 26], fill=c["hex"])
        x += w
    out = Image.new("RGB", (540, im.height + 26))
    out.paste(im, (0, 0))
    out.paste(tira, (0, im.height))
    out.save(destino, quality=84)


def pct(x):
    return "–" if x is None else f"{round(x * 100)}%"


def dist(d):
    return " · ".join(f"{k} {round(v * 100)}%" for k, v in list(d.items())[:5]) if d else "–"


def texto_md(D, nome, fonte):
    g, t, c, p, s, cp = D["grade"], D["tipografia"], D["cor"], D["pessoa"], D["sistema"], D["copy"]
    sug = sugestao(D)
    L = [f"# Raio-x · {nome}", "", f"Fonte: {fonte} · {D['n_imagens']} imagens ({D['n_carrosseis']} carrosséis) · proporção altura/largura {D['proporcao']}", "",
         "## Grade e sistema",
         f"- Margens (px num slide de 1080): esquerda {g['margem_esq']} · direita {g['margem_dir']} · topo {g['margem_topo']} · base {g['margem_base']}",
         f"- Eixo do título: {dist(g['eixo_titulo'])}",
         f"- Zona do título: {dist(g['zona_titulo'])}",
         f"- Esquemas (A topo+pessoa · B 2º eixo · C largura toda · D base · T só tipografia): {dist(g['esquemas'])}",
         f"- Sistema entre slides: {s['fixos']} de {s['carrosseis_medidos']} carrosséis com título fixo · desvio do topo do título {s['titulo_topo_desvio']} px · eixos por carrossel {s['eixos']}",
         "", "## Tipografia",
         f"- Título ~{t['titulo_tam']} px de caixa · apoio ~{t['apoio_tam']} px · razão {t['razao']}× · {t['niveis']} níveis de tamanho",
         f"- Peso do título: {t['peso']} (tinta {t['peso_tinta']}) · corte: {t['corte']} (largura/caractere {t['largura']}) · caixa alta em {pct(t['caixa_alta'])} das linhas",
         f"- Densidade: {t['palavras_slide']} palavras por slide · texto ocupa {pct(t['area_texto'])} da área",
         "", "## Cor",
         f"- Fundo escuro em {pct(c['fundo_escuro'])} · tipo de fundo: {dist(c['tipo_fundo'])}",
         f"- Fundos mais comuns: {dist(c['fundos'])}",
         f"- Destaques: {dist(c['destaques'])}",
         f"- Paleta do conjunto: {' '.join(x['hex'] + ' (' + pct(x['parte']) + ')' for x in (c['geral'] or [])[:8])}",
         "", "## Pessoa e olhar",
         f"- Pessoa em {pct(p['presenca'])} · rosto {pct(p['rosto_pct'])} da altura · olhos a {pct(p['olhos_pct'])} do topo · lado: {dist(p['lado'])}",
         f"- O olhar do leitor cai em média a {pct(D['olhar']['cy'])} da altura",
         "", "## Copy",
         f"- {cp['slides_por_carrossel']} slides por carrossel · {cp['palavras_slide']} palavras por slide · CTA no último slide em {pct(cp['com_cta'])} ({dist(cp['ctas'])}) · {cp['hashtags_legenda']} hashtags na legenda",
         "- Ganchos e fechos lidos nas imagens (só para ver a ESTRUTURA; nunca copiar o texto):"]
    for e in cp["exemplos"][:14]:
        L.append(f"  - ({e['slides']} sl.) gancho: \"{e['gancho'][:90]}\"" + (f" → fecho: \"{e['fecho'][:70]}\"" if e["fecho"] else ""))
    L += ["", "## Para o motor (sugestão automática; a ficha qualitativa confirma)"] + [f"- {x}" for x in sug["texto"]]
    return "\n".join(L) + "\n"


def sugestao(D):
    t, c, g = D["tipografia"], D["cor"], D["grade"]
    fundo = next(iter(c["fundos"]), "#111111")
    dest = next(iter(c["destaques"]), None) or "#F2C14E"
    escuro = c["fundo_escuro"] >= .5
    ink = "#F7F5F0" if escuro else "#141218"
    pesado = (t["peso_tinta"] or 0) > .3
    cond = t["corte"] == "condensada"
    disp = '"Barlow Condensed","Anton",sans-serif' if cond else '"Haas","Bricolage Grotesque",sans-serif'
    peso = 800 if cond else (900 if pesado else 500)
    razao = t["razao"] or 3
    tit = int(min(144, max(108, round(40 * min(razao, 3.6) / 6) * 6)))
    esq = next(iter(g["esquemas"]), "A")
    bloco = {"A": "1-4 topo", "B": "4-6 topo", "C": "1-6 topo", "D": "1-4 base", "T": "1-6 topo"}.get(esq, "1-4 topo")
    texto = [f"fundo {fundo} · tinta {ink} · destaque {dest} ({'escuro' if escuro else 'claro'})",
             f"título {disp.split(',')[0]} peso {peso}, {tit} px (razão medida {razao}× sobre o apoio de 40)",
             f"bloco padrão do miolo: \"{bloco}\" (esquema mais comum: {esq})",
             "a grade da skill continua valendo (margem 90, eixo à esquerda, título pendurado em y 180): a referência dá a cara; o sistema dá a ordem"]
    if (g["eixo_titulo"] or {}).get("centro", 0) > .5:
        texto.append("as referências centralizam o título; a skill mantém o eixo à esquerda (lei 3) e traz a simetria pela foto")
    return {"fundo": fundo, "destaque": dest, "tinta": ink, "escuro": escuro, "disp": disp, "peso": peso, "tit": tit, "bloco": bloco, "texto": texto}


def cria_look(nome, D, fonte):
    s = sugestao(D)
    pasta = SKILL / "looks" / nome
    pasta.mkdir(parents=True, exist_ok=True)
    lh = s["tit"] - 12
    (pasta / "look.css").write_text(
        f"""/* {nome}: look gerado pela engenharia reversa (motor/raio_x.py) de {fonte}.
   Cor, peso e escala medidos nas referências; a grade (margens, colunas, linha do título) é a da skill. Ajuste à mão o que a ficha qualitativa pedir. */
.look-{nome} .slide{{background:{s['fundo']}}}
.rv-{nome}{{--bg:{s['fundo']};--tinta:{s['tinta']};--tinta2:color-mix(in srgb,{s['tinta']} 86%,transparent);--acento:{s['destaque']};--num:{s['destaque']};
  --t-tit:{s['tit']}px;--lh-tit:{lh}px;--t-capa:{min(180, s['tit'] + 36)}px;--lh-capa:{min(168, lh + 36)}px;background:{s['fundo']}}}
.rv-{nome} .rv-tit{{font-family:{s['disp']};font-weight:{s['peso']};letter-spacing:-.035em}}
.rv-{nome} .rv-num{{font:{s['peso']} var(--t-tit)/var(--lh-tit) {s['disp']};color:var(--acento)}}
.rv-{nome} .rv-g{{font:{s['peso']} 200px {s['disp']};line-height:.8;letter-spacing:-.04em;color:var(--acento)}}
.rv-{nome} .rv-acao span{{background:var(--acento);color:{s['fundo']}}}
""", encoding="utf-8")
    (pasta / "look.js").write_text(
        f"""// super-carrossel · look {nome} (gerado pela engenharia reversa) · usa o motor de composição revista
Carrossel.registra("{nome}", {{
  desenha: (s, a) => SC.revista("{nome}").desenha(s, a),
  depoisDasFontes: (alvo, a) => SC.revista("{nome}").depoisDasFontes(alvo, a),
}});
""", encoding="utf-8")
    (pasta / "look.md").write_text(f"# {nome}\nlook gerado pela engenharia reversa de {fonte} (raio_x.py)\n\n" + "\n".join("- " + x for x in s["texto"]) + "\n", encoding="utf-8")
    return pasta


def folha_html(D, rs, nome, fonte, saida):
    g, t, c, p, cp = D["grade"], D["tipografia"], D["cor"], D["pessoa"], D["copy"]
    sw = "".join(f'<i style="background:{x["hex"]};flex:{max(.02, x["parte"])}" title="{x["hex"]} {pct(x["parte"])}"></i>' for x in (c["geral"] or []))
    dest = "".join(f'<span class="ch" style="background:{k}"></span>{k} ' for k in list(c["destaques"])[:6])
    cards = ""
    for r in rs:
        tt = r.get("titulo") or {}
        info = [f"esquema {r['esquema']}", f"{r['palavras']} palavras", f"{r['niveis']} níveis"]
        if tt:
            info += [f"título {tt['tam']}px {tt['eixo']} ({tt['zona_v']})"]
        if r.get("razao"):
            info.append(f"razão {r['razao']}×")
        if r.get("pessoa"):
            info.append(f"rosto {pct(r['pessoa']['rosto_pct'])} {r['pessoa']['lado']}")
        info.append(r["paleta"]["tipo_fundo"])
        cards += f'<figure><img src="anotadas/{escape(Path(r["arq"]).stem)}.jpg" loading="lazy"><figcaption><b>{escape(r["arq"])}</b> · {" · ".join(info)}</figcaption></figure>'
    ex = "".join(f"<li><b>{e['slides']} slides</b> · gancho: “{escape(e['gancho'][:110])}”" + (f" → fecho: “{escape(e['fecho'][:90])}”" if e['fecho'] else "") + (f" <span class=leg>CTA: {', '.join(e['cta'])}</span>" if e['cta'] else "") + "</li>" for e in cp["exemplos"][:24])
    html = f"""<!doctype html><meta charset="utf-8"><title>Raio-x · {escape(nome)}</title>
<style>body{{margin:0;background:#101012;color:#e9e7e3;font:15px/1.45 system-ui;padding:30px 38px}}h1{{margin:0 0 4px;font-weight:700}}h2{{margin:28px 0 10px;font-size:18px;color:#fff}}
.sub{{color:#9a97a3;margin:0 0 18px}}.cards{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px}}
.dna{{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:14px}}.box{{background:#1a1a1e;border:1px solid #2a2a30;border-radius:10px;padding:14px 16px}}
.box h3{{margin:0 0 8px;font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#c8b6ff}}.box p{{margin:0 0 6px;color:#cfccd6}}
.pal{{display:flex;height:46px;border-radius:8px;overflow:hidden;margin:6px 0 10px}}.pal i{{display:block}}.ch{{display:inline-block;width:14px;height:14px;border-radius:3px;vertical-align:-2px;margin-right:4px}}
figure{{margin:0;background:#1a1a1e;border-radius:10px;overflow:hidden}}figure img{{width:100%;display:block}}figcaption{{padding:8px 10px;font-size:12.5px;color:#bdbac6}}
.leg{{color:#9a97a3;font-size:12.5px}}ul{{padding-left:18px}}li{{margin:0 0 6px}}.k{{font-size:12.5px;color:#9a97a3}}</style>
<h1>Raio-x das referências · {escape(nome)}</h1><p class="sub">{escape(str(fonte))} · {D['n_imagens']} imagens · {D['n_carrosseis']} carrosséis · medido pelo Vision do Mac e pelos pixels</p>
<div class="pal">{sw}</div>
<div class="dna">
<div class="box"><h3>Grade e sistema</h3><p>Margens: esq {g['margem_esq']} · dir {g['margem_dir']} · topo {g['margem_topo']} · base {g['margem_base']} px</p><p>Eixo do título: {dist(g['eixo_titulo'])}</p><p>Zona: {dist(g['zona_titulo'])}</p><p>Esquemas: {dist(g['esquemas'])}</p><p>{D['sistema']['fixos']} de {D['sistema']['carrosseis_medidos']} carrosséis com o título fixo entre slides</p></div>
<div class="box"><h3>Tipografia</h3><p>Título ~{t['titulo_tam']} px · apoio ~{t['apoio_tam']} px · razão {t['razao']}×</p><p>{t['niveis']} níveis · peso {t['peso']} · corte {t['corte']}</p><p>Caixa alta {pct(t['caixa_alta'])} · {t['palavras_slide']} palavras/slide · texto em {pct(t['area_texto'])} da área</p></div>
<div class="box"><h3>Cor e fundo</h3><p>Fundo escuro em {pct(c['fundo_escuro'])} · {dist(c['tipo_fundo'])}</p><p>Destaques: {dest or '–'}</p></div>
<div class="box"><h3>Pessoa e olhar</h3><p>Pessoa em {pct(p['presenca'])} · rosto {pct(p['rosto_pct'])} da altura · olhos a {pct(p['olhos_pct'])}</p><p>Lado: {dist(p['lado'])} · o olhar cai a {pct(D['olhar']['cy'])} da altura</p></div>
<div class="box"><h3>Copy</h3><p>{cp['slides_por_carrossel']} slides · {cp['palavras_slide']} palavras/slide · CTA em {pct(cp['com_cta'])} ({dist(cp['ctas'])})</p><p>{cp['hashtags_legenda']} hashtags na legenda</p></div>
</div>
<p class="k">Marcações: caixa verde = bloco alinhado à esquerda · laranja = centralizado · azul = à direita (grossa = título) · linhas rosa = margens · linha lilás = linha dos olhos · círculo amarelo = onde o olhar cai · tira de baixo = paleta.</p>
<h2>Ganchos e fechos (estrutura, nunca para copiar)</h2><ul>{ex}</ul>
<h2>Cada referência</h2><div class="cards">{cards}</div>"""
    (saida / "raio-x.html").write_text(html, encoding="utf-8")


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    entrada, saida = sys.argv[1], Path(sys.argv[2]).expanduser()
    look = sys.argv[sys.argv.index("--look") + 1] if "--look" in sys.argv else None
    mx = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 200
    saida.mkdir(parents=True, exist_ok=True)
    grupos, indice = junta_imagens(entrada, saida, mx)
    arqs = [a for g in grupos for a in g]
    if not arqs:
        sys.exit("✗ nenhuma imagem encontrada")
    print(f"… lendo {len(arqs)} imagens com o Vision")
    v = vision(arqs)
    (saida / "anotadas").mkdir(exist_ok=True)
    rs, grupos_r, imgs = [], [], []
    for g in grupos:
        gr = []
        for a in g:
            d = v.get(str(a))
            if not d or "erro" in d:
                continue
            img = Image.open(a)
            img.load()
            r = analisa(a, d, img)
            anota(img, r, saida / "anotadas" / f"{Path(a).stem}.jpg")
            imgs.append(img)
            rs.append(r)
            gr.append(r)
        if gr:
            grupos_r.append(gr)
    pins = {p["n"]: p for p in indice.get("pins", [])}
    D = dna(rs, grupos_r, pins)
    D["cor"]["geral"] = paleta_geral(imgs)
    nome = indice.get("nome") or saida.name
    (saida / "raio-x.json").write_text(json.dumps({"fonte": indice.get("fonte", entrada), "nome": nome, "dna": D, "imagens": rs},
                                                   ensure_ascii=False, indent=1), encoding="utf-8")
    (saida / "raio-x.md").write_text(texto_md(D, nome, indice.get("fonte", entrada)), encoding="utf-8")
    folha_html(D, rs, nome, indice.get("fonte", entrada), saida)
    print(f"✓ raio-x de {len(rs)} imagens: {saida / 'raio-x.html'}")
    if look:
        print(f"✓ look criado: {cria_look(look, D, indice.get('fonte', entrada))}")


if __name__ == "__main__":
    main()
