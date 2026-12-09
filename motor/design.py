#!/usr/bin/env python3
"""super-carrossel · monta a tela do Claude Design com as artes do carrossel.

O Claude Design é a tela de pranchas do claude.ai (tipo "Design" do conector de artefatos).
Cada slide vira uma prancha de 1080×1350, cada variação (look) vira uma fileira, e a legenda
fica num post-it no fim da fileira. A tela é privada de quem criou: a pessoa abre, compara,
comenta e exporta (Share › Export) de lá.

As imagens não vão como arquivo da tela: sobem como anexos (upload_asset) e a prancha usa o
endereço que o upload devolve. Por isso são dois passos, com o Claude no meio:

  1. python3 design.py preparar <pasta> [<pasta2> <pasta3>] [--raiz <dir>] [--slide N]
       copia os slides em JPEG (qualidade 93, sem perder cor) para <raiz>/subir/ e grava
       <raiz>/subir.json com os lotes para o upload_asset (até 25 arquivos e 60 MB por lote).
       <raiz> tem de ser uma pasta que a sessão do Claude Code pode anexar (a pasta temporária
       da sessão, ou uma dentro da pasta aberta): fora disso, o upload_asset recusa o arquivo.
  2. (o Claude cria a tela se ainda não existe e anota: design.py anotar <pastas> --slug S --url U;
       sobe cada lote e grava em <raiz>/blobs.json o resultado do upload_asset como veio: um
       {"assets": [...]} ou a lista deles, um por lote. O montar casa cada imagem pelo sha256.
       Também vale {"<nome do arquivo>": "<url do upload>", ...})
  3. python3 design.py montar <pasta> [<pasta2> <pasta3>] [--raiz <dir>] [--slide N]
       grava <raiz>/project/canvas.json e uma prancha project/<id>.dc.html por slide, e imprime
       a lista de arquivos para o publish_files (as = caminho na tela, path = caminho no disco).
       Com --slide só regrava a prancha daquele slide (a tela já existe: o índice não vai junto,
       para não desfazer o que a pessoa arrumou à mão).

A tela que já existe fica anotada em <pasta>/claude-design.json ({"slug", "url"}) de cada
variação: o preparar avisa, e o Claude atualiza essa em vez de criar outra.
"""
import html
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

LARG, ALT = 1080, 1350
VAO_X, VAO_Y, TOPO_NOTA = 80, 120, 300  # espaço entre pranchas, entre fileiras e para o título da fileira
POSTIT_L = 560
LOTE_MAX, LOTE_MB = 25, 60

NOME_LOOK = {
    "noturno": "Noturno", "galeria": "Galeria", "estudio-cor": "Estúdio cor", "cinema": "Cinema",
    "studio-machine": "Studio Machine", "cinema-escuro": "Cinema escuro", "palavra-gigante": "Palavra gigante",
    "tarja-pop": "Tarja pop", "colagem-pop": "Colagem pop", "manchete-bloco": "Manchete bloco",
    "direcao-de-arte": "Direção de arte",
}
NOME_TIPO = {"capa": "Capa", "cta": "CTA"}


def _args(argv):
    pastas, raiz, slide = [], None, None
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--raiz":
            raiz = Path(argv[i + 1]).expanduser().resolve(); i += 2; continue
        if a == "--slide":
            slide = int(argv[i + 1]); i += 2; continue
        pastas.append(Path(a).expanduser().resolve()); i += 1
    if not pastas:
        sys.exit(__doc__)
    for p in pastas:
        if not (p / "slides.json").is_file():
            sys.exit(f"✗ {p} não tem slides.json")
    if raiz is None:
        raiz = pastas[0] / "design" if len(pastas) == 1 else pastas[0].parent / ("design-" + "-".join(p.name for p in pastas))[:80]
    return pastas, raiz, slide


def _id(txt):
    s = re.sub(r"[^a-z0-9]+", "-", txt.lower()).strip("-")
    return s or "carrossel"


def _variacoes(pastas):
    """[(id, rótulo, dados, pasta, [png...])] na ordem dada; id único por variação."""
    out, vistos = [], set()
    for p in pastas:
        dados = json.loads((p / "slides.json").read_text(encoding="utf-8"))
        look = str(dados.get("look") or p.name)
        vid = _id(look)
        if vid in vistos:
            vid = _id(p.name)
        vistos.add(vid)
        pngs = sorted(x for x in (p / "png").glob("slide-*.png") if not x.name.startswith("._"))
        if not pngs:
            sys.exit(f"✗ {p} não tem png/slide-NN.png: rode o desenhar antes")
        out.append((vid, NOME_LOOK.get(look, look.replace("-", " ").capitalize()), dados, p, pngs))
    return out


def _num(png):
    return int(re.search(r"(\d+)", png.stem).group(1))


def _rotulo_slide(dados, n):
    sl = dados["slides"][n - 1] if n - 1 < len(dados["slides"]) else {}
    tipo = NOME_TIPO.get(sl.get("tipo"), "")
    titulo = re.sub(r"\*+|~+|\|", "", str(sl.get("titulo") or "")).strip()
    return tipo, titulo


def _arquivo(vid, n, primeiro):
    return "Main.dc.html" if primeiro else f"{vid}-s{n:02d}.dc.html"


def tela(pastas):
    """A tela do Claude Design já anotada numa das pastas ({"slug", "url"}) ou None."""
    for p in pastas:
        arq = p / "claude-design.json"
        if arq.is_file():
            try:
                return json.loads(arq.read_text(encoding="utf-8"))
            except ValueError:
                pass
    return None


def anotar(argv):
    slug = url = None
    if "--slug" in argv:
        i = argv.index("--slug"); slug = argv[i + 1]; argv = argv[:i] + argv[i + 2:]
    if "--url" in argv:
        i = argv.index("--url"); url = argv[i + 1]; argv = argv[:i] + argv[i + 2:]
    if not (slug and url):
        sys.exit("uso: design.py anotar <pasta> [<pasta2> …] --slug <slug> --url <url>")
    pastas, _, _ = _args(argv)
    for p in pastas:
        (p / "claude-design.json").write_text(json.dumps({"slug": slug, "url": url}, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"✓ tela anotada em {len(pastas)} pasta(s): {url}")


def preparar(argv):
    from PIL import Image
    pastas, raiz, so = _args(argv)
    (raiz / "subir").mkdir(parents=True, exist_ok=True)
    lotes, lote, tam = [], [], 0
    for vid, _, _, _, pngs in _variacoes(pastas):
        for png in pngs:
            n = _num(png)
            if so and n != so:
                continue
            nome = f"{vid}-s{n:02d}.jpg"
            alvo = raiz / "subir" / nome
            Image.open(png).convert("RGB").save(alvo, "JPEG", quality=93, subsampling=0, optimize=True)
            mb = alvo.stat().st_size / 1e6
            if lote and (len(lote) >= LOTE_MAX or tam + mb > LOTE_MB):
                lotes.append(lote); lote, tam = [], 0
            lote.append({"name": nome, "path": str(alvo)}); tam += mb
    if lote:
        lotes.append(lote)
    (raiz / "subir.json").write_text(json.dumps(lotes, ensure_ascii=False, indent=1), encoding="utf-8")
    total = sum(len(l) for l in lotes)
    print(f"✓ {total} imagens em {raiz / 'subir'} · {len(lotes)} lote(s) para o upload_asset: {raiz / 'subir.json'}")
    e = tela(pastas)
    if e:
        print(f"  A tela já existe: {e.get('url')} (slug {e.get('slug')}). Suba nela e atualize, não crie outra.")
    else:
        print("  Tela nova: crie pelo tipo Design e rode  design.py anotar <as mesmas pastas> --slug <slug> --url <url>")
    print(f"  Depois grave {raiz / 'blobs.json'} = {{\"<nome>\": \"<url do upload>\"}} e rode o montar.")


def _prancha(titulo_pag, url, alt):
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>{html.escape(titulo_pag)}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width: {LARG}px; height: {ALT}px; overflow: hidden; background: #111111">
<img src="{html.escape(url, quote=True)}" alt="{html.escape(alt, quote=True)}" style="display: block; width: {LARG}px; height: {ALT}px">
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{LARG},"height":{ALT}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
"""


def _le_blobs(raiz):
    """{nome do jpg: url} a partir do blobs.json (resultado do upload_asset, casado pelo sha256, ou nome → url)."""
    import hashlib
    arq = raiz / "blobs.json"
    if not arq.is_file():
        sys.exit(f"✗ falta {arq}: suba as imagens (preparar → upload_asset) e grave o resultado do upload")
    dados = json.loads(arq.read_text(encoding="utf-8"))
    lotes = dados if isinstance(dados, list) else [dados]
    por_sha, por_nome = {}, {}
    for l in lotes:
        if isinstance(l, dict) and "assets" in l:
            l = l["assets"]
        if isinstance(l, dict):
            por_nome.update({k: v for k, v in l.items() if isinstance(v, str)})
        elif isinstance(l, list):
            for a in l:
                if isinstance(a, dict) and a.get("url"):
                    for chave in ("sha256", "source_sha256"):
                        if a.get(chave):
                            por_sha[a[chave]] = a["url"]
                    if a.get("name"):
                        por_nome[a["name"]] = a["url"]
    for jpg in sorted((raiz / "subir").glob("*.jpg")):
        sha = hashlib.sha256(jpg.read_bytes()).hexdigest()
        if sha in por_sha:
            por_nome[jpg.name] = por_sha[sha]
    return por_nome


def montar(argv):
    pastas, raiz, so = _args(argv)
    blobs = _le_blobs(raiz)
    proj = raiz / "project"
    proj.mkdir(parents=True, exist_ok=True)
    variacoes = _variacoes(pastas)
    titulo_tela = str(variacoes[0][2].get("titulo_do_post") or variacoes[0][3].name)
    titulo_tela = re.sub(r"\s*\((misto|só texto)\)\s*$", "", titulo_tela)
    boards, order, notes, enviar, faltam = {}, [], {}, [], []
    legendas = set()
    y = TOPO_NOTA if len(variacoes) > 1 else 0
    for fi, (vid, rotulo, dados, pasta, pngs) in enumerate(variacoes):
        x = 0
        for png in pngs:
            n = _num(png)
            arq = _arquivo(vid, n, fi == 0 and png == pngs[0])
            tipo, titulo = _rotulo_slide(dados, n)
            nome_prancha = f"{rotulo} · {n}" + (f" · {tipo}" if tipo else "")
            boards[arq] = {"x": x, "y": y, "w": LARG, "h": ALT, "title": nome_prancha}
            order.append(arq)
            x += LARG + VAO_X
            if so and n != so:
                continue
            url = blobs.get(f"{vid}-s{n:02d}.jpg")
            if not url:
                faltam.append(f"{vid}-s{n:02d}.jpg"); continue
            alt = f"Slide {n} do carrossel ({rotulo})" + (f": {titulo}" if titulo else "")
            (proj / arq).write_text(_prancha(f"{titulo_tela} · {nome_prancha}", url, alt), encoding="utf-8")
            enviar.append({"as": f"project/{arq}", "path": str(proj / arq)})
        if len(variacoes) > 1:
            notes[f"fileira-{vid}"] = {"x": 0, "y": y - TOPO_NOTA + 20, "text": f"{rotulo} · {dados.get('secao') or titulo_tela}",
                                       "kind": "title1", "maxW": x - VAO_X}
        legenda = str(dados.get("legenda") or "").strip()
        if legenda and legenda not in legendas:  # a mesma legenda nas variações vira um post-it só
            legendas.add(legenda)
            rot = f" ({rotulo})" if len(variacoes) > 1 and len({str(v[2].get('legenda') or '').strip() for v in variacoes}) > 1 else ""
            notes[f"legenda-{vid}"] = {"x": x, "y": y, "w": POSTIT_L, "text": f"Legenda{rot}\n\n{legenda}", "fill": "orange"}
        y += ALT + VAO_Y + (TOPO_NOTA if len(variacoes) > 1 else 0)
    if faltam:
        sys.exit("✗ sem endereço no blobs.json para: " + ", ".join(faltam))
    if not so:
        indice = {"v": 3, "createdOnFiles": {"v": 1, "at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")},
                  "title": titulo_tela, "launch": {"view": "canvas"}, "pages": [], "boards": boards,
                  "order": order, "notes": notes, "designSystems": []}
        (proj / "canvas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=1), encoding="utf-8")
        enviar.insert(0, {"as": "project/canvas.json", "path": str(proj / "canvas.json")})
    (raiz / "enviar.json").write_text(json.dumps(enviar, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"✓ tela \"{titulo_tela}\": {len(order)} pranchas em {len(variacoes)} fileira(s)" + (f", regravada só a do slide {so}" if so else ""))
    print(f"  publish_files (mode patch) com estes {len(enviar)} arquivos: {raiz / 'enviar.json'}")
    print(json.dumps(enviar, ensure_ascii=False))


def main(argv):
    if argv and argv[0] == "preparar":
        return preparar(argv[1:])
    if argv and argv[0] == "montar":
        return montar(argv[1:])
    if argv and argv[0] == "anotar":
        return anotar(argv[1:])
    print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
