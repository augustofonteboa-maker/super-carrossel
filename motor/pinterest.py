"""super-carrossel · baixa referências do Pinterest (pasta inteira, seção, pin único ou link curto pin.it).

Uso:  python3 pinterest.py <link> <pasta-de-saida> [--max 200]
Sai:  <saida>/img/NNN.jpg (pin) e NNNsK.jpg (cada slide de um carrossel) + <saida>/indice.json
      (link, título, descrição/legenda, texto alternativo, cor dominante e a lista de slides de cada pin).

Só lê o que é público (a mesma API que a página do Pinterest usa, sem login). Não precisa de chave.
Pasta privada: abra no Chrome logado e use o plano B do referencias/engenharia-reversa.md (colher as URLs na página).
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
H = {"User-Agent": UA, "Accept": "application/json", "X-Requested-With": "XMLHttpRequest",
     "X-Pinterest-PWS-Handler": "www/[username]/[slug].js"}


def _abre(url, json_=True, cab=None):
    req = urllib.request.Request(url, headers=cab or (H if json_ else {"User-Agent": UA}))
    with urllib.request.urlopen(req, timeout=30) as r:
        dado = r.read()
        return (json.loads(dado), r.geturl()) if json_ else (dado, r.geturl())


def recurso(nome, opcoes, origem):
    q = urllib.parse.urlencode({"source_url": origem, "data": json.dumps({"options": opcoes, "context": {}})})
    d, _ = _abre(f"https://www.pinterest.com/resource/{nome}/get/?{q}")
    return d["resource_response"]


def resolve(link):
    """pin.it/xxx → URL final; devolve ('pasta', user, slug, secao) ou ('pin', id)."""
    link = link.strip()
    if "pin.it/" in link:
        _, final = _abre(link if link.startswith("http") else "https://" + link, json_=False)
        link = final
    u = urllib.parse.urlparse(link)
    partes = [p for p in u.path.split("/") if p]
    if partes and partes[0] == "pin":
        return ("pin", partes[1])
    if len(partes) >= 2:
        return ("pasta", partes[0], partes[1], partes[2] if len(partes) > 2 else None)
    sys.exit(f"✗ não entendi o link do Pinterest: {link}")


def pins_da_pasta(user, slug, secao=None, maximo=200):
    origem = f"/{user}/{slug}/" + (f"{secao}/" if secao else "")
    b = recurso("BoardResource", {"username": user, "slug": slug, "field_set_key": "detailed"}, origem)["data"]
    opcoes = {"board_id": b["id"], "board_url": origem, "page_size": 50}
    nome = "BoardFeedResource"
    if secao:
        s = recurso("BoardSectionResource", {"board_id": b["id"], "section_slug": secao, "username": user, "slug": slug}, origem)["data"]
        nome, opcoes = "BoardSectionPinsResource", {"section_id": s["id"], "page_size": 50}
    pins, marcador = [], None
    while len(pins) < maximo:
        if marcador:
            opcoes["bookmarks"] = [marcador]
        r = recurso(nome, opcoes, origem)
        pins += [p for p in (r.get("data") or []) if p.get("type") == "pin"]
        marcador = r.get("bookmark")
        if not marcador or marcador == "-end-":
            break
        time.sleep(0.6)
    return b.get("name") or slug, pins[:maximo]


def pin_unico(pid):
    r = recurso("PinResource", {"id": pid, "field_set_key": "detailed"}, f"/pin/{pid}/")
    return r["data"]


def slides_do_pin(p):
    """URLs (maior tamanho) do pin e de cada slide, se for carrossel ou story."""
    urls = []
    orig = (p.get("images") or {}).get("orig") or {}
    if orig.get("url"):
        urls.append(orig["url"])
    for slot in ((p.get("carousel_data") or {}).get("carousel_slots") or []):
        im = (slot.get("images") or {})
        melhor = im.get("orig") or im.get("originals") or im.get("736x") or {}
        if melhor.get("url") and melhor["url"] not in urls:
            urls.append(melhor["url"])
    for pg in ((p.get("story_pin_data") or {}).get("pages") or []):
        for bl in pg.get("blocks") or []:
            im = (bl.get("image") or {}).get("images") or {}
            melhor = im.get("originals") or im.get("orig") or im.get("736x") or {}
            if melhor.get("url") and melhor["url"] not in urls:
                urls.append(melhor["url"])
    return urls


def baixa(link, saida, maximo=200):
    saida = Path(saida)
    (saida / "img").mkdir(parents=True, exist_ok=True)
    tipo = resolve(link)
    if tipo[0] == "pin":
        nome, pins = "pin " + tipo[1], [pin_unico(tipo[1])]
    else:
        nome, pins = pins_da_pasta(tipo[1], tipo[2], tipo[3], maximo)
    indice = {"fonte": link, "nome": nome, "pins": []}
    for i, p in enumerate(pins, 1):
        urls = slides_do_pin(p)
        arqs = []
        for k, u in enumerate(urls):
            arq = f"{i:03d}" + (f"s{k}" if k else "") + ".jpg"
            destino = saida / "img" / arq
            if not destino.exists():
                dado = None
                for tentativa in (u, re.sub(r"/(originals|orig)/", "/736x/", u)):  # story às vezes só abre em 736x
                    try:
                        dado, _ = _abre(tentativa, json_=False)
                        break
                    except Exception as e:
                        erro = e
                if dado is None:  # imagem que sumiu: segue sem ela
                    print(f"  ⚠ {arq}: {erro}")
                    continue
                destino.write_bytes(dado)
                time.sleep(0.15)
            arqs.append(arq)
        indice["pins"].append({
            "n": i, "id": p.get("id"), "link": f"https://www.pinterest.com/pin/{p.get('id')}/",
            "titulo": (p.get("grid_title") or p.get("title") or "").strip(),
            "legenda": (p.get("description") or p.get("closeup_unified_description") or "").strip(),
            "alt": (p.get("auto_alt_text") or p.get("alt_text") or "").strip(),
            "cor": p.get("dominant_color"), "slides": arqs,
        })
    (saida / "indice.json").write_text(json.dumps(indice, ensure_ascii=False, indent=1), encoding="utf-8")
    total = sum(len(p["slides"]) for p in indice["pins"])
    print(f"✓ {len(indice['pins'])} pins · {total} imagens de \"{nome}\" em {saida}")
    return indice


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    mx = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 200
    baixa(sys.argv[1], sys.argv[2], mx)
