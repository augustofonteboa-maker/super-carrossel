# super-carrossel

Skill do Claude Code que faz carrossel de Instagram (1080×1350) e post de LinkedIn em PDF, do tema ao PNG pronto.

- Escolhe a estrutura pelo objetivo, escreve as capas, o texto slide a slide e a legenda, e espera o ok antes de desenhar.
- Cada slide é **cena** (foto criada para aquela ideia, grande e sangrando) ou **página** (só texto, de revista: a letra é a imagem).
- O carrossel é com foto, misto (padrão) ou só de texto. Cada um pertence a uma seção da linha editorial, com o nome na moldura.
- Desenha numa grade fixa de 6 colunas, em um dos looks da pasta `looks/`.
- Confere em duas bancas antes de mostrar: a técnica (`motor/banca.py`, mede no pixel) e a visual (`referencias/banca-visual.md`).

O passo a passo completo está em [SKILL.md](SKILL.md).

## O que tem aqui

| Pasta | O quê |
|---|---|
| `SKILL.md` | as instruções que o Claude segue |
| `motor/` | `super.py` (comandos), `revista.js` e `revista.css` (motor de composição), `banca.py` (banca técnica), `sangra.py`, recorte e raio-x |
| `looks/` | os looks próprios desta skill (`look.css` e ficha de cada um) |
| `referencias/` | manuais: diagramação, linha editorial, inteligência de design, banca visual, estruturas e ganchos, engenharia reversa |

## Instalar

```bash
git clone https://github.com/augustofonteboa-maker/super-carrossel ~/.claude/skills/super-carrossel
```

Precisa de:
- **macOS**: o recorte da pessoa e a detecção de rosto usam o Vision (`motor/*.swift`).
- **Google Chrome**: desenha os slides em modo sem tela.
- **Python 3** com Pillow e numpy.
- **O cofre Agency Machine** em `~/Cofres/Agency-Machine`: o `super.py` usa o motor da skill `carrossel-machine` de lá, e 8 dos looks vêm dele. Ele não está neste repositório.
- **As fontes** dos looks (Anton, Playfair Display, Instrument Serif, Caveat, JetBrains Mono, PolySans, Haas) em `~/Library/Fonts`.

## Usar

No Claude Code: `/super-carrossel` ou "faz um carrossel sobre…". Para testar o motor direto:

```bash
S=~/.claude/skills/super-carrossel
python3 $S/motor/super.py checar <pasta>
python3 $S/motor/super.py aprovar <pasta> --ok "<frase do ok>"
python3 $S/motor/super.py desenhar <pasta>
python3 $S/motor/banca.py <pasta>
```

A `<pasta>` tem um `slides.json`. Os campos estão no topo de `motor/revista.js`, e os de página só de texto em `referencias/linha-editorial.md`.
