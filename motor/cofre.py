#!/usr/bin/env python3
"""super-carrossel · acha o cofre Agency Machine DA PESSOA neste computador.

A skill faz parte do Agency Machine: o motor de texto, a prévia, 8 looks e as fontes vêm da skill
`carrossel-machine` do cofre de quem instalou. Nada do cofre é copiado nem alterado: a skill lê de lá.

Ordem da busca (a primeira que achar um cofre válido vence):
  1. --cofre <pasta> no `instalar` (grava a escolha)
  2. variável AGENCY_MACHINE=<raiz do cofre> (ou a antiga CARROSSEL_MACHINE=<pasta da carrossel-machine>)
  3. o caminho gravado na última instalação (arquivo .cofre desta skill, fora do git)
  4. a skill instalada dentro de um cofre (as pastas acima dela)
  5. a pasta onde o Claude Code está aberto e as de cima
  6. os lugares de costume (~/Cofres/Agency-Machine, ~/Agency-Machine, Documentos, Mesa)
  7. uma varredura curta na pasta pessoal (até 4 níveis, ~10 s)

Uso direto:
  python3 super.py instalar [--cofre <pasta>]   confere tudo, grava o caminho e diz o que falta
  python3 super.py cofre                         mostra a raiz do cofre (ou o erro)
"""
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
GRAVADO = SKILL / ".cofre"
VERSAO_MINIMA = 10
MOTOR_REL = Path(".claude/skills/carrossel-machine")
PULAR = {"Library", "AppData", "node_modules", ".git", ".Trash", "Applications", "Movies", "Music",
         "Pictures", "Public", ".cache", ".npm", ".local", ".venv", "venv", "__pycache__", "Volumes"}

SEM_COFRE = (
    "✗ Não achei o Agency Machine neste computador.\n"
    "  O super-carrossel faz parte do Agency Machine: ele usa o motor de carrossel, os looks e as fontes do seu cofre.\n"
    "  · Se você ainda não instalou o Agency Machine: abra o Claude Code e peça \"instala o Agency Machine\".\n"
    "  · Se o cofre está numa pasta fora do comum: python3 super.py instalar --cofre \"<pasta do cofre>\"."
)


def versao(raiz):
    """'10.14.4' → (10, 14, 4); sem arquivo VERSION → None."""
    try:
        txt = (Path(raiz) / "VERSION").read_text(encoding="utf-8").strip()
    except OSError:
        return None
    nums = re.findall(r"\d+", txt)
    return tuple(int(n) for n in nums[:3]) if nums else None


def e_cofre(raiz):
    raiz = Path(raiz)
    return ((raiz / "VERSION").is_file() and (raiz / MOTOR_REL / "motor" / "carrossel.py").is_file()
            and (raiz / MOTOR_REL / "looks").is_dir())


def _raiz_de(p):
    """Aceita a raiz do cofre, a pasta da carrossel-machine ou qualquer pasta dentro do cofre."""
    p = Path(p).expanduser()
    for c in (p, *p.parents):
        if e_cofre(c):
            return c.resolve()
    return None


def _varredura(inicio, profundidade=4, limite_s=10.0):
    achados, fim = [], time.time() + limite_s
    fila = [(Path(inicio), 0)]
    while fila and time.time() < fim:
        pasta, nivel = fila.pop(0)
        try:
            itens = list(os.scandir(pasta))
        except OSError:
            continue
        for it in itens:
            if it.name in PULAR or it.name.startswith(".") or not it.is_dir():
                continue
            p = Path(it.path)
            if e_cofre(p):
                achados.append(p.resolve())
            elif nivel + 1 < profundidade:
                fila.append((p, nivel + 1))
    return achados


def candidatos():
    """Gera (de onde veio, raiz) na ordem da busca, sem a varredura."""
    env = os.environ.get("AGENCY_MACHINE") or os.environ.get("CARROSSEL_MACHINE")
    if env:
        yield "variável de ambiente", env
    if GRAVADO.is_file():
        yield "última instalação", GRAVADO.read_text(encoding="utf-8").strip()
    yield "a skill está dentro do cofre", SKILL
    yield "pasta aberta no Claude Code", Path.cwd()
    casa = Path.home()
    for rel in ("Cofres/Agency-Machine", "Agency-Machine", "Agency Machine", "Documents/Agency-Machine",
                "Documentos/Agency-Machine", "Desktop/Agency-Machine"):
        yield "lugar de costume", casa / rel
    if (casa / "Cofres").is_dir():
        for d in sorted((casa / "Cofres").iterdir()):
            yield "lugar de costume", d


def acha(varrer=True):
    """Raiz do cofre válida (Path) ou None. Com mais de um cofre na varredura, fica o de versão mais alta."""
    for _, c in candidatos():
        r = _raiz_de(c)
        if r:
            return r
    if varrer:
        achados = _varredura(Path.home())
        if achados:
            return max(achados, key=lambda r: versao(r) or (0,))
    return None


def raiz():
    """Para o motor: a raiz do cofre, ou sai com a mensagem de instalação."""
    r = acha()
    if not r:
        sys.exit(SEM_COFRE)
    v = versao(r)
    if v and v[0] < VERSAO_MINIMA:
        sys.exit(f"✗ O seu Agency Machine é da versão {'.'.join(map(str, v))}; o super-carrossel pede a {VERSAO_MINIMA} ou mais nova.\n"
                 "  Peça \"atualiza a agência\" no Claude Code e depois tente de novo.")
    if not GRAVADO.is_file() or GRAVADO.read_text(encoding="utf-8").strip() != str(r):
        try:
            GRAVADO.write_text(str(r), encoding="utf-8")  # da próxima vez não precisa procurar
        except OSError:
            pass
    return r


def motor():
    """Pasta da skill carrossel-machine do cofre (o que o super.py importa)."""
    return raiz() / MOTOR_REL


# ------------------------------------------------------------------ instalar
FONTES_OPCIONAIS = ["neuehaasdisplayroman.ttf", "PolySans-Bulky.ttf"]  # pagas: sem elas, o look usa as do cofre


def instalar(argv):
    escolha = None
    if "--cofre" in argv:
        i = argv.index("--cofre")
        if i + 1 >= len(argv):
            sys.exit("✗ faltou a pasta: --cofre \"<pasta do cofre>\"")
        escolha = _raiz_de(argv[i + 1])
        if not escolha:
            sys.exit(f"✗ {argv[i + 1]} não é um cofre do Agency Machine (falta {MOTOR_REL}/motor/carrossel.py).")
        GRAVADO.write_text(str(escolha), encoding="utf-8")
    r = escolha or acha()
    if not r:
        print(SEM_COFRE)
        return 1
    ok, falta, aviso = [], [], []
    v = versao(r)
    vtxt = ".".join(map(str, v)) if v else "sem número"
    (ok if v and v[0] >= VERSAO_MINIMA else falta).append(f"Agency Machine {vtxt} em {r}"
                                                          + ("" if v and v[0] >= VERSAO_MINIMA else f" (pede {VERSAO_MINIMA}+: \"atualiza a agência\")"))
    GRAVADO.write_text(str(r), encoding="utf-8")
    m = r / MOTOR_REL
    looks = [d.name for d in (m / "looks").iterdir() if (d / "look.js").exists()]
    ok.append(f"motor do carrossel-machine e {len(looks)} looks do cofre")
    fontes = m.parent / "estudio-video" / "fontes"
    (ok if fontes.is_dir() else falta).append("fontes do cofre (estudio-video/fontes)" if fontes.is_dir()
                                              else "fontes do cofre: falta a skill estudio-video (\"atualiza a agência\")")
    dm = r / ".claude/skills/design-machine/reference"
    (ok if dm.is_dir() else aviso).append("crivo do design-machine" if dm.is_dir()
                                          else "sem o design-machine: o crivo de design da seção 5c fica de fora")
    # computador
    if sys.version_info < (3, 9):
        falta.append(f"Python {sys.version.split()[0]}: pede 3.9 ou mais novo")
    try:
        __import__("PIL")
    except ImportError:
        falta.append(f"Pillow: rode  {sys.executable} -m pip install Pillow")
    try:
        __import__("numpy")
    except ImportError:  # só o recorte limpo e o sangra.py usam; o super.py já cai no Python do macOS
        mac = Path("/usr/bin/python3")
        if not (mac.exists() and subprocess.run([str(mac), "-c", "import numpy"], capture_output=True).returncode == 0):
            aviso.append(f"sem numpy: a limpeza do recorte e o sangra.py não rodam ({sys.executable} -m pip install numpy)")
    sys.path.insert(0, str(m / "motor"))
    try:
        import carrossel as cm  # noqa: E402
        (ok if cm.acha_chrome() else falta).append("Google Chrome" if cm.acha_chrome() else "Google Chrome (instale pelo site do Google)")
    except Exception as e:  # noqa: BLE001
        aviso.append(f"não consegui conferir o Chrome ({e})")
    if sys.platform == "darwin":
        sw = shutil.which("swift")
        (ok if sw else aviso).append("swift do macOS (recorte da pessoa e rosto)" if sw else
                                     "sem o swift: recorte da pessoa e medida do rosto não funcionam (xcode-select --install)")
    else:
        aviso.append("recorte da pessoa e medida do rosto usam o Vision do macOS: neste sistema, mande o recorte pronto (PNG sem fundo)")
    fm = Path(os.environ.get("SUPER_FONTES", "~/Library/Fonts")).expanduser()
    if not any((fm / f).exists() for f in FONTES_OPCIONAIS):
        aviso.append("Neue Haas Display e PolySans não estão instaladas (são pagas): os looks revista usam as fontes do cofre no lugar")
    print("super-carrossel · instalação")
    for t in ok:
        print("  ✓", t)
    for t in aviso:
        print("  ⚠", t)
    for t in falta:
        print("  ✗", t)
    print("RESULTADO:", "PRONTO" if not falta else "FALTA " + str(len(falta)))
    return 0 if not falta else 1


def main(argv):
    if argv and argv[0] == "instalar":
        return instalar(argv[1:])
    if argv and argv[0] == "cofre":
        print(raiz())
        return 0
    print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
