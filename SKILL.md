---
name: super-carrossel
description: "Super skill de carrossel do Augusto (Instagram 1080×1350 e LinkedIn em PDF). Do tema ao PNG pronto: escolhe a estrutura pelo objetivo, escreve 10 capas, o texto slide a slide e a legenda, ESPERA o ok, e dirige uma CENA por slide (foto criada no Gemini com o rosto da pessoa, pensada para aquela ideia) e desenha num dos 17 looks (8 do carrossel-machine do cofre + 9 desta skill; os padrões são os 3 do motor de composição revista: noturno, galeria e estudio-cor, diagramados numa grade fixa de 6 colunas com o texto sempre no mesmo eixo e o refino do design-machine do cofre), com recorte da pessoa para a palavra ficar atrás da cabeça, conferência na grade do perfil e prévia que arrasta. Nem todo slide tem foto: o carrossel é com foto, misto (padrão) ou só de texto, e a página só de texto é de revista (monumento, citação, sumário, verbete, revisão, repetição: a letra é a imagem), com a seção da linha editorial na moldura. Use quando pedirem carrossel, post em slides, 'faz um carrossel sobre…', 'transforma esse reel/vídeo em carrossel', 'refaz o slide 3', 'carrossel no estilo da referência', 'carrossel igual o do Pinterest', 'carrossel só de texto', 'carrossel sem foto', 'mais editorial', 'mais artístico', 'olha essas referências', 'extrai o estilo dessa pasta', 'engenharia reversa desse criativo' (a skill baixa a pasta do Pinterest ou lê as imagens, mede tudo e aplica: seção 0b), post de LinkedIn em documento, 'instala o super-carrossel', ou /super-carrossel. Faz parte do Agency Machine: usa o motor, os looks e as fontes do cofre de quem instalou. Mostra as artes numa tela do Claude Design (claude.ai), que abre no navegador. Para o carrossel virar vídeo, ao fim use carousel-mp4."
---

# super-carrossel

> Texto primeiro, aprovado; desenho depois. Uma ideia por slide. A capa é gancho. Nada inventado.
> **Padrão de qualidade (07/12):** cada slide tem uma foto DIRIGIDA para a ideia dele (metáfora visual com a pessoa) + tipografia de revista (palavra gigante atrás da pessoa, serifada itálica com grotesca condensada, número fantasma, cabeçalho editorial). Foto qualquer repetida com texto em cima = reprovado ("sem graça, sem criatividade").
> **Refino (07/12, 2ª rodada):** ele aprovou o salto, mas pediu menos elementos, menos linhas, texto de apoio menor e diagramação que muda de slide para slide. Padrão agora = motor de composição `revista` (K15 noturno · K16 galeria · K17 estudio-cor), seção 5c. Mostre sempre **3 variações** (uma por look) para ele escolher.
> **Inteligência de design (07/12, 4ª rodada):** ele pediu para a skill virar especialista e se autoavaliar. Agora toda peça segue `referencias/inteligencia-de-design.md` (12 leis compiladas de ~45 sites de tendência, das 291 referências do Pinterest dele e do `design-machine` do cofre) e só sai depois de passar nas **duas bancas** (seção 6b): a técnica (`motor/banca.py`, mede no pixel) e a visual (`referencias/banca-visual.md`, de preferência por um agente separado). São 3 rodadas de corrigir e redesenhar.
> **Foto, misto ou só texto + linha editorial (09/12):** ele aprovou a foto grande ("é bem nessa pegada") e pediu mais arte: "nem sempre todas as artes do carrossel vão ter imagem de fundo, às vezes alguns carrosséis vão ser somente com texto (…) preciso que tenha mais linha editorial". Agora cada slide é **cena** (foto) ou **página** (só texto, a letra é a imagem), o carrossel é com foto, misto (padrão) ou só texto, e pertence a uma **seção** da linha editorial, com o nome na moldura. Manual: `referencias/linha-editorial.md` (seção 5e).
> **Mostrar no Claude Design (09/12):** ele pediu: "quando a pessoa for usar a skill, quero que abra o claude design para mostrar as artes dele lá dentro". Tudo o que a pessoa vê abre numa tela do Claude Design, sem perguntar: o carrossel pronto (uma prancha por slide, uma fileira por variação, a legenda num post-it), o antes e depois das rodadas e a escolha do look. Seção 6c.
> **Diagramação em grade (08/12, 5ª rodada):** ele reprovou a 4ª rodada ("muito mal diagramado": texto trocando de canto, número pulando, título mudando de tamanho, pessoa sem plano). A regra antiga "o texto muda de canto a cada slide" MORREU. Agora tudo segue `referencias/diagramacao.md` (livros de grid, estudos de percepção e as referências dele medidas com régua): grade fixa de 6 colunas, um eixo à esquerda, o título pendurado na mesma linha, 3 tamanhos travados, número sempre acima do título, pessoa no mesmo plano. A variação é da foto e do esquema (A/B/C/D), nunca do sistema.

Junta três fontes num fluxo só:
1. **Motor do cofre** (`carrossel-machine` do Agency Machine): texto que mede e nunca sai cortado, aprovação travada, prévia, PDF, quadros do vídeo. É **usado, não copiado**: `motor/super.py` importa o motor do cofre **de quem instalou a skill** (`motor/cofre.py` acha onde ele está; o cofre se atualiza pelo GitHub; nada desta skill fica dentro dele e nada dele é alterado).
2. **Pesquisa** (GitHub, skills.sh e guias 2025–26): `referencias/regras-de-ouro.md`, `referencias/pesquisa-github.md`.
3. **Pinterest do Augusto** (25 pins + a rede de relacionados, 291 imagens): `referencias/biblioteca-pinterest.md` → 9 famílias visuais → 5 looks novos.

`$S` = a pasta desta skill (normalmente `~/.claude/skills/super-carrossel`) · `<cofre>` = o cofre Agency Machine da pessoa (`python3 $S/motor/super.py cofre` mostra onde) · `$M` = `<cofre>/.claude/skills/carrossel-machine` (o motor).
Tudo roda com o `python3` do sistema e o Chrome do computador. Responder sempre em PT-BR.

## Instalar (primeira vez no computador)

Esta skill é atrelada ao **Agency Machine** (versão 10 ou mais nova): sem o cofre, ela não desenha.

1. `python3 $S/motor/super.py instalar`: acha o cofre da pessoa neste computador (variável `AGENCY_MACHINE`, pasta aberta no Claude Code, lugares de costume e uma varredura curta da pasta pessoal), confere o motor, os looks, as fontes do cofre, o `design-machine`, o Chrome e o recorte do macOS, e grava o caminho em `$S/.cofre`. Não escreve nada no cofre.
2. `RESULTADO: PRONTO` → siga. `✗ Não achei o Agency Machine` → diga em português simples que a skill faz parte do Agency Machine e que primeiro é preciso instalá-lo (skill `instalar-agencia` do cofre). Cofre numa pasta fora do comum: `instalar --cofre "<pasta>"`. Versão antiga: "atualiza a agência".
3. `⚠` não impede: diga em uma linha o que fica de fora (ex.: sem Neue Haas e PolySans, que são pagas, os looks revista usam as fontes do cofre).
4. Na primeira vez (ou quando perguntarem "o que essa skill faz?"), mostre o motion de 50 s com os carrosséis-modelo: `open $S/demo/super-carrossel-motion.mp4`.

Os comandos do motor (`checar`, `desenhar`, `banca.py`…) também acham o cofre sozinhos; o `instalar` só deixa tudo conferido e explicado.

## 0 · Antes de começar (leia)

- **`referencias/diagramacao.md`** (a grade, as 12 leis de diagramação, onde o texto mora, a pessoa na grade, o proibido): manda em tudo que é posição e tamanho.
- **`referencias/linha-editorial.md`** (com foto · misto · só texto, as páginas de revista e as seções do perfil): decide, slide a slide, se é cena ou página.
- **`referencias/inteligencia-de-design.md`** (as 12 leis, capa, miolo, tipografia, composição, imagem, sequência, antipadrões) e `referencias/banca-visual.md` (a rubrica de avaliação).
- `referencias/regras-de-ouro.md` (25 regras) e `referencias/estruturas-e-ganchos.md` (8 estruturas, ganchos, CTAs).
- `$M/SKILL.md` só se for mexer no formato do `slides.json` ou em algo do motor (campos e erros estão lá).
- Se o carrossel é de um negócio do cofre Agency Machine: o `CLAUDE.md` do negócio, a `Marca/Identidade.md` (tom de voz) e o `marca.json`/Identidade visual do projeto. Grave a peça como o cofre manda (`4-Entregas/Carrossel/`, mídia na pasta de mídia).
- Regras do Augusto que valem aqui: legenda curta com 1 ação e hashtags; palavra-chave do Talk Machine sempre em modo direto; CTA de curso vai para o grupo do WhatsApp, nunca link do curso no GitHub; páginas e peças Orayon seguem o design system Orayon; ao pedir para ver, rodar `open` no Mac; trabalho pesado no SSD, final no Drive.

## 0b · Referências da pessoa → engenharia reversa

Quando a pessoa manda criativos de referência, uma pasta do computador ou um link do Pinterest (pasta, seção, pin, `pin.it`), **antes de escrever qualquer coisa** extraia o DNA delas e aplique ao pedido. Método completo, ficha e limites: `referencias/engenharia-reversa.md`.

1. `python3 motor/raio_x.py <link|pasta|urls.txt> <SSD>/super-carrossel/raio-x/<nome> --look <nome>`: baixa (Pinterest público, sem login), mede no Vision do Mac (texto com posição, rosto, olhos, olhar, paleta, peso e corte da letra, margens, eixo, esquema, densidade, gancho e CTA) e cria o look `<nome>` já na grade.
2. Abra o `raio-x.html` e 6–10 referências em tamanho cheio; preencha `ficha.md` (sistema, tipografia → fonte da skill, cor, luz e direção de arte, dispositivos T01–T36, copy).
3. Aplique: o look ajustado, a receita de cena (luz, fundo, plano, tratamento lidos) e a receita de copy (mesma fórmula de gancho, densidade e CTA, com o assunto e as provas DA PESSOA). **Leva a técnica, nunca o conteúdo:** texto, logo, nome, rosto e foto de terceiros não entram.
4. Na entrega, mostre a referência ao lado da peça: na tela do Claude Design, `--fileira "Referências" <imagens>` (seção 6c). A banca visual pergunta "mesma família, sem ser cópia?".

A pasta [CARROSSEL IDEIAS] do Augusto já tem raio-x: `<SSD>/super-carrossel/raio-x/carrossel-ideias/`.

## 1 · Pasta do cliente (uma vez por cliente)

```
<cliente>/carrossel/
  perfil.json   {"nome","arroba","foto_perfil":"fotos/perfil.jpg","marca":"marca.json","look":"cinema-escuro"}
  marca.json    cores (bg, bg2, panel, panel2, line, ink, ink2, dim, destaque, numero, paper, paper_ink, destaque_no_claro)
  fotos/        fotos do próprio cliente (+ recortes *-recorte.png)
  AAAA-MM-DD-tema/   um carrossel por pasta (slides.json, aprovacao.json, png/, previa.html, carrossel.pdf)
```
- Fora do cofre, a pasta de trabalho fica onde a pessoa guarda o trabalho dela (no computador do Augusto, o SSD: `/Volumes/SSD EXTERNO/_CLAUDE - ARQUIVOS DE TRABALHO/super-carrossel/<cliente>/`). Final no Drive do cliente/projeto.
- **Escolher o look olhando**: `python3 $S/motor/super.py amostras <cliente>/carrossel` → uma pasta por look em `amostras-de-look/`, com os looks nas fotos dele. Mostre no Claude Design (seção 6c, `--tela looks`, uma fileira por look) e grave a escolha no `perfil.json`.
- **Look novo a partir de prints que ele gosta**: estude só o jeito (ver `biblioteca-pinterest.md`), crie `looks/<nome>/` a partir do look mais parecido (`look.js`, `look.css`, `look.md`, `amostra.json`), registre a chave em `NOVOS` no `motor/super.py`, teste e mostre amostras antes de usar.

## 2 · Brief (no máximo 3 perguntas, numa mensagem)

Tema · objetivo do post (salvar, comentar, seguir, compartilhar, clicar) · para quem / qual produto. Se o resto é óbvio, decida e diga. Número de slides: 7–9 (padrão).

## 3 · Estrutura e capa

1. Escolha a estrutura pela tabela "Objetivo → estrutura" de `estruturas-e-ganchos.md` (C0 de atração para tráfego frio → skill `carrossel-c0-atracao` do cofre escreve o texto; volte aqui para desenhar).
2. Escreva **10 capas** (tipos de gancho variados, até 8 palavras) e recomende 1. As outras ficam na nota do post para teste.
3. Sugira o look (tabela abaixo), o **formato** (com foto · misto · só texto) e a **seção** da linha editorial (`linha-editorial.md` §1 e §4) e, se houver foto do cliente, qual foto vai na capa.

## 4 · Texto slide a slide (e esperar o ok)

- Um slide, uma ideia; título 3–8 palavras; corpo até ~25 palavras; o slide 2 funciona sozinho (segunda capa); resumo para print perto do fim; um CTA só.
- `destaque` = 1 a 3 palavras do título que ganham o tratamento do look. Siga o "Jeito do texto" do `look.md` do look escolhido.
- Voz do cliente; passe pelo `anti-ia` (sem "não é X, é Y", sem travessão, sem trio, sem emoji decorativo). Número, print, depoimento e história: **só do cliente**; o que faltar é `[INVENTADO]` e não vai ao ar assim.
- Grave o `slides.json` (formato em `$M/SKILL.md`; campos extras desta skill abaixo), meça e mostre:
  ```
  python3 $S/motor/super.py checar <pasta>
  ```
- **Mostre a tabela** (nº · tipo · título · apoio/itens/caixa · **imagem**: "cena: <metáfora>" ou "página: <jogada> (<fundo>)") + a legenda + as 10 capas. **Espere o ok.** Com a frase dele:
  ```
  python3 $S/motor/super.py aprovar <pasta> --ok "<frase do Augusto>"
  ```
  O desenho recusa texto não aprovado ou mudado depois do ok.

### Campos extras desta skill (além dos do motor)

| Campo | Onde | O que faz |
|---|---|---|
| `etiquetas` | topo do slides.json | 3 palavras do cabeçalho (K10, K13; K11 usa a 1ª): `["Estratégia","Autoridade","Criatividade"]` |
| `recorte` | slide | PNG da pessoa sem fundo (`super.py recortar`): a palavra gigante fica ATRÁS dela (K9, K10) ou vira adesivo com borda branca (K12) |
| `fundo` | slide | força o fundo: `escuro`, `claro` ou `cor` (K9 só `claro`; K10–K13 alternam sozinhos) |
| `rotulo` | slide | K9 palavra-fantasma · K10 a palavra gigante da capa · K11 chapéu do cabeçalho · K12 anotação à mão · K13 pré-título ("Se eu fosse você,") |
| `caixa_rotulo` | slide | K13: título em negrito da ficha branca ("NÃO É PARA VOCÊ...") |
| `lado` | slide | K14: onde fica o texto, no vazio da foto: `esq` · `dir` · `topo` · `base` |
| `num` | slide | K14: lado do número fantasma: `esq` · `dir` · `meio` · `canto` · `alto` (padrão: oposto ao texto) |
| `y` | slide | K14: altura (px) da palavra/número gigante. Regra: a cabeça cobre no máximo o pé da palavra, nunca o meio |
| `escala` | slide | K14 (legado): encolher a foto de fundo está **proibido** desde 08/12; use `pessoa.escala` ≥ 1 (ver `pessoa`) |
| `cor_fundo` | slide | K14 (legado): cor atrás da foto encolhida; com a foto sangrando não é usada |

## 5 · Direção de arte: uma cena por slide com foto

Slide de **página** (só texto) não tem cena: a jogada tipográfica está na seção 5e. No misto, gere cena só para os slides com foto.

Junto com a tabela do texto (passo 4), mostre a **lista de cenas**: uma linha por slide com a metáfora visual (ex.: "fonte demais" → ele segurando um leque de cartas, cada uma com uma letra de fonte diferente, cartas voando). O mesmo ok vale para gerar.

- **Fotos do Augusto**: só da pasta do Drive `Meu Drive/AUGUSTO CURSO/FOTOS` (as boas: estúdio branco, P&B, vista de cima, banquinho, silhueta). As antigas de `testes/cliente-augusto/fotos/` ele reprovou. Nunca a `mediagen-vDp9…` (tem texto de terceiro).
- **Gerar a cena no Gemini** (aba do Chrome, conversa nova, mesma conversa para todas as cenas do carrossel):
  1. referências do rosto leves (3 JPG de ~300 KB: frente, 3/4, perfil; `sips -Z 1200 -s format jpeg`). O seletor de arquivo do Gemini se pega trocando `HTMLInputElement.prototype.click` por um que só guarda o input (ver `referencias/direcao-de-arte.md`) e mandando os arquivos com `file_upload`.
  2. 1ª mensagem: "Create an image (vertical 4:5) … same person: face, glasses, mustache, black turtleneck …" + cena + luz da marca (rim light na cor de destaque, acento na cor de número) + **onde fica o espaço vazio** (topo 40 %, metade esquerda…) + "No text, no logos, no watermark".
  3. Próximas: "Same man, same look, same palette, new image vertical 4:5. Concept: …".
  4. Baixar pelo **botão de baixar** da imagem (1844×2304); a prévia da página é menor. O arquivo cai em `~/Downloads/Gemini_Generated_Image_*.jpeg` → mova para a pasta do carrossel, `sips -Z 1700`, `super.py recortar`.
  Cada cena leva 1–5 min: gere a próxima enquanto desenha a anterior.
- **Consertar sem gerar de novo (Nano Banana 3, desde 08/12):** se o rosto está certo e só um detalhe errou, edite a região em vez de gerar outra cena. Isso vale para um objeto no vazio do texto, fundo manchado, adereço errado ou cor fora da marca.
  - Use o editor do Gemini (Selecionar ou Apagar).
  - Se o editor não pegar, rode `super.py marcar <cena> topo|x,y,w,h…`. Sai a caixa vermelha para a conversa e a máscara com o rosto protegido.
  - Salve o look da série como estilo (@) e chame nas cenas seguintes.
  - Detalhe em `referencias/nano-banana-3.md`.
- Gemini recusou ou a pessoa saiu diferente → Flow (personagem pronto, 0 crédito) → Magnific. Imagem de outra pessoa no lugar do cliente: nunca.

## 5c · Diagramação e refino (crivo do `design-machine` do cofre)

Antes de desenhar, passe cada slide pelo crivo de `<cofre>/.claude/skills/design-machine/reference/` (`quieter`, `distill`, `layout`, `typeset`, `craft-floor`). O que virou regra:
- **Por slide, só:** título (com 1 destaque em serifada itálica), apoio de **uma frase** (40 px, máx. ~14 palavras) e a foto. Número só no slide de lista (é informação). Nada de rótulo em cima do título nem fio.
- **A grade manda (5ª rodada, `referencias/diagramacao.md`):** margens 90/180/108, 6 colunas de 135 (intervalo 18), 6 linhas de 162. Título 120/108, apoio 40/54, moldura 24: tamanhos travados, o motor não encolhe e avisa se não cabe (corte o texto). Texto sempre alinhado à esquerda numa linha de coluna; o bloco (número + título + apoio) pendura na linha 1 (y 180) no miolo inteiro. Número sempre logo acima do título, do tamanho dele.
- **Onde o texto mora:** campo `bloco` ("1-4 topo", "4-6 topo", "1-6 topo", "1-4 base"…), escolhido por um dos esquemas A/B/C/D da seção 4 do manual. Um eixo (coluna 1); o segundo (coluna 4) só quando a pessoa está à esquerda. Base só na capa, no fecho ou uma vez no miolo. Nunca um lugar novo por slide: 2–3 slides seguidos repetem o esquema.
- **Foto de fundo sangra, pessoa grande (Augusto, 08/12):** fora do papel da galeria, a foto cobre a tela inteira e **nunca encolhe**. Cabeça com ~25% da altura, ombros de borda a borda, rosto de tamanho parecido e olhos na mesma faixa no miolo (a banca mede pelo Vision e dá erro em foto encolhida). O espaço do texto vem do vazio da cena: a cena é pedida já grande e baixa (`diagramacao.md` §5). Se a cabeça bater no texto, amplie e desça; `python3 $S/motor/sangra.py <pasta>` acha o menor zoom. Se não couber, gere a cena de novo. `plano: "aberto"` só onde a distância é a ideia.
- **Sistema fixo:** moldura discreta em todo slide, sempre no mesmo lugar (`@` na coluna 1, `01 / 08` fechando a coluna 6, mono 24 px, topo em y 54), "Arrasta ⟶" só na capa e no canto oposto à pessoa (`arrasta_pos`); se a pessoa grande ocupa a base toda, ele vai para o canto onde cai em roupa lisa, nunca em rosto, mão ou adereço (a banca confere contraste e fundo calmo), grão de filme sutil por baixo do texto.
- **Palavra gigante** (`gigante`) só onde ela é a ideia: capa, virada, CTA. Ela pendura numa linha da grade (`glinha`, 1 a 6), alinhada à esquerda nas 6 colunas, e substitui o destaque no título (o motor não repete). A cabeça morde no máximo o pé da palavra (os 40% de baixo): com a foto sangrando, amplie e desça a pessoa (`motor/sangra.py` já respeita isso) ou peça a cena com o topo do cabelo em ~50%.
- **Cena já nasce na grade:** no prompt do Gemini diga onde a pessoa fica e que o resto é fundo liso, pensando no esquema (A: "subject in the lower 60%, right half; top 40% and left half plain background") e na mesma distância de câmera em todas as cenas. Em estudio-cor: papel de fundo de UMA cor, flash duro, 50 mm (vocabulário de luz/lente do dossiê `04-Mercado/Referencias/Comandos-GPT-Imagem`).
- **Slide claro** num look escuro: `fundo: "claro"`, `sem_foto: true` (só o recorte no papel, sem moldura de foto). Página só de texto: `fundo` `papel` · `escuro` · `cor` (seção 5e).

| Campo (motor revista) | O que faz |
|---|---|
| `bloco` | `"<colunas> <zona>"`: colunas `1-4`, `4-6`, `1-6`… · zona `topo` (pendura em y 180), `L2`…`L6` (pendura nessa linha), `base` (senta em y 1242), `B1`…`B5` (senta no fim da linha N). Padrão: miolo `1-4 topo`, capa `1-5 topo`, CTA `1-6 topo` |
| `bloco_apoio`, `bloco_extra` | o apoio / a lista ou o comentário em outro lugar da grade (ex.: `"1-3 base"`, `"4-6 base"`) |
| `pos`, `apoio_pos`, `extra_pos`, `largura` | antigos: ainda funcionam, convertidos para a grade (sempre alinhado à esquerda) |
| `gigante`, `glinha` (`gy`) | palavra enorme atrás da pessoa, pendurada na linha N da grade (ou em y px) |
| `pessoa` | `{x: %, y: px, escala}` move e amplia foto + recorte juntos, presos no chão. Foto de fundo: escala ≥ 1, \|x\| ≤ 50·(escala − 1), 0 ≤ y ≤ 1350·(escala − 1) (sangra; `motor/sangra.py` calcula). Encolher só no recorte do papel da galeria |
| `contorno` | espessura (px) da borda branca do recorte, uniforme em toda a volta. Galeria: adesivo, padrão 6 (em fundo escuro, 3). Outros looks: só quando pedido, 4 px sobre papel claro esconde o serrilhado do cabelo |
| `plano: "aberto"` | avisa a banca que a pessoa pequena/longe é a ideia daquele slide (fora do plano do resto) |
| `sem_foto` | usa só o recorte (papel limpo) |
| `amostras` | fichas de cor `["#hex",…]` quando a ideia é cor; posição em `amostras_css` |
| `chamada`, `acao_pos` | botão da ação no último slide e onde ele fica |
| `quebra: "destaque"` | o destaque começa numa linha só dele (equilibra as linhas do título) |
| `apoio_tarja` | apoio em tarja por linha (texto sobre foto agitada) |
| `marca_area`, `marca_tam` | `"x,y x,y …"`: a marca d'água só no objeto (pôster), o rosto fica limpo · `marca_tam` (px, padrão 28): suba para 40 quando o objeto é pequeno, a piada precisa ler no feed |
| `impresso` | `{x, y, w, rot}`: a foto inteira vira cópia impressa colada no papel (galeria) |
| `gblur` | desfoque de profundidade na palavra gigante |
| `ponte` | `{texto, x, y, tam, fonte, cor, z}`: texto que cruza a borda; repita no slide seguinte com `x − 1080`. Posicione pela TINTA (letra itálica tem recuo de ~100 px) e confira os dois slides lado a lado |
| `quadro`, `arrasta`, `grao`, `arrasta_pos` | `false` tira a moldura / o "Arrasta" / o grão; `arrasta_pos: "esq"` |
| `degraus`, `degrau` | `["Quer o", "passo", "a passo?"]`: título em escada (cada linha desce uma coluna da grade, 153 px), o apoio entra no último degrau. Para frase que É movimento (passo a passo, subir, chegar); no CTA a escada desce até o comentário |
| `apoio_largura` | largura máxima do apoio em px (2 linhas equilibradas num canto estreito, ex.: ao lado do holofote) |
| `veu_topo: "forte"` | quase apaga o que passa atrás do `@` e do contador (letras, fio de vara de pesca) |

**CTA de palavra-chave:** `bloco "1-6 topo"` com título em `degraus` (cada degrau numa coluna), pessoa apontando grande, com a foto sangrando (cena pedida com a ponta do dedo em ~50% × 88%; `"dedo": [x, y]` no slide e `motor/sangra.py` põe a ponta na borda do selo), `arte:"comentario"` em `bloco_extra:"4-6 base"`: a pílula cabe nas 3 colunas, a palavra em cor e o dedo aponta para a borda esquerda dela. **A palavra-chave aparece ESCRITA no apoio, em negrito** (`"Comenta **CRIATIVO** que eu te mando no direct."`: o motor põe em 900 na cor do destaque). Só dentro do selo ela não lê no feed (banca G1 deu 6 nas três variações). Nunca título centralizado.

## 5d · Tipografia conceitual (a letra conta a ideia)

Ele reprovou título "posto num canto" ("fonte e diagramação pobres, sem criatividade"). Regra: em cada slide pergunte **"como a letra pode SER a ideia?"** e escolha um tratamento (campo `arte`). Pelo menos metade dos slides com tratamento; no máximo um por slide.

| `arte` | O que faz | Quando usar |
|---|---|---|
| `selecao` | caixa de seleção do Figma na palavra gigante + nome de arquivo (`sel_nome`, ex.: `criativo_final_v7_AGORA_VAI.png`) | design, crítica, "amador", revisão |
| `fontes` | cada letra do destaque numa fonte diferente | excesso, bagunça, "fonte demais" |
| `aperto` | palavra esmagada + destaque fino e espaçado | espaço, respiro, sufoco |
| `marca` | marca-d'água diagonal repetida (`marca`) | genérico, copiado, banco de imagem |
| `cores` | cada letra de uma cor | cor, falta de critério, mistura |
| `caindo` | letras do destaque despencando | perder, cair, "sem gancho", queda |
| `escolha` | lista com uma opção riscada e outra marcada (`opcoes`) | virada, contraste, decisão, X × Y |
| `comentario` | campo de comentário com a palavra sendo digitada (`caixa`) | CTA de palavra-chave (Talk Machine) |

- `linhas: ["Seu criativo","tem cara de"]` = **pilha de cartaz**: cada linha estica até a largura do bloco (tamanhos diferentes por linha). Use em capa e títulos curtos de 2 linhas.
- **Fontes:** Neue Haas Display (fino 100 ao preto 900, itálico) do Mac do Augusto como voz principal + Instrument Serif itálico no destaque. As fontes "conceito" (Copyduck, Brick, Moonrock, Chunq, Stigma, Mosk, Graphik Super, PolySans, Degular, Genesize) só entram no tratamento. Ficam em `~/Library/Fonts` e a skill só aponta para elas (nunca copia). As "Trial" (Druk, Arsenica, Noka) vêm sem minúsculas ou números: não use.
- Tratamentos novos: crie mais com o mesmo critério (a forma da letra = o conceito) e acrescente a esta tabela.

## 5e · Página só de texto e linha editorial (09/12)

Manual completo: `referencias/linha-editorial.md`. O essencial:
- **Formato:** com foto · **misto (padrão)** · só texto. Teste por slide: "a cena acrescenta algo que a frase sozinha não diz?" Se não, é página.
- **A página segue o mesmo sistema:** moldura, título em L1, tamanhos e eixo. A metade de baixo, que nos slides com foto é da pessoa, recebe **uma** jogada tipográfica. Texto solto em fundo liso reprova.
- **Fundo com motivo:** `papel` (pausa, definição, CTA), `escuro` (continua as fotos), `cor` (a virada, uma vez). No misto, no máximo 2 páginas seguidas.
- **Seção:** `"secao": "Glossário"` no topo do slides.json → nome da série na moldura (coluna 4). Seções padrão do Augusto: Mito × verdade (misto, cinema) · Glossário (só texto) · Bastidor (misto, studio-machine) · Método (misto, galeria) · Manifesto (só texto).

| Campo (página) | O que faz |
|---|---|
| `fundo` | `papel` (papel quente com textura de scan) · `escuro` (o fundo do look com luz baixa) · `cor` (bloco na cor do look) |
| `monumento` | palavra ou número enorme: a tinta começa no eixo (x 90), sangra pela base (~18% do "x") e até 40 px pela direita; o motor mede o texto e nunca sobe até ele (72 px) |
| `mon_fonte`, `mon_cor` | `serifa` (padrão) · `titulo` · `contorno` · cor `acento` (padrão) · `tinta` · `fantasma` |
| `"Refe-\|rência"` (barra no monumento) | quebra a palavra longa em 2 linhas com hífen (pôster suíço): ela cresce e enche a metade de baixo em vez de sair pequena com um buraco em cima (banca visual 09/12) |
| `mon_lado: "alto"` | pendura o monumento logo abaixo do título (54 px) em vez de sangrar pela base; use na revisão, com o apoio em `bloco_apoio: "1-6 base"` |
| `caixa_tam: "grande"` | selo de comentário grande (palavra 104 px): a imagem do CTA sem foto |
| `mon_repete` | a palavra empilhada N vezes, sumindo (rotina, "de novo") |
| `classe` | verbete: `"di·re·ção · substantivo feminino"` em mono, logo acima do monumento |
| `pagina: "citacao"` + `assina` | título em serifada itálica e aspas gigantes sangrando no canto de baixo; `assina` em mono abaixo do apoio |
| `indice` | sumário: `["Roteiro","Referência","**Direção**"]` em lista grande numerada (zona `bloco_indice`, padrão `"1-6 L3"`) |
| `riscado`, `correcao` | risco à mão na palavra errada do título; a certa escrita à mão ao lado (`corr_lado` `lado` · `cima` · `baixo`) ou como monumento |
| `secao` (topo) | nome da seção/série na moldura; `"secao": false` no slide esconde |

Capa com monumento: o "Arrasta" entra no bloco, logo abaixo do texto. CTA sem foto: selo grande logo abaixo do apoio (`caixa_tam: "grande"`, `bloco_extra: "1-6 L3"`) e um "?" gigante como monumento. A palavra-chave aparece 2 vezes (apoio e selo), nunca 3. Palavra terminada em pontuação fica inteira (o motor não sangra o ponto pela direita), e o "?" sozinho senta sem perder a pinta. Modelos: `testes/cliente-augusto/m4-glossario` (só texto) e `m5-misto`.

## 5b · Outras fontes de imagem

1. Fotos do próprio cliente · 2. quadros do reel dele (`$HOME/.estudio-video/venv/bin/python $M/motor/do_video.py <reel.mp4> <pasta> --fotos 7`, prefira o bruto sem legenda) · 3. pasta do Drive dele · 4. gerador de imagem (Gemini/Flow/Magnific, skill `visual-image`) **só com o ok dele** (gasta crédito), mostrando antes o que vai gerar.
- Nunca foto de banco com outra pessoa no lugar do cliente. Imagem de filme, série ou personagem (analogia pop): só com autorização dele, anotada; senão, recorte do cliente ou imagem gerada "no clima".
- Recorte da pessoa (Vision do macOS, nada sai do computador):
  ```
  python3 $S/motor/super.py recortar <foto> [saida.png]     # padrão: <foto>-recorte.png
  ```
  O `recortar` já limpa a borda (`motor/limpa_recorte.py`: tira o halo da cor do fundo antigo, aperta a faixa semitransparente do Vision, suaviza o serrilhado e apaga poeira solta); `--sem-limpar` desliga. Recorte antigo: `/usr/bin/python3 $S/motor/limpa_recorte.py <recorte.png> [saida.png]` (precisa de numpy, que o Python do macOS tem). Guarde o bruto antes.

## 6 · Desenhar, conferir, mostrar

```
python3 $S/motor/super.py desenhar <pasta> [--look K10] [--pdf]
python3 $S/motor/folha.py <pasta>          # folha.jpg com todos os slides: CONFIRA você antes de mostrar
python3 $S/motor/super.py grade <pasta>    # grade.png: a capa como aparece no perfil (3:4) e no celular
python3 $S/motor/super.py malha <pasta>    # malha.jpg: cada slide com a grade de diagramação por cima (colunas, linhas, base)
open <pasta>/previa.html                     # prévia local, para você conferir; para a pessoa, a tela do Claude Design (6c)
```
- O motor para se algum texto não couber e diz o slide, o campo e quanto cortar: encurte, mostre e aprove de novo só aquele slide.
- Conferência antes de mostrar: palavra gigante legível (a cabeça não tapa o meio dela); texto nunca em cima de rosto, mão ou objeto da cena; nada cortado; palavra-chave legível; rosto não coberto pelo texto (ajuste `foco` ou troque a foto); capa lida na grade; enfeite não cai em cima do texto; contraste ok.
- **"Refaz o slide 3"**: mude só ele no `slides.json`, mostre, `aprovar <pasta> --slide 3 --ok "..."`, `desenhar <pasta> --slide 3`.
- **LinkedIn**: `"rede": "linkedin"` ou `--pdf` → `carrossel.pdf` (documento).
- **Versão em vídeo** (Reels): skill `carousel-mp4` a partir dos PNG aprovados.

## 6b · As duas bancas (obrigatório antes de mostrar)

```
python3 $S/motor/banca.py <pasta>     # banca técnica: banca.md, banca/ (problemas marcados), celular.jpg (tamanho do feed)
/usr/bin/python3 $S/motor/sangra.py <pasta> [--grava]   # depois da banca: escala/x/y de cada slide com a foto de fundo sangrando (menor zoom que livra o texto)
```
- **Técnica** (`banca.py`): fotografa cada slide sem texto, só com cada grupo de texto e só com a pessoa, e mede no pixel: contraste real (pior 10%), texto pequeno sobre a pessoa ou sobre fundo agitado, margem de 48 px, texto encostando em texto, tamanho no feed (apoio ≥ 30 px), 1ª linha do título muito maior que a 2ª, escala < 3:1, famílias e palavras demais. E a **grade**: bloco fora das colunas, título que não pendura/senta numa linha, texto não alinhado à esquerda, texto passando da margem de 90; e o **sistema** do carrossel: eixos (máx. 2), zona do título, altura e tamanho do título iguais, número sempre no mesmo lugar, plano da pessoa e linha dos olhos (`motor/rosto.swift`, Vision do Mac). Usa o recorte da cena mesmo quando ele não está na composição. Meta: **0 erro**.
- **Visual** (`referencias/banca-visual.md`): 10 critérios de diretor de arte, nota por slide, olhando em tamanho cheio e no `celular.jpg`. Melhor feita por um agente separado (sem o seu raciocínio), que grava a crítica num arquivo. Meta: **nenhuma nota < 8, média ≥ 9**.
- **Ciclo:** desenhar → banca técnica → banca visual → corrigir → de novo. Três rodadas é o padrão; se a banca visual ainda der nota < 8, faça a quarta (no teste do Augusto, o CTA foi refeito na 4ª). Guarde cada rodada (`rodadas/rN/`). No fim, mostre o antes e depois no Claude Design (seção 6c, `--tela antes-e-depois`).

## 6c · Mostrar no Claude Design (sempre)

**Tudo o que a pessoa vê abre no Claude Design**, a tela de pranchas do claude.ai (tipo "Design" do conector de artefatos). Não pergunte, não mostre antes em página local: ao fim de cada etapa abaixo, monte a tela e rode `open <url>` no computador dela.

| Quando | Tela (`--tela`) | Fileiras |
|---|---|---|
| Carrossel pronto, depois das bancas | `carrossel` | as 3 variações (`<v1> <v2> <v3>`), cada uma com o nome do look; com referência (0b), mais `--fileira "Referências" <imagens>` |
| Fim das rodadas das bancas (antes e depois) | `antes-e-depois` | `--fileira "Rodada 1" rodadas/r1/*-folha.jpg` … e a final como carrossel (`<v1>=Final`) |
| Escolher o look (1º carrossel do cliente) | `looks` | uma pasta de `amostras-de-look/` por look |

- Cada slide vira uma prancha de 1080×1350. Cada fileira tem o nome em cima, e a legenda fica num post-it no fim da 1ª fileira.
- A tela é privada de quem usa. Lá a pessoa compara lado a lado, comenta numa prancha e exporta (Share › Export).
- Os PNG finais continuam na pasta (seção 7).

```
R=<pasta temporária da sessão>/design-<nome>-<tela>
python3 $S/motor/design.py preparar <fileiras> --tela <tela> --raiz "$R"   # JPEG de cada imagem em $R/subir/ + lotes em $R/subir.json
```
`$R` tem de ser uma pasta que a sessão pode anexar: a pasta temporária da sessão (a do prompt), ou uma dentro da pasta aberta no Claude Code. Fora delas (SSD, Drive), o `upload_asset` recusa o arquivo.

1. **A tela.** O `preparar` diz se já existe uma tela anotada para essa `--tela` (fica em `<pasta>/claude-design.json`). Se existe, use essa: nunca crie outra para o mesmo uso. Se não existe:
   - chame `guide` com intent `design`, que dá o slug do tipo Design desta conta;
   - `create_from_type` com esse slug e o título (o tema do carrossel; "Escolher o look" na tela de looks);
   - `python3 $S/motor/design.py anotar <fileiras> --tela <tela> --slug <slug> --url <url>`.
2. **As imagens.** `upload_asset` na tela com cada lote de `$R/subir.json` (já está no formato de `files`). Grave o resultado de cada upload, como veio, em `$R/blobs.json`: o objeto, ou a lista deles se houver mais de um lote. O `montar` casa cada imagem pelo sha256.
3. **As pranchas.** `python3 $S/motor/design.py montar <fileiras> --tela <tela> --raiz "$R"`, depois `publish_files` com o slug, a versão do último resultado, `mode: "patch"` e os arquivos de `$R/enviar.json`.
4. **Abrir.** `open <url da tela>`. Diga em uma frase o que está lá e peça a escolha ali mesmo ou no chat: a variação, o look ou o slide a refazer.

- **Refazer um slide:** desenhe de novo e rode `preparar … --slide N`, suba e grave o resultado em `blobs.json`. Depois rode `montar … --slide N` e mande só essa prancha no `publish_files`, com a versão atual que o `get_artifact` dá. O índice não vai junto, para não desfazer o que a pessoa arrumou na tela.
- **Comentário na tela:** se a pessoa comentar numa prancha e mandar para o Claude, a mensagem chega nesta sessão. Trate como "refaz o slide N".
- **Sem o conector:** se as ferramentas `claude-artifacts` não aparecem, ou a pessoa não entrou no claude.ai, use a vista local:
  - o carrossel: `open <pasta>/previa.html`;
  - os looks: `escolher-look.html`;
  - as rodadas: `folha.jpg`.

  Diga em uma linha que, com o conector do claude.ai ligado, isso abre no Claude Design.

## 7 · Entregar

PNG (`png/slide-NN.png`) + PDF se for LinkedIn + legenda pronta para colar (curta, palavra-chave de busca no começo, 1 ação, até 5 hashtags; CTA de palavra-chave no modo direto do Talk Machine). Final no Drive do projeto (ou `final/` no cofre). Diga onde ficou e mande o link da tela do Claude Design (6c).

## 8 · Depois de 3 a 7 dias no ar

Pergunte (ou leia nos insights) alcance, salvamentos, envios, comentários e quanto passou do slide 1 para o 2. Anote numa linha em `<cliente>/carrossel/resultados.md` (data · tema · look · capa · números · o que aprender). Use para escolher estrutura, capa e look do próximo. Capa vencedora no cofre → `/guardar-resultado`.

## Os 17 looks

`python3 $S/motor/super.py looks` lista todos. Detalhes e "jeito do texto": `looks/<nome>/look.md` (novos) ou `$M/looks/<nome>/look.md` (cofre).

| | Look | Para quê | Origem |
|---|---|---|---|
| K1 | rosto-primeiro | criador que aparece, título enorme acima da cabeça | cofre |
| K2 | editorial-forte | agência, estúdio, premium | cofre |
| K3 | folha-limpa | lista, passo a passo, o que se salva | cofre |
| K4 | sol-nascente | dicas, prompts, dinheiro | cofre |
| K5 | jornal-mural | opinião, notícia, mito × verdade | cofre |
| K6 | estudio-suave | bem-estar, beleza, estética | cofre |
| K7 | convite | luxo discreto, eventos, alto valor | cofre |
| K8 | rolo-da-camera | criadora jovem, lifestyle | cofre |
| **K9** | **cinema-escuro** | virada pessoal, bastidor, resultado; foto escura, título fino com palavra em cor, pílula | Pinterest · João Mendes/Alencar |
| **K10** | **palavra-gigante** | manifesto e provocação; palavra serifada atrás da cabeça, papel/preto alternando | Pinterest · Alien Designs |
| **K11** | **tarja-pop** | desculpas, erros, humor; linhas em tarjas, cor que gira | Pinterest · Laura Gross/Motivos |
| **K12** | **colagem-pop** | analogia de cultura pop, storytelling; papel, polaroide, adesivo, estrelas | Pinterest · usecoolzy/Giulia Ocaña |
| **K13** | **manchete-bloco** | alerta, "não é para você", B2B; manchete pesada, ficha branca | Pinterest · G01/Nath Barbosa |
| K14 | direcao-de-arte | lista de erros/sinais, autoridade, qualquer tema com a pessoa; cena dirigida por slide, palavra gigante atrás, número fantasma, revista | refação de 07/12 (vitrine: `testes/cliente-augusto/teste-k14`) |
| **K15** | **noturno** ⭐ | cenas escuras de cinema; condensada em caixa alta + itálico; texto troca de canto | 2ª refação 07/12 (`v1-noturno`) |
| **K16** | **galeria** ⭐ | papel calmo, pessoa recortada como peça de exposição, serifada grande; premium, "menos é mais" | 2ª refação 07/12 (`v2-galeria`) |
| **K17** | **estudio-cor** ⭐ | ensaio em papel de fundo de uma cor, flash duro, foto gerada já com o vazio do texto | 2ª refação 07/12 (`v3-estudio`) |

## Erros comuns

| Mensagem | O que fazer |
|---|---|
| `o texto ainda não foi aprovado` | mostre o texto e rode `aprovar --ok "<frase>"` |
| banca: "página só de texto sem jogada tipográfica" | ponha UMA jogada na metade de baixo (monumento, citação, sumário, verbete, revisão, repetição): `linha-editorial.md` §3 |
| banca: "N páginas só de texto seguidas num carrossel misto" | troque uma página do meio por cena, ou assuma o carrossel como só texto |
| palavra-monumento ilegível (cortada demais) | palavra longa sai pequena e a direita corta; troque por uma palavra curta ou número, ou use o verbete (a `classe` soletra a palavra) |
| banca: "foto de fundo encolhida ou com borda à mostra" | a foto tem de sangrar: rode `motor/sangra.py <pasta>` (amplia e desce); se der "NÃO CABE", gere a cena de novo com o topo do cabelo na % que ela indica e a cabeça com ~25% |
| banca: "cabeça a N px do apoio" / "dedo não aponta para o selo" | meça o rosto (`rosto.swift`) e resolva `pessoa {x, y}` pela fórmula de `diagramacao.md` §5; não chute |
| `o campo "titulo" não cabe … Corte uns N%` | encurte, mostre, aprove o slide de novo |
| slide sai liso ou pintado pela metade | o `super.py` já espera a pintura antes do PNG; se ainda acontecer, refaça o recorte pelo `super.py recortar` (ele regrava o PNG). Não reduza a foto: com a regra da foto que sangra, a cena é ampliada até 1,3–1,6×, e uma foto de 1700 px fica mole (aconteceu em 08/12). Se precisar de memória, reduza só a cópia que vai para a prévia |
| `não carregou: …/._foto.jpg` | arquivo-fantasma do SSD exFAT: o `super.py` já ignora; se aparecer, a foto foi apontada direto para o `._` |
| `não achei o motor do carrossel-machine` | cofre fora do lugar: `CARROSSEL_MACHINE=<pasta da skill carrossel-machine>` |
| `não achei pessoa nem objeto em destaque` (recorte) | foto sem pessoa clara: use outra foto ou desenhe sem `recorte` |
| banca: "halo escuro" em volta da cabeça (recorte sobre papel claro) | não é franja, é a **sombra da cabeça no papel do estúdio**, que o Vision junta à pessoa. Retoque local: polígono na borda real da cabeça, papel refeito por gradiente + textura do próprio papel, sombra suave no lugar da dura, recorte menos o polígono (modelo: `motor/retoque/exemplo-sombra-da-cabeca.py`; troque o caminho, o polígono e a janela do papel). Guarde o original em `_bruto/` |
| banca: foto "granulada" / "pixelada" com `pessoa.escala` > 1 | a cena tem só 1080×1350 e está sendo ampliada. Até 1,1× passa; para mais, gere/baixe a cena maior (Flow em lote: 1817×2271; Gemini: 1792×2400): corte 4:5 e **não** reduza |
| banca: letra, fio ou objeto da foto atrás do `@` / contador | `veu_topo: "forte"` resolve o leve; o que corta a moldura se apaga da foto (retoque com o papel de volta, modelo `motor/retoque/exemplo-objeto-atras-da-moldura.py`) |

## Arquivos

- `motor/super.py` (comandos; looks do cofre + novos, `recorte`, `etiquetas`, `fundo`, `recortar`, `marcar` (edição por região do Nano Banana 3), `grade`) · `referencias/nano-banana-3.md` · `motor/super-base.js` (contraste automático, ícones genéricos, palavra que preenche a largura) · `motor/recortar.swift` · `motor/folha.py` · `motor/design.py` (telas do Claude Design: `preparar`, `anotar`, `montar`; fileiras de carrossel ou de imagens soltas).
- `referencias/linha-editorial.md` (com foto · misto · só texto, as páginas de revista, as seções do perfil) · `referencias/diagramacao.md` (o manual da grade) · `motor/rosto.swift` (rosto e linha dos olhos, para a banca) · pesquisa de diagramação no SSD em `super-carrossel/pesquisa-design/diagramacao/` (livros, estudos, referências medidas).
- **Engenharia reversa:** `referencias/engenharia-reversa.md` (método, ficha, fonte vista → fonte da skill) · `motor/pinterest.py` (baixa pasta/seção/pin público) · `motor/raio_x.py` (mede e cria o look) · `motor/raio.swift` (texto, rosto e olhar pelo Vision).
- `motor/banca.py` (banca técnica) · `motor/sangra.py` (foto de fundo sangrando: menor zoom que livra o texto) · `motor/limpa_recorte.py` (borda do recorte sem halo) · `referencias/inteligencia-de-design.md` (a inteligência compilada) · `referencias/banca-visual.md` (rubrica) · pesquisa bruta no SSD em `super-carrossel/pesquisa-design/` (01 web, 02 Pinterest, 03+ bancas visuais).
- `motor/revista.js` + `revista.css` (motor de composição dos K15–K17) · `looks/` (K9–K17) · `referencias/` (biblioteca do Pinterest, estruturas e ganchos, regras de ouro, pesquisa do GitHub).
- Testes e amostras com as fotos do Augusto: `/Volumes/SSD EXTERNO/_CLAUDE - ARQUIVOS DE TRABALHO/super-carrossel/testes/cliente-augusto/` (`amostras-de-look/escolher-look.html`).
