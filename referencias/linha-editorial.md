# Linha editorial · carrossel com foto, misto ou só de texto (09/12/2026)

> **Pedido do Augusto (09/12):** ele gostou do "depois" (foto grande, sangrando) e disse que é "bem nessa pegada".
> Depois pediu: "quero algo mais artístico. Nem sempre todas as artes do carrossel vão ter imagem de fundo, às vezes alguns carrosséis vão ser somente com texto (…) preciso que tenha mais linha editorial, que sejam mais interessantes os criativos".
>
> **Na pasta dele do Pinterest:** os carrosséis que ele salvou já misturam slides com foto e páginas de texto.
> - Alien Designs (`raio-x/carrossel-ideias/img/001s2–s6`): papel claro e preto alternando; uma palavra enorme ("irrelevância"); a frase grande no meio.
> - João Mendes (`024s2–s7`): fundo escuro com textura; a palavra "Faturados" cortada pela base; cartão verde.
> - Nos dois, a capa e 1 ou 2 slides do meio têm a pessoa. O resto é página.
>
> **Modelos que provam a regra:** `testes/cliente-augusto/m4-glossario` (só texto) e `m5-misto` (o roteiro do m3 alternando foto e página).

## 1 · Três formatos de carrossel

| Formato | Quando | Como |
|---|---|---|
| **Com foto** | História com a pessoa em cena, bastidor visual, antes e depois. Vale quando cada ideia tem uma metáfora que só a cena mostra | Uma cena dirigida por slide, foto grande sangrando (`diagramacao.md` §5) |
| **Misto** (padrão) | Lista, mito × verdade, história, método | **Capa com foto**: o rosto para o feed. Página de texto onde a ideia é uma frase, uma definição, um número ou a virada. O CTA tem foto apontando ou é uma página |
| **Só texto** | Glossário, manifesto, opinião, notícia, citação, "thread". Também quando não há cena boa ou tempo de gerar | A capa é um pôster tipográfico (monumento). As páginas alternam papel e escuro, e entra 1 página de cor na virada |

Teste por slide: **"a cena acrescenta algo que a frase sozinha não diz?"** Se não acrescenta, o slide é página.
- A página não é o plano B da foto. É onde a palavra manda.
- No misto, gere cena **só** para os slides com foto: é menos tempo e menos crédito.

## 2 · A página só de texto

1. **Mesmo sistema dos slides com foto.** O que fica igual:
   - moldura, eixo à esquerda e título pendurado em L1 (y 180);
   - os 3 tamanhos e as famílias do look;
   - as regras de `diagramacao.md`.

   A página é o mesmo carrossel sem a foto, não outro carrossel.
2. **A letra é a imagem.** A metade de baixo, onde estaria a pessoa, recebe **uma** jogada tipográfica (seção 3).
   - Texto solto num fundo liso é "slide de PowerPoint" e reprova.
   - Duas jogadas no mesmo slide brigam.
3. **O fundo tem motivo:**
   - `papel`: pausa, definição, CTA calmo. Papel quente com textura de scan, nunca branco puro.
   - `escuro`: continuidade com as fotos de cinema.
   - `cor`: a virada. Uma vez por carrossel; é o bloco que muda o ritmo.
4. **Ritmo no misto:** foto e página se alternam, com no máximo 2 páginas seguidas.
   - O m5 usa F · P · F · P · F · P · F.
   - A banca técnica avisa quando há 3 ou mais páginas seguidas.
5. **Ritmo no só texto:**
   - capa no papel;
   - papel e escuro alternando no miolo;
   - cor uma vez, na virada;
   - CTA no papel.
6. **A palavra-monumento precisa ler.**
   - O motor corta ~18% da altura do "x" pela base e deixa sobrar 40 px pela direita, no máximo uma letra.
   - Palavra longa sai menor (o tamanho é limitado pela largura). Por isso prefira palavra curta ou número: "Lote", "1", "A–Z".
   - Palavra longa funciona no verbete, porque a classe acima soletra a palavra.

## 3 · As jogadas (campos do motor `revista`)

| Jogada | Campos | Conta o quê | Exemplo |
|---|---|---|---|
| **Monumento** | `monumento`, `mon_fonte` (`serifa` · `titulo` · `contorno`), `mon_cor` (`acento` · `tinta` · `fantasma`) | a ideia numa palavra | "Lote" (m4 s5) · "A–Z" na capa (m4 s1) |
| **Dado** | `monumento: "1"`, `mon_fonte: "titulo"` | quantidade, tempo, "um só" | "1" em "Tudo num pedido só" (m5 s4) |
| **Verbete** | `monumento` + `classe: "di·re·ção · substantivo feminino"` | definição, glossário. O título é a definição, o monumento é a palavra | m4 s3–s6 |
| **Citação** | `pagina: "citacao"`, `assina` | frase de efeito na voz do autor. Título em serifada itálica, aspas gigantes sangrando no canto de baixo | "A IA executa. A direção é sua." (m5 s6) |
| **Sumário** | `indice: ["Roteiro", "Referência", …]` (`**palavra**` = em cor) | o que vem a seguir: slide 2 de lista ou glossário | m4 s2 |
| **Revisão** | `riscado` (+ `correcao`, escrita à mão ao lado) | mito × verdade, crença corrigida | "IA boa é IA ~~cara.~~", com "dirigida." como monumento (m4 s7) |
| **Repetição** | `monumento` + `mon_repete: 4` | rotina, monotonia, "de novo" | "clique." empilhado e sumindo (m5 s2) |

- Também valem como jogada: `gigante`, os tratamentos de `arte` (seção 5d da SKILL), `ponte` e `degraus`.
- Na revisão, a correção pode ser escrita à mão ao lado (`correcao`, em Caveat) ou ser o próprio monumento. A segunda forma é mais forte: a palavra riscada fica em cima e a certa vira a imagem.
- **Palavra longa quebra em 2 linhas com hífen:** `"monumento": "Refe-|rência"`.
  - Ela cresce e enche a metade de baixo.
  - Em 1 linha, a palavra saía pequena e deixava um buraco de ~550 px entre o texto e ela; a banca visual deu 7 em composição (09/12).
  - A entrelinha conta o acento da linha de baixo.
- **Revisão:** `mon_lado: "alto"` põe a palavra certa logo abaixo da riscada, e o apoio senta na base (`bloco_apoio: "1-6 base"`).
  - Com a palavra certa sangrando lá embaixo, ela ficava a 800 px da riscada e a leitura se perdia.
- **CTA sem foto:**
  - `arte: "comentario"` com `caixa_tam: "grande"` e `bloco_extra: "1-6 L3"`: o selo fica logo abaixo do apoio.
  - Um "?" gigante como monumento ocupa a metade de baixo (m4 s8).
  - A palavra-chave aparece 2 vezes (apoio e selo). Com 3 (apoio, selo e monumento), a banca marcou repetição.
- Palavra terminada em pontuação fica inteira (o ponto cortado na borda parece erro). Sinal sozinho ("?") senta sem cortar a pinta.

## 4 · Linha editorial: o carrossel é uma edição de uma seção

- **Seção na moldura:** `"secao": "Glossário"` no topo do slides.json. Ela aparece na coluna 4, na mesma voz mono da moldura.
  - Cada carrossel do perfil pertence a uma seção fixa, com a mesma voz e o mesmo look.
  - Quem segue reconhece a série no feed antes de ler.
  - É o único rótulo novo. Número de edição e data, só se ele pedir: menos elementos (regra de 07/12).
- **A copy também é de revista.** Cada página tem um papel: manchete (título), linha fina (apoio), olho (citação), verbete, sumário, errata (revisão). Escreva para o papel, não um parágrafo genérico.
- **Seções padrão do Augusto** (decididas pela skill; ele pode trocar):

| Seção | Pauta | Formato | Look |
|---|---|---|---|
| Mito × verdade | crença do público corrigida | misto | cinema |
| Glossário | as palavras do ofício (roteiro, referência, lote, direção…) | só texto | cinema (papel, escuro, cor) |
| Bastidor | como ele faz, a história de virada | misto | studio-machine |
| Método | passo a passo para salvar | misto | galeria |
| Manifesto | opinião forte, uma frase por página | só texto | o da série |

- Uma seção nova entra nesta tabela, com nome curto (1–2 palavras) e formato fixo.

## 5 · No fluxo da skill

- **Passo 4 (texto):** a tabela ganha a coluna **imagem**, com "cena: <metáfora>" ou "página: <jogada> (<fundo>)". O ok dele vale para as duas.
- **Passo 5 (cenas):** gere só para os slides com foto.
- **Conferir:**
  - A banca técnica avisa página sem jogada, 3 ou mais páginas seguidas no misto e contraste do texto pequeno (o número mono do sumário clareia no escuro).
  - A banca visual lê a letra como a imagem nas páginas (`banca-visual.md`).
