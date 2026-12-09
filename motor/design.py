#!/usr/bin/env python3
"""super-carrossel · monta a tela do Claude Design com as artes.

O Claude Design é a tela de pranchas do claude.ai (tipo "Design" do conector de artefatos).
Tudo o que a skill mostra para a pessoa abre lá: cada slide vira uma prancha de 1080×1350,
cada carrossel ou grupo de imagens vira uma fileira com o nome em cima, e a legenda fica num
post-it. A tela é privada de quem criou: a pessoa abre, compara, comenta e exporta de lá.

Fileiras (na ordem dada):
  <pasta>                um carrossel (slides.json + png/slide-NN.png); o nome é o do look
  <pasta>=<rótulo>       o mesmo, com outro nome na fileira ("Rodada 3", "Final")
  --fileira <rótulo> <imagem> [<imagem> …]
                         imagens soltas na mesma altura dos slides: referências, folha de
                         contato de uma rodada, a grade do perfil

Telas (--tela, padrão "carrossel"): cada uso tem a sua, anotada em claude-design.json nas pastas.
  carrossel        as variações do carrossel lado a lado (+ referências)
  antes-e-depois   as rodadas das bancas, da primeira à final
  looks            as amostras de look nas fotos da pessoa, para escolher
O --titulo muda o título da tela (o padrão é o tema do 1º carrossel).

As imagens não vão como arquivo da tela: sobem como anexos (upload_asset), e a prancha usa o
endereço que o upload devolve. Por isso são passos, com o Claude no meio:

  1. design.py preparar <fileiras> --raiz <dir> [--tela T] [--slide N]
       JPEG de cada imagem (qualidade 93, sem perder cor) em <raiz>/subir/ e os lotes para o
       upload_asset em <raiz>/subir.json (até 25 arquivos e 60 MB por lote). <raiz> tem de ser
       uma pasta que a sessão pode anexar (a temporária da sessão, ou uma dentro da pasta aberta):
       fora disso, o upload_asset recusa o arquivo.
  2. o Claude cria a tela, se o preparar disser que ainda não há uma, e anota:
       design.py anotar <fileiras> [--tela T] --slug <slug> --url <url>
     depois sobe cada lote e grava em <raiz>/blobs.json o resultado do upload como veio
       ({"assets": [...]}, ou a lista deles, um por lote). O montar casa cada imagem pelo sha256.
  3. design.py montar <fileiras> --raiz <dir> [--tela T] [--slide N]
       grava <raiz>/project/canvas.json e uma prancha project/<id>.dc.html por imagem, e a lista
       para o publish_files em <raiz>/enviar.json (as = caminho na tela, path = no disco).
       Com --slide só regrava as pranchas daquele slide: a tela já existe, e o índice não vai
       junto, para não desfazer o que a pessoa arrumou à mão.
"""
import hashlib
import html
import json
import re
import sys
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

LARG, ALT = 1080, 1350
VAO_X, VAO_Y, TOPO_NOTA = 80, 120, 300  # entre pranchas, entre fileiras, e o espaço do título da fileira
POSTIT_L, MAX_L = 560, 8000
LOTE_MAX, LOTE_MB = 25, 60
IMAGEM = {".png", ".jpg", ".jpeg", ".webp"}
ESTADO = "claude-design.json"

NOME_LOOK = {
    "noturno": "Noturno", "galeria": "Galeria", "estudio-cor": "Estúdio cor", "cinema": "Cinema",
    "studio-machine": "Studio Machine", "cinema-escuro": "Cinema escuro", "palavra-gigante": "Palavra gigante",
    "tarja-pop": "Tarja pop", "colagem-pop": "Colagem pop", "manchete-bloco": "Manchete bloco",
    "direcao-de-arte": "Direção de arte", "rosto-primeiro": "Rosto primeiro", "editorial-forte": "Editorial forte",
    "folha-limpa": "Folha limpa", "sol-nascente": "Sol nascente", "jornal-mural": "Jornal mural",
    "estudio-suave": "Estúdio suave", "convite": "Convite", "rolo-da-camera": "Rolo da câmera",
}
NOME_TIPO = {"capa": "Capa", "cta": "CTA"}


# ------------------------------------------------------------------ argumentos
def _args(argv):
    """→ (fileiras, raiz, slide, tela, titulo, resto). Fileira = dict(tipo, id, rotulo, imagens…)."""
    itens, raiz, slide, tela, titulo, resto = [], None, None, "carrossel", None, {}
    i = 0
    while i < len(argv):
        a = argv[i]
        if a in ("--raiz", "--slide", "--tela", "--titulo", "--slug", "--url"):
            if i + 1 >= len(argv):
                sys.exit(f"✗ faltou o valor de {a}")
            v = argv[i + 1]
            if a == "--raiz":
                raiz = Path(v).expanduser().resolve()
            elif a == "--slide":
                slide = int(v)
            elif a == "--tela":
                tela = _id(v)
            elif a == "--titulo":
                titulo = v
            else:
                resto[a[2:]] = v
            i += 2
            continue
        if a == "--fileira":
            if i + 1 >= len(argv):
                sys.exit("✗ uso: --fileira <rótulo> <imagem> [<imagem> …]")
            rotulo, imgs, i = argv[i + 1], [], i + 2
            while i < len(argv) and Path(argv[i]).suffix.lower() in IMAGEM:
                p = Path(argv[i]).expanduser().resolve()
                if not p.is_file():
                    sys.exit(f"✗ não achei a imagem {p}")
                imgs.append(p)
                i += 1
            if not imgs:
                sys.exit(f"✗ a fileira \"{rotulo}\" não tem imagem (png, jpg ou webp)")
            itens.append({"tipo": "imagens", "rotulo": rotulo, "imagens": imgs})
            continue
        pasta, _, rotulo = a.partition("=")
        p = Path(pasta).expanduser().resolve()
        if not (p / "slides.json").is_file():
            sys.exit(f"✗ {p} não tem slides.json (para imagens soltas use --fileira <rótulo> <imagens>)")
        itens.append({"tipo": "carrossel", "pasta": p, "rotulo": rotulo or None})
        i += 1
    if not itens:
        sys.exit(__doc__)
    _completa(itens)
    if raiz is None:
        base = next((f["pasta"] for f in itens if f["tipo"] == "carrossel"), itens[0]["imagens"][0].parent)
        raiz = base / f"design-{tela}"
    return itens, raiz, slide, tela, titulo, resto


def _id(txt):
    s = unicodedata.normalize("NFKD", str(txt)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-") or "fileira"


def _completa(itens):
    """Lê cada carrossel, dá rótulo e um id único a cada fileira."""
    vistos = set()
    for f in itens:
        if f["tipo"] == "carrossel":
            f["dados"] = json.loads((f["pasta"] / "slides.json").read_text(encoding="utf-8"))
            look = str(f["dados"].get("look") or f["pasta"].name)
            f["rotulo"] = f["rotulo"] or NOME_LOOK.get(look, look.replace("-", " ").capitalize())
            pngs = sorted(x for x in (f["pasta"] / "png").glob("slide-*.png") if not x.name.startswith("._"))
            if not pngs:
                sys.exit(f"✗ {f['pasta']} não tem png/slide-NN.png: rode o desenhar antes")
            f["imagens"] = pngs
        base = _id(f["rotulo"])
        fid, n = base, 2
        while fid in vistos:
            fid, n = f"{base}-{n}", n + 1
        vistos.add(fid)
        f["id"] = fid


def _num(png):
    m = re.search(r"(\d+)", png.stem)
    return int(m.group(1)) if m else 0


def _pecas(f):
    """[(nº, imagem, nome do jpg, arquivo da prancha)] de uma fileira."""
    out = []
    for k, img in enumerate(f["imagens"], 1):
        n = _num(img) if f["tipo"] == "carrossel" else k
        out.append((n, img, f"{f['id']}-{n:02d}.jpg", f"{f['id']}-{n:02d}.dc.html"))
    return out


# ------------------------------------------------------------------ estado da tela
def _pastas_estado(itens):
    ps = [f["pasta"] for f in itens if f["tipo"] == "carrossel"]
    return ps or [itens[0]["imagens"][0].parent]


def tela(itens, chave):
    """A tela já anotada ({"slug", "url"}) para esta chave, ou None."""
    for p in _pastas_estado(itens):
        arq = p / ESTADO
        if not arq.is_file():
            continue
        try:
            e = json.loads(arq.read_text(encoding="utf-8"))
        except ValueError:
            continue
        if chave in e.get("telas", {}):
            return e["telas"][chave]
        if "slug" in e and chave == "carrossel":  # formato antigo: uma tela só
            return {"slug": e["slug"], "url": e.get("url")}
    return None


def anotar(argv):
    itens, _, _, chave, _, resto = _args(argv)
    if not (resto.get("slug") and resto.get("url")):
        sys.exit("uso: design.py anotar <fileiras> [--tela T] --slug <slug> --url <url>")
    for p in _pastas_estado(itens):
        arq, e = p / ESTADO, {}
        if arq.is_file():
            try:
                e = json.loads(arq.read_text(encoding="utf-8"))
            except ValueError:
                e = {}
        if "slug" in e:  # formato antigo
            e = {"telas": {"carrossel": {"slug": e["slug"], "url": e.get("url")}}}
        e.setdefault("telas", {})[chave] = {"slug": resto["slug"], "url": resto["url"]}
        arq.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"✓ tela \"{chave}\" anotada: {resto['url']}")


# ------------------------------------------------------------------ preparar
def preparar(argv):
    from PIL import Image
    itens, raiz, so, chave, _, _ = _args(argv)
    (raiz / "subir").mkdir(parents=True, exist_ok=True)
    lotes, lote, tam = [], [], 0
    for f in itens:
        if so and f["tipo"] != "carrossel":
            continue
        for n, img, nome, _ in _pecas(f):
            if so and n != so:
                continue
            alvo = raiz / "subir" / nome
            im = Image.open(img)
            if im.mode in ("RGBA", "LA", "P"):
                rgba = im.convert("RGBA")
                im = Image.new("RGB", im.size, "white")
                im.paste(rgba, mask=rgba.split()[-1])
            im.convert("RGB").save(alvo, "JPEG", quality=93, subsampling=0, optimize=True)
            mb = alvo.stat().st_size / 1e6
            if lote and (len(lote) >= LOTE_MAX or tam + mb > LOTE_MB):
                lotes.append(lote)
                lote, tam = [], 0
            lote.append({"name": nome, "path": str(alvo)})
            tam += mb
    if lote:
        lotes.append(lote)
    (raiz / "subir.json").write_text(json.dumps(lotes, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"✓ {sum(len(l) for l in lotes)} imagens em {raiz / 'subir'} · {len(lotes)} lote(s): {raiz / 'subir.json'}")
    e = tela(itens, chave)
    if e:
        print(f"  A tela \"{chave}\" já existe: {e.get('url')} (slug {e.get('slug')}). Suba nela, não crie outra.")
    else:
        print(f"  Tela nova: crie pelo tipo Design e rode  design.py anotar <as mesmas fileiras> --tela {chave} --slug <slug> --url <url>")
    print(f"  Depois grave o resultado do upload em {raiz / 'blobs.json'} e rode o montar.")


# ------------------------------------------------------------------ montar
def _le_blobs(raiz):
    """{nome do jpg: url} a partir do blobs.json (resultado do upload_asset, casado pelo sha256, ou nome → url)."""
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
                    for k in ("sha256", "source_sha256"):
                        if a.get(k):
                            por_sha[a[k]] = a["url"]
                    if a.get("name"):
                        por_nome[a["name"]] = a["url"]
    for jpg in sorted((raiz / "subir").glob("*.jpg")):
        sha = hashlib.sha256(jpg.read_bytes()).hexdigest()
        if sha in por_sha:
            por_nome[jpg.name] = por_sha[sha]
    return por_nome


def _tamanho(img):
    """Tamanho da prancha de uma imagem solta: na altura dos slides, até 8000 de largura."""
    from PIL import Image
    w, h = Image.open(img).size
    L, A = round(ALT * w / h), ALT
    if L > MAX_L:
        L, A = MAX_L, round(MAX_L * h / w)
    return max(L, 40), max(A, 40)


def _prancha(titulo_pag, url, alt, L, A):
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
<div style="width: {L}px; height: {A}px; overflow: hidden; background: #111111">
<img src="{html.escape(url, quote=True)}" alt="{html.escape(alt, quote=True)}" style="display: block; width: {L}px; height: {A}px">
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{L},"height":{A}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
"""


def montar(argv):
    itens, raiz, so, chave, titulo, _ = _args(argv)
    blobs = _le_blobs(raiz)
    proj = raiz / "project"
    proj.mkdir(parents=True, exist_ok=True)
    carross = [f for f in itens if f["tipo"] == "carrossel"]
    if not titulo and chave == "looks":
        titulo = "Escolher o look"
    if not titulo:
        titulo = str(carross[0]["dados"].get("titulo_do_post") or carross[0]["pasta"].name) if carross else itens[0]["rotulo"]
        titulo = re.sub(r"\s*\((misto|só texto)\)\s*$", "", titulo)
        titulo += {"antes-e-depois": " · antes e depois"}.get(chave, "")
    varias = len(itens) > 1
    boards, order, notes, enviar, faltam, legendas = {}, [], {}, [], [], set()
    y = TOPO_NOTA if varias else 0
    for f in itens:
        x, alt_fileira, pecas = 0, 0, _pecas(f)
        for n, img, nome, arq in pecas:
            if not order:
                arq = "Main.dc.html"  # a primeira prancha é a entrada da tela
            L, A = (LARG, ALT) if f["tipo"] == "carrossel" else _tamanho(img)
            if f["tipo"] == "carrossel":
                sl = f["dados"]["slides"][n - 1] if 0 < n <= len(f["dados"]["slides"]) else {}
                tipo = NOME_TIPO.get(sl.get("tipo"), "")
                txt = re.sub(r"\*+|~+|\|", "", str(sl.get("titulo") or "")).strip()
                nome_prancha = f"{f['rotulo']} · {n}" + (f" · {tipo}" if tipo else "")
                alt = f"Slide {n} do carrossel ({f['rotulo']})" + (f": {txt}" if txt else "")
            else:
                nome_prancha = f["rotulo"] if len(pecas) == 1 else f"{f['rotulo']} · {n}"
                alt = f"{f['rotulo']}: {img.stem.replace('-', ' ')}"
            boards[arq] = {"x": x, "y": y, "w": L, "h": A, "title": nome_prancha}
            order.append(arq)
            x += L + VAO_X
            alt_fileira = max(alt_fileira, A)
            if so and (f["tipo"] != "carrossel" or n != so):
                continue
            url = blobs.get(nome)
            if not url:
                faltam.append(nome)
                continue
            (proj / arq).write_text(_prancha(f"{titulo} · {nome_prancha}", url, alt, L, A), encoding="utf-8")
            enviar.append({"as": f"project/{arq}", "path": str(proj / arq)})
        if varias and len(pecas) > 1:  # título de fileira só com 2+ pranchas; uma só já mostra o nome
            sub = f["dados"].get("secao") if f["tipo"] == "carrossel" else None
            notes[f"fileira-{f['id']}"] = {"x": 0, "y": y - TOPO_NOTA + 20, "text": f["rotulo"] + (f" · {sub}" if sub else ""),
                                           "kind": "title1", "maxW": x - VAO_X}
        legenda = str(f["dados"].get("legenda") or "").strip() if f["tipo"] == "carrossel" else ""
        if legenda and legenda not in legendas and chave != "looks":  # a mesma legenda nas variações vira um post-it só
            legendas.add(legenda)
            difere = len({str(c["dados"].get("legenda") or "").strip() for c in carross}) > 1
            notes[f"legenda-{f['id']}"] = {"x": x, "y": y, "w": POSTIT_L, "fill": "orange",
                                           "text": f"Legenda{' (' + f['rotulo'] + ')' if difere else ''}\n\n{legenda}"}
        y += alt_fileira + VAO_Y + (TOPO_NOTA if varias else 0)
    if faltam:
        sys.exit("✗ sem endereço no blobs.json para: " + ", ".join(faltam) + " (suba de novo e grave o resultado)")
    if not so:
        indice = {"v": 3, "createdOnFiles": {"v": 1, "at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")},
                  "title": titulo, "launch": {"view": "canvas"}, "pages": [], "boards": boards,
                  "order": order, "notes": notes, "designSystems": []}
        (proj / "canvas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=1), encoding="utf-8")
        enviar.insert(0, {"as": "project/canvas.json", "path": str(proj / "canvas.json")})
    (raiz / "enviar.json").write_text(json.dumps(enviar, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"✓ tela \"{titulo}\": {len(order)} pranchas em {len(itens)} fileira(s)" + (f", regravado só o slide {so}" if so else ""))
    print(f"  publish_files (mode patch) com os {len(enviar)} arquivos de {raiz / 'enviar.json'}")


def main(argv):
    cmds = {"preparar": preparar, "montar": montar, "anotar": anotar}
    if argv and argv[0] in cmds:
        return cmds[argv[0]](argv[1:])
    print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
