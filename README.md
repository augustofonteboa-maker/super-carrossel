# super-carrossel

Skill do Claude Code que faz carrossel de Instagram (1080×1350) e post de LinkedIn em PDF, do tema ao PNG pronto.

- Escolhe a estrutura pelo objetivo, escreve as capas, o texto slide a slide e a legenda, e espera o ok antes de desenhar.
- Cada slide é **cena** (foto criada para aquela ideia, grande e sangrando) ou **página** (só texto, de revista: a letra é a imagem).
- O carrossel é com foto, misto (padrão) ou só de texto. Cada um pertence a uma seção da linha editorial, com o nome na moldura.
- Desenha numa grade fixa de 6 colunas, em um dos looks da pasta `looks/`.
- Confere em duas bancas antes de mostrar: a técnica (`motor/banca.py`, mede no pixel) e a visual (`referencias/banca-visual.md`).
- Mostra as artes no **Claude Design**, numa tela do claude.ai que abre no navegador: uma prancha por slide, as variações lado a lado e a legenda num post-it. Lá dá para comparar, comentar e exportar.

O passo a passo completo está em [SKILL.md](SKILL.md).

## Veja o que ela faz

https://github.com/user-attachments/assets/914ebcf1-2fb9-4e89-b6bd-14bdd028c924

O motion tem 50 s (o arquivo também está em [demo/super-carrossel-motion.mp4](demo/super-carrossel-motion.mp4)). Ele mostra:
- os carrosséis-modelo feitos pela skill;
- a capa separada em camadas;
- a grade e as duas bancas de conferência;
- os formatos com foto, misto e só texto;
- as jogadas tipográficas e a linha editorial.

Trilha: "Earth", de HoliznaCC0 (domínio público, CC0).

## O que tem aqui

| Pasta | O quê |
|---|---|
| `SKILL.md` | as instruções que o Claude segue |
| `motor/` | `super.py` (comandos), `revista.js` e `revista.css` (motor de composição), `banca.py` (banca técnica), `design.py` (tela do Claude Design), `sangra.py`, recorte e raio-x |
| `looks/` | os looks próprios desta skill (`look.css` e ficha de cada um) |
| `referencias/` | manuais: diagramação, linha editorial, inteligência de design, banca visual, estruturas e ganchos, engenharia reversa |

## Instalar

**Faz parte do Agency Machine.** A skill usa o motor de carrossel (`carrossel-machine`), 8 looks e as fontes do cofre Agency Machine de quem instala (versão 10 ou mais nova). Ela lê o cofre no lugar onde ele está: nada do cofre é copiado para cá, e nada dele é alterado.

1. Baixe a skill:

   ```bash
   git clone https://github.com/augustofonteboa-maker/super-carrossel ~/.claude/skills/super-carrossel
   ```

2. Confira e ligue ao seu cofre (ou peça ao Claude Code: "instala o super-carrossel"):

   ```bash
   python3 ~/.claude/skills/super-carrossel/motor/super.py instalar
   ```

   O `instalar` acha o cofre sozinho e grava o caminho em `.cofre`, nesta pasta. Ele procura, nesta ordem:
   - a variável `AGENCY_MACHINE`;
   - a pasta aberta no Claude Code;
   - `~/Cofres/Agency-Machine` e outros lugares de costume;
   - uma varredura curta na pasta pessoal.

   Ele confere o motor, os looks, as fontes, o `design-machine`, o Chrome e o recorte do macOS, e termina em `RESULTADO: PRONTO` ou diz o que falta. Se o cofre estiver numa pasta fora do comum: `instalar --cofre "<pasta do cofre>"`.

Sem o Agency Machine, a skill não desenha: o `instalar` explica como instalá-lo primeiro.

O computador precisa de:
- **macOS**, para o recorte da pessoa e a medida do rosto (Vision, `motor/*.swift`). Em outro sistema, mande o recorte pronto em PNG.
- **Google Chrome**, que desenha os slides em modo sem tela.
- **Python 3.9+** com Pillow. O numpy só é preciso para a limpeza do recorte e para o `sangra.py`.
- **Opcional:** Neue Haas Display e PolySans, que são fontes pagas. Sem elas, os looks revista usam as fontes do cofre.
- **Para abrir no Claude Design:** o conector de artefatos do claude.ai ligado no Claude Code e a conta logada no navegador. Sem ele, as artes abrem numa prévia local.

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
