#!/usr/bin/env python3
"""super-carrossel · invólucro do motor do carrossel-machine (Agency Machine).

Não copia nem altera o motor do cofre: importa o carrossel.py de lá e acrescenta
  - os looks novos desta skill (K9 a K13), além dos 8 do cofre;
  - o campo "recorte" do slide (PNG da pessoa sem fundo, para pôr a palavra ATRÁS dela);
  - "etiquetas" no alto do slides.json (as 3 palavras do cabeçalho: ["Estratégia","Autoridade","Criatividade"]);
  - o comando "recortar <foto> [saida.png]" (Vision do macOS, nada sai do computador);
  - o comando "grade <pasta>" (como a capa aparece cortada 3:4 na grade do perfil).

Os comandos são os mesmos do carrossel.py: looks · checar · aprovar · desenhar · previa · amostras.
Mais: instalar [--cofre <pasta>] (primeira vez: acha o Agency Machine da pessoa e confere tudo) · cofre (mostra onde ele está).
Motor: a skill carrossel-machine do cofre Agency Machine de quem instalou, achado pelo cofre.py.
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SKILL = AQUI.parent
sys.path.insert(0, str(AQUI))
import cofre  # noqa: E402  (acha o Agency Machine da pessoa; nada do cofre é copiado nem alterado)

if __name__ == "__main__" and sys.argv[1:2] in (["instalar"], ["cofre"]):
    sys.exit(cofre.main(sys.argv[1:]))
COFRE = cofre.motor()  # pasta da skill carrossel-machine do cofre
sys.path.insert(0, str(COFRE / "motor"))
import carrossel as cm  # noqa: E402

NOVOS = {"K9": "cinema-escuro", "K10": "palavra-gigante", "K11": "tarja-pop",
         "K12": "colagem-pop", "K13": "manchete-bloco", "K14": "direcao-de-arte",
         "K15": "noturno", "K16": "galeria", "K17": "estudio-cor"}
REVISTA = {"noturno", "galeria", "estudio-cor"}  # looks do motor de composição revista.js
# look novo na pasta looks/ (ex.: gerado pela engenharia reversa, raio_x.py) entra sozinho, sem código K;
# se o look.js usa o motor revista (SC.revista), ganha a grade e o CSS do revista.js
for _d in sorted((SKILL / "looks").iterdir()):
    _js = _d / "look.js"
    if _js.exists():
        if _d.name not in NOVOS.values():
            NOVOS["X-" + _d.name.upper()] = _d.name
        if "SC.revista(" in _js.read_text(encoding="utf-8"):
            REVISTA.add(_d.name)

# fontes de display instaladas no Mac do dono (usadas por referência, nunca copiadas para a skill).
# Sem o arquivo, o CSS cai na Bricolage/Instrument do motor.
FONTES_MAC = Path(os.environ.get("SUPER_FONTES", "~/Library/Fonts")).expanduser()
FONTES_EXTRA = [  # família, arquivo, peso, estilo
    ("Haas", "neuehaasdisplaythin.ttf", 100, "normal"), ("Haas", "neuehaasdisplaythinitalic.ttf", 100, "italic"),
    ("Haas", "neuehaasdisplaylight.ttf", 300, "normal"), ("Haas", "neuehaasdisplayroman.ttf", 400, "normal"),
    ("Haas", "neuehaasdisplaymediu.ttf", 500, "normal"), ("Haas", "neuehaasdisplaybold.ttf", 700, "normal"),
    ("Haas", "neuehaasdisplayblack.ttf", 900, "normal"), ("Haas", "neuehaasdisplayblackitalic.ttf", 900, "italic"),
    ("Graphik", "Graphik-Super.ttf", 900, "normal"), ("Mosk", "Mosk Ultra-Bold 900.ttf", 900, "normal"),
    ("PolySans", "PolySans-Bulky.ttf", 800, "normal"), ("PolySans", "PolySans-Median.ttf", 500, "normal"), ("PolySans", "PolySans-Neutral.ttf", 400, "normal"), ("Genesize", "Genesize Grotesk.otf", 400, "normal"),
    ("Brick", "Brick.otf", 400, "normal"), ("Moonrock", "Moonrock.otf", 400, "normal"),
    ("Copyduck", "Copyduck.otf", 400, "normal"), ("Chunq", "Chunq.ttf", 400, "normal"),
    ("Stigma", "Stigma Poster.ttf", 400, "normal"), ("Degular", "DegularDisplay-Black.otf", 900, "normal"),
]


def css_fontes_mac():
    out = []
    for fam, arq, peso, est in FONTES_EXTRA:
        f = FONTES_MAC / arq
        if f.exists():
            out.append(f'@font-face{{font-family:"{fam}";src:url("{f.as_uri()}");font-weight:{peso};font-style:{est};font-display:block}}')
    return "\n".join(out)

# uma pasta só com todos os looks (atalhos para os do cofre + os desta skill), refeita a cada uso
UNIDOS = SKILL / ".looks-unidos"
UNIDOS.mkdir(exist_ok=True)
for origem in (COFRE / "looks", SKILL / "looks"):
    for d in origem.iterdir():
        if (d / "look.js").exists():
            lk = UNIDOS / d.name
            if lk.is_symlink() or lk.exists():
                if lk.is_symlink() and Path(os.readlink(lk)) == d:
                    continue
                if lk.is_dir() and not lk.is_symlink():
                    shutil.rmtree(lk)
                else:
                    lk.unlink()
            try:
                lk.symlink_to(d, target_is_directory=True)
            except OSError:  # Windows sem permissão de atalho: copia
                shutil.copytree(d, lk)
cm.LOOKS_DIR = UNIDOS
cm.LOOKS.update(NOVOS)

_html_original = cm.html_slide


def _html_slide(pasta, dados, perfil, marca, look, n):
    """Mesmo HTML do motor + window.CARROSSEL.extra (etiquetas, recorte, cores da marca, slides vizinhos)."""
    pagina = _html_original(pasta, dados, perfil, marca, look, n)
    s = dados["slides"][n - 1]
    rec = s.get("recorte")
    extra = {
        "etiquetas": dados.get("etiquetas") or [],
        "secao": dados.get("secao"),  # nome da seção/série na moldura (linha editorial, referencias/linha-editorial.md)
        "recorte": cm.uri(cm.resolve_foto(pasta, perfil, rec)) if rec else None,
        "tipos": [x.get("tipo", "conteudo") for x in dados["slides"]],
        "fundo": s.get("fundo"),  # "escuro" | "claro" | "cor" : força o fundo do slide nos looks que alternam
        "malha": os.environ.get("SC_MALHA") == "1",  # super.py malha: grade desenhada por cima para conferir
    }
    js = "<script>window.CARROSSEL.extra=" + json.dumps(extra, ensure_ascii=False).replace("</", "<\\/") + ";</script>"
    pagina = pagina.replace('<script src="', js + '\n<script src="', 1)
    if look in NOVOS.values():
        base = f'<script src="{cm.uri(AQUI / "super-base.js")}"></script>\n'
        if look in REVISTA:
            base += f'<script src="{cm.uri(AQUI / "revista.js")}"></script>\n'
            i = pagina.find("look.css")
            i = pagina.rfind("<link", 0, i)  # antes do look.css, para o tema do look mandar
            pagina = (pagina[:i] + f'<style>{css_fontes_mac()}</style>\n<link rel="stylesheet" href="{cm.uri(AQUI / "revista.css")}">\n'
                      + pagina[i:])
        pagina = pagina.replace("<script>Carrossel.monta();</script>", base + "<script>Carrossel.monta();</script>")
    return pagina


cm.html_slide = _html_slide

# disco exFAT (SSD externo) cria "._foto.jpg" ao lado de cada arquivo; o motor não pode tomar isso por foto.
# Recorte (-recorte.png) também não entra como foto de amostra.
_glob_original = Path.glob


def _glob_sem_fantasma(self, padrao, *a, **k):
    for p in _glob_original(self, padrao, *a, **k):
        if p.name.startswith("._") or p.stem.endswith("-recorte"):
            continue
        yield p


Path.glob = _glob_sem_fantasma

# Foto grande + recorte em PNG: o Chrome sem tela às vezes fotografa antes de pintar tudo (slide liso ou
# pintado pela metade). Antes de cada PNG: aba na frente, imagens decodificadas, dois quadros de tela e uma
# pausa curta.
_png_original = cm.Navegador.png


def _png_pintado(self, s, destino, largura=None, altura=None):
    import time
    try:
        self.manda("Page.bringToFront", {}, s)
    except RuntimeError:
        pass
    self.avalia(s, "Promise.all([...document.images].map(i=>i.decode?i.decode().catch(()=>0):0))"
                   ".then(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(1)))))")
    time.sleep(0.35)
    return _png_original(self, s, destino, largura, altura)


cm.Navegador.png = _png_pintado


def cmd_recortar(argv):
    if not argv:
        sys.exit("uso: super.py recortar <foto> [saida.png]")
    foto = Path(argv[0]).resolve()
    argv = [x for x in argv if x != "--sem-limpar"] + (["--sem-limpar"] if "--sem-limpar" in argv else [])
    saida = Path(argv[1]).resolve() if len(argv) > 1 and argv[1] != "--sem-limpar" else foto.with_name(foto.stem + "-recorte.png")
    r = subprocess.run(["swift", str(AQUI / "recortar.swift"), str(foto), str(saida)], capture_output=True, text=True)
    sys.stderr.write(r.stderr)
    if r.returncode == 0:
        # o PNG do Vision trava a pintura do Chrome sem tela; regravado pelo Pillow, abre normal
        from PIL import Image
        im = Image.open(saida).convert("RGBA")
        im.save(saida, optimize=True)
        print(f"✓ recorte: {saida}")
        # borda limpa por padrão (sem halo da cor do fundo, sem serrilhado); --sem-limpar desliga
        if "--sem-limpar" not in argv:
            py = sys.executable
            if subprocess.run([py, "-c", "import numpy"], capture_output=True).returncode != 0:
                py = "/usr/bin/python3"
            subprocess.run([py, str(AQUI / "limpa_recorte.py"), str(saida)])
    sys.exit(r.returncode)


def cmd_marcar(argv):
    """Prepara a edição por região do Nano Banana 3 (só aquele pedaço muda; o resto, rosto incluso, fica igual).
    uso: super.py marcar <cena> <caixa> [<caixa> ...] [--com-rosto]
      caixa = x,y,w,h em px da cena ou em % (ex.: 0,0,100%,42%  ·  topo=0,0,100%,45%)
    Sai, ao lado da cena:
      <cena>-marcada.jpg  caixa vermelha desenhada (para a conversa do Gemini: "edit only inside the red box: …")
      <cena>-mascara.png  máscara binária do tamanho exato da cena, sem perda: branco = editar, preto = manter
                          (para quem usa máscara: Flow/editor/API). O rosto sai preto (protegido) salvo --com-rosto."""
    if len(argv) < 2:
        sys.exit(cmd_marcar.__doc__)
    from PIL import Image, ImageDraw
    cena = Path(argv[0]).resolve()
    im = Image.open(cena).convert("RGB")
    W, H = im.size
    caixas = []
    for a in argv[1:]:
        if a.startswith("--"):
            continue
        a = {"topo": "0,0,100%,45%", "base": "0,55%,100%,45%", "esquerda": "0,0,50%,100%", "direita": "50%,0,50%,100%"}.get(a, a)
        v = [s.strip() for s in a.split(",")]
        if len(v) != 4:
            sys.exit(f"✗ caixa inválida: {a} (use x,y,w,h)")
        n = [float(s[:-1]) / 100 * (W if i % 2 == 0 else H) if s.endswith("%") else float(s) for i, s in enumerate(v)]
        caixas.append((round(n[0]), round(n[1]), round(n[0] + n[2]), round(n[1] + n[3])))
    masc = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(masc)
    for c in caixas:
        d.rectangle(c, fill=255)
    if "--com-rosto" not in argv:
        r = subprocess.run(["swift", str(AQUI / "rosto.swift"), str(cena)], capture_output=True, text=True, timeout=120)
        try:
            for f in json.loads(r.stdout.strip().splitlines()[-1]).get("rostos", []):
                m = 0.35  # cabelo, orelhas e queixo também ficam protegidos
                d.rectangle((f["x"] - f["w"] * m, f["y"] - f["h"] * (m + .25), f["x"] + f["w"] * (1 + m), f["y"] + f["h"] * (1 + m)), fill=0)
                print(f"  rosto protegido: {round(f['x'])},{round(f['y'])} {round(f['w'])}×{round(f['h'])}")
        except Exception:
            print("  ⚠ não achei rosto: a máscara vale só pelas caixas")
    masc.convert("1").convert("L").save(cena.with_name(cena.stem + "-mascara.png"), optimize=True)
    marc = im.copy()
    dm = ImageDraw.Draw(marc)
    esp = max(6, W // 180)
    for c in caixas:
        dm.rectangle(c, outline=(255, 0, 0), width=esp)
    marc.save(cena.with_name(cena.stem + "-marcada.jpg"), quality=92)
    print(f"✓ {cena.stem}-marcada.jpg (caixa vermelha) · {cena.stem}-mascara.png ({W}×{H}, branco = editar)")


def cmd_grade(argv):
    """Folha com a capa inteira e como ela aparece na grade do perfil (3:4, corta ~34 px de cada lado)."""
    if not argv:
        sys.exit("uso: super.py grade <pasta-do-carrossel>")
    pasta = Path(argv[0]).resolve()
    png = pasta / "png" / "slide-01.png"
    if not png.exists():
        sys.exit(f"✗ desenhe antes: falta {png}")
    html_p = pasta / "grade.html"
    html_p.write_text(f"""<!doctype html><meta charset="utf-8"><style>
body{{margin:0;background:#fff;display:flex;gap:60px;padding:40px;font:600 22px system-ui;color:#333;align-items:flex-start}}
figure{{margin:0}} .g{{width:337px;height:450px;overflow:hidden;position:relative;border:1px solid #ddd}}
.g img{{position:absolute;height:450px;left:50%;transform:translateX(-50%)}} .f img{{width:540px}}
.mini{{display:grid;grid-template-columns:repeat(3,112px);gap:3px}} .mini div{{width:112px;height:150px;background:#e9e9e9;overflow:hidden;position:relative}}
.mini img{{position:absolute;height:150px;left:50%;transform:translateX(-50%)}}</style>
<figure class="f"><img src="png/slide-01.png"><figcaption>capa inteira (1080×1350)</figcaption></figure>
<figure><div class="g"><img src="png/slide-01.png"></div><figcaption>na grade do perfil (3:4)</figcaption></figure>
<figure><div class="mini"><div></div><div><img src="png/slide-01.png"></div><div></div><div></div><div></div><div></div></div>
<figcaption>tamanho real no celular</figcaption></figure>""", encoding="utf-8")
    cm.fotografa(html_p, pasta / "grade.png", 1500, 860)
    print(f"✓ {pasta / 'grade.png'}")


def cmd_malha(argv):
    """Desenha os slides com a grade por cima (colunas, linhas, linha de base) em <pasta>/malha/ e monta malha.jpg."""
    if not argv:
        sys.exit("uso: super.py malha <pasta-do-carrossel>")
    pasta, dados, perfil, marca = cm.carrega(argv[0])
    look = cm.look_do(dados, perfil, None)
    saida = Path(pasta) / "malha"
    os.environ["SC_MALHA"] = "1"
    alvo = list(range(1, len(dados["slides"]) + 1))
    arqs = cm.prepara(pasta, dados, perfil, marca, look, alvo, saida)
    (saida / "png").mkdir(parents=True, exist_ok=True)
    if cm.processa(arqs, saida / "png"):
        sys.exit("✗ tem texto que não cabe: rode desenhar antes")
    subprocess.run([sys.executable, str(AQUI / "folha.py"), str(saida), str(Path(pasta) / "malha.jpg")])


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "recortar":
        cmd_recortar(sys.argv[2:])
    elif len(sys.argv) > 1 and sys.argv[1] == "marcar":
        cmd_marcar(sys.argv[2:])
    elif len(sys.argv) > 1 and sys.argv[1] == "grade":
        cmd_grade(sys.argv[2:])
    elif len(sys.argv) > 1 and sys.argv[1] == "malha":
        cmd_malha(sys.argv[2:])
    else:
        cm.main()
