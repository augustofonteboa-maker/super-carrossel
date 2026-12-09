# Diagramação · o manual da grade (super-carrossel)

> 08/12/2026. O Augusto reprovou a 4ª rodada: "está muito mal diagramado". O diagnóstico confirmou: cada slide inventava a posição do texto (esquerda, direita, centro), o número pulava de canto, o tamanho do título mudava, a pessoa mudava de escala e sobrava vazio morto. Não havia sistema.
> Este manual junta três estudos (o bruto, com as URLs, fica no SSD em `super-carrossel/pesquisa-design/diagramacao/`):
> `01-livros.md` (Müller-Brockmann, Tschichold, Gerstner, Samara, Elam, Vignelli, Ruder, Bringhurst, Lupton, Robin Williams, Alex W. White, Jan V. White, Tondreau, Rafael Souza Silva, Collaro) ·
> `02-estudos-e-pratica.md` (Gestalt, Arnheim, rastreamento ocular da NN/g, gaze cueing, zona segura do Instagram, guias de carrossel) ·
> `03-referencias-medidas.md` (9 carrosséis da pasta do Pinterest dele medidos com régua, folhas com a grade em `refs-grade/`).
> O motor `revista` (K15–K17) já desenha assim; a banca técnica confere.

## 1 · As 12 leis

1. **O sistema vem antes da criatividade.** A grade é um programa: a variação acontece DENTRO dela (Müller-Brockmann; Gerstner, "programa em vez de solução"). Mudar margem, eixo, tamanho ou altura do título de um slide para o outro é o que faz parecer amador. Nas referências medidas, o que varia é a foto, o fundo e uma palavra em cor; a posição não (R07: tudo fixo em 6 slides).
2. **Margens fixas e generosas.** 90 px nas laterais (medido: 90–100 nas referências; cobre o corte 3:4 do perfil, que tira ~34 px de cada lado), 180 em cima (a moldura mora dentro) e 108 embaixo. O rodapé maior que o topo é proporção clássica (Tschichold). Nada essencial fora da área útil.
3. **Um eixo.** Todo texto alinhado à esquerda, numa linha de coluna (Tschichold, Ruder, Vignelli, Robin Williams). Centralizado e alinhado à direita estão proibidos: centralizar "mata o espaço" e desalinha o carrossel. Segundo eixo só quando a foto ocupa o lado esquerdo (medido: mediana de 2 eixos por carrossel, o 2º só com imagem do outro lado). Nunca 3.
4. **Uma linha de título.** O título PENDURA na mesma linha (o topo da maiúscula em y = 180) em todos os slides do miolo. Medido: o topo do título varia no máximo 60 px dentro de um carrossel bom. Sentar o bloco na linha de base (y = 1242) é para capa, fecho ou, no máximo uma vez no miolo, quando a cena não deixa o topo livre.
5. **Três tamanhos, travados.** Título, apoio e moldura (Vignelli: 1 ou 2 tamanhos por página; medido: 2–3 por carrossel). Se o texto não cabe, corta-se o texto, nunca a fonte (o motor trava o tamanho e avisa). A capa pode ter o título 1,3×; a palavra gigante é imagem, não tamanho de texto.
6. **Contraste de escala de verdade.** Título ≈ 3× o apoio (Robin Williams: "se é diferente, que seja MUITO diferente"). Apoio nunca abaixo de 36 px (no feed, 1080 vira ~390 pt). A hierarquia tem 3 níveis no máximo (NN/g, "layer-cake": título + uma frase basta).
7. **Proximidade agrupa.** Número, título e apoio são UM bloco, colados (Gestalt; Robin Williams). Número → título 36 px; título → apoio 45 px. O número da lista mora sempre no mesmo lugar: logo acima do título, no mesmo eixo, do tamanho do título (a diferença é cor e peso). Nunca em canto próprio.
8. **Tudo no ritmo da grade.** Entrelinhas múltiplas de 18 (título 108, apoio 54); o bloco pendura e senta nas linhas da grade (Bringhurst, Lupton: o espaço vertical é múltiplo da entrelinha). A foto e os objetos ocupam campos inteiros e sangram por uma borda (Müller-Brockmann, Samara).
9. **A pessoa no mesmo plano.** Mesma escala de rosto e mesma faixa dos olhos nos slides do miolo; corte sempre na mesma altura do corpo, nunca numa articulação. Mudar o plano só quando a distância É a ideia (ex.: "nada respira", a pessoa pequena), e marcar `plano: "aberto"`. A capa pode ser maior.
10. **Pessoa de um lado, texto do outro, o olhar entrando.** O olhar e o gesto da pessoa guiam o do leitor (gaze cueing: Breeze 2009; Frontiers in Psychology 2017). Texto no lado para onde ela olha ou aponta; olhar para a câmera só na capa. Rosto nunca sob texto.
11. **Um vazio só, com direção.** O espaço vazio é elemento ativo e se projeta (Ruder, Alex W. White): reserve UMA zona de respiro contígua ao bloco, do lado do olhar. Buraco solto no meio (vazio morto) é defeito. Texto + pessoa ocupam juntos ≥ 75% da área útil.
12. **Uma dominância por slide.** Um elemento manda (o título, a palavra gigante ou a pessoa); peso igual entre dois elementos = briga (Jan V. White, Alex W. White). Sem fio, sem caixa: separe com espaço (Tschichold).

## 2 · A grade 1080 × 1350

```
x:  90 ┃c1 135┃18┃c2 135┃18┃c3 135┃18┃c4 135┃18┃c5 135┃18┃c6 135┃ 990
    colunas começam em 90 · 243 · 396 · 549 · 702 · 855  (largura de n colunas: 135n + 18(n−1) = 135 · 288 · 441 · 594 · 747 · 900)
y:  0–180  margem de cima (moldura: @ e 01/08 com o topo da letra em y = 54)
    L1 180 ─ 342 · L2 360 ─ 522 · L3 540 ─ 702 · L4 720 ─ 882 · L5 900 ─ 1062 · L6 1080 ─ 1242
    1242 linha de base · 1242–1350 margem de baixo ("Arrasta" com a base da letra em y = 1296)
```
- Módulo 135 × 162 = 4:5, a proporção da própria página (Tschichold: o bloco segue a proporção da folha).
- Unidade 18 px: entrelinhas e distâncias são múltiplas dela.
- 1/3 da altura = y 450 (fim de L2 ± meio intervalo): faixa natural dos olhos quando o texto está em cima.
- Conferir: `python3 motor/super.py malha <pasta>` desenha a grade por cima de cada slide (`malha.jpg`).

## 3 · Tipos e tamanhos (motor/revista.css, tokens `--t-*`)

| Papel | Tamanho / entrelinha | Observação |
|---|---|---|
| Título (miolo) e número da lista | 120 / 108 | grotesca 900 (Neue Haas); destaque em serifada itálica a 1,14× só para igualar a altura de x |
| Título da capa sem palavra gigante | 156 / 144 | com palavra gigante, a capa usa o título do sistema e a gigante domina |
| Apoio | 40 / 54 | até 594 px de largura (4 colunas), 2–3 linhas, `text-wrap: balance` |
| Moldura e "Arrasta" | 24 mono, caixa alta | fixa em todo slide |
| Galeria (serifada) | 132/126 · capa 168/162 | o look sobe o sistema inteiro, nunca um slide só |

- Palavra de 1 ou 2 letras ("o", "a", "é", "de", "no") nunca fica sozinha no fim da linha: o motor cola na seguinte.
- A caixa do texto vai do topo da maiúscula à linha de base (`text-box: trim-both cap alphabetic`): pendurar e sentar na grade é exato.

## 4 · Onde o texto mora (campo `bloco`)

`"bloco": "<colunas> <zona>"` · colunas `1-4`, `4-6`, `1-6`… · zona `topo` (pendura em L1) · `L2`…`L6` (pendura nessa linha) · `base` (senta em 1242) · `B1`…`B5` (senta no fim da linha N).
Também: `bloco_apoio` (apoio em outro lugar da grade), `bloco_extra` (lista/comentário), `glinha` (linha onde pendura a palavra gigante). Os campos antigos (`pos`, `apoio_pos`, `extra_pos`, `largura`) ainda funcionam, convertidos para a grade.

| Esquema | Bloco | Pessoa | Quando |
|---|---|---|---|
| **A** (padrão do miolo) | `1-4 topo` | metade de baixo / direita, olhando para o texto | a cena deixa o topo livre |
| **B** | `4-6 topo` (2º eixo) | lado esquerdo | a pessoa está à esquerda na cena |
| **C** | `1-6 topo` | embaixo, no centro | título longo, cena com a pessoa embaixo |
| **D** | `1-4 base` | em cima / à direita | capa, fecho, ou 1 vez no miolo quando o topo está ocupado (anzol, vara) |
| **T** (página só de texto, 09/12) | `1-6 topo`, o mesmo título em L1 | nenhuma: a metade de baixo recebe a jogada tipográfica (monumento, aspas, sumário, repetição) | página do misto ou do só texto (`linha-editorial.md`) |

Ritmo (Samara: zonas alternadas; medido: 2–3 slides seguidos com o mesmo esquema): A, A, B, A, C… Nunca um esquema novo por slide.

## 5 · A pessoa na grade

- **Foto de fundo sangra e nunca encolhe** (Augusto, 08/12: "a foto pode ocupar uma parte maior da tela").
  - Fora do papel da galeria (cinema, noturno, studio-machine, estudio-cor), a foto cobre a tela inteira.
    - **Laterais e base sangram sempre:** escala ≥ 1, |x| ≤ 50·(escala − 1) % e y ≥ 0.
    - **Em cima, o fundo liso da cena pode continuar:** y > 1350·(escala − 1). O motor estende o próprio fundo com `fundo_ext` ligado, que é o padrão, e a emenda some (testado em 08/12).
    - Por isso, cabeça alta na cena não é problema: desça a pessoa. O Flow e o Gemini fazem a pessoa grande quando pedido, mas ignoram a altura pedida em % e põem a cabeça a 27–38% do topo.
    - A banca técnica dá erro para foto encolhida, borda lateral ou base à mostra, ou topo pintado com cor chapada (`fundo_ext: false`).
    - **O adereço tem de ficar alto, perto do rosto** (cartão, dados, recibo segurado no peito). Adereço na mesa, no colo ou na base da cena sai da tela quando a pessoa desce, como a roleta e o megafone. Peça "held up beside his face / at chest height".
  - A pessoa é grande: a cabeça (do cabelo ao queixo) tem ~22–27% da altura do slide e os ombros vão de borda a borda.
  - O espaço do texto vem do vazio da própria cena, nunca de encolher a foto. Se a cabeça bate no texto, amplie e desça (escala > 1, y > 0).
  - `python3 motor/sangra.py <pasta>` acha o menor zoom que resolve, depois da banca, porque lê as caixas do texto do banca.json.
    - `"estende": 400` no slide deixa a pessoa descer além do zoom, com o fundo continuando por cima. Use-o na cena 2K com a pessoa já grande.
    - `"manter": <linha da cena>` mantém o adereço de baixo na tela.
    - `"dedo": [x, y]` é a ponta do dedo na cena, para o CTA. Meça-a olhando a mão ampliada, porque o contorno não mostra o dedo na frente do tronco.
    - Com `--grava`, ela escreve no slides.json.
  - Limite de zoom pela nitidez: cena de 1080 px até 1,1×, de 1700 px ~1,3×, de 2K (2271 px) ~1,6×. Por isso não reduza a cena baixada.
  - Se nem assim couber, ou se o adereço sair da tela, gere a cena de novo já enquadrada (receita no fim desta seção).
  - Por que mudou: a receita antiga pedia cabeça com 17% da altura e 45% vazio em cima. A pessoa nascia pequena, o texto desce até ~50%, e a skill encolhia a foto para 60–85% da tela. Ele reprovou.
- **Plano médio** em todo o miolo: rosto (caixa do Vision) de ~220–300 px de altura (mediana do carrossel ± 25%), olhos numa faixa de ~1,5 linha da grade.
- A pessoa sangra pela borda de baixo (pés ou corte do tronco fora do quadro), nunca flutua.
- `plano: "aberto"` só no slide em que a distância é a ideia (no máximo 1 ou 2 por carrossel).
- Plano aberto não é pessoa minúscula: mesmo longe, ela ocupa pelo menos 1/3 da altura e os pés pousam na linha de base (1242). Pessoa solta no meio do slide é vazio morto (banca G1: V3 s7).
- O objeto que É a piada (a revista, o pôster, a polaroide) precisa ler no celular: no mínimo 1/4 da largura do slide; se a cena o deixou pequeno, cresça a pessoa ou a marca d'água (`marca_tam`), nunca deixe o leitor adivinhar.
- Cabeça nunca encosta em texto: no mínimo 1 unidade (54 px) entre o cabelo e a última linha do bloco. Mire em 64: no limite exato, o olho lê "encostado" (a banca visual apontou 48–53 px como apertado em 08/12), e o `sangra.py` já mira em 64. Ao subir a pessoa, confira a capa (a palavra gigante) e o apoio.
- **Posicione pela medida, não no olho** (carrosséis-modelo, 08/12).
  - Meça o rosto da cena: `swift motor/rosto.swift <cena>`. O resultado vem em px da cena; multiplique por 1080/largura.
  - O motor prende a pessoa embaixo, no centro: X' = 540 + (X − 540)·escala + x·10,8 e Y' = 1350 − (1350 − Y)·escala + y.
  - Escolha onde o rosto deve cair e resolva x e y. Os olhos ficam em ~780–880 px. O cabelo fica ≥ 54 px abaixo da última linha do bloco, contando ~0,3 da altura do rosto acima da caixa do rosto.
  - No CTA, ponha a ponta do dedo a ~30 px da borda esquerda da caixa de comentário, na altura do centro dela.
- **Olhar saindo do quadro:** se a pessoa olha para fora do texto, espelhe a cena e o recorte (`ImageOps.mirror`, arquivo `-esp`) e troque o lado do bloco. Só vale se a cena não tem texto nem logo. A banca dá 7 para olhar que foge.
- **Cena nova já nasce na grade, grande e baixa.**
  - Antes de pedir a cena, saiba onde o texto daquele slide termina: a última linha do apoio, ou a banca de um rascunho só com texto (`sem_foto: true`).
  - O topo do cabelo vai ~60 px abaixo disso, em % da altura de 1350: miolo com número, título de 2 linhas e apoio de 2 linhas ≈ 53–58%; frase sem número ≈ 41–43%; capa com palavra gigante ≈ 50%.
  - Bloco **COMPOSITION** do prompt (inglês): "Close medium shot, much closer than a usual portrait: his head (chin to top of hair) is about 25% of the frame height and his shoulders span almost the full width of the frame, cut at the chest by the bottom edge. Everything above the top of his hair is EMPTY plain backdrop reserved for typography. His face is centered at <X>% from the left edge. The TOP OF HIS HAIR sits at <Y>% of the frame height. <adereço> fully visible."
  - O que o gerador respeita: pessoa grande, fundo liso no topo e adereço alto. A altura em % ele costuma ignorar: a cabeça veio a 27–38% nas 9 cenas de 08/12. Não tente de novo por causa disso: desça a pessoa no layout (`estende`), e o fundo continua por cima.
  - Adereço na altura do peito ou ao lado do rosto, nunca no colo, na mesa ou na base: ao descer a pessoa ele sai da tela.
  - No CTA: "his index FINGERTIP is at ~50% from the left edge and ~88% from the top; the lower right quarter is empty" (o selo fica ali).
  - Baixe em 2K e **não reduza**: a sobra de resolução é o que deixa ampliar depois.
  - A receita antiga ("head about 17% of the frame height, top 45% empty") está proibida.

## 6 · Proibido

- Texto centralizado, alinhado à direita ou justificado; bloco fora de linha de coluna.
- Título que muda de tamanho, de eixo ou de altura de um slide para o outro; número da lista que pula de canto.
- Encolher a fonte para caber (corte o texto).
- Mais de 2 eixos; a zona do título mudando mais de uma vez no miolo.
- Pessoa trocando de plano sem que a distância seja a ideia; corte em articulação; rosto sob texto.
- Vazio morto (buraco solto, sem ligação com o bloco); duas dominâncias no mesmo slide.
- Fio, caixa ou enfeite para separar o que o espaço separa.
- CTA em `degraus` (2ª linha recuada uma coluna): cria um 2º eixo e deixa o "o" sobrando no fim da linha. Use `linhas`, todas na mesma coluna (banca dos modelos, 08/12).
- Acento de maiúscula (É, Á) encostando na linha de cima: abra só aquele título com `entrelinha: 122`. Nunca deixe a letra entalhar.
- CTA com a palavra-chave só dentro do selo de comentário: ela vai escrita no apoio, em negrito na cor do destaque.
- Foto de fundo encolhida (`escala` < 1) ou deslocada a ponto de mostrar a borda, com faixa pintada ou fundo estendido em volta; pessoa pequena no meio do vazio (Augusto, 08/12). No papel da galeria, o recorte pode ter qualquer escala, porque lá não há foto de fundo.
- Margem menor que a da grade (só a palavra gigante, o monumento, as aspas, a foto e a marca d'água sangram).
- Página só de texto sem jogada tipográfica (texto solto em fundo liso) ou com duas jogadas; 3 ou mais páginas seguidas num carrossel misto (`linha-editorial.md`).

## 7 · Como conferir (antes de mostrar)

1. `super.py desenhar <pasta>`: o motor recusa texto que não cabe no tamanho da grade.
2. `super.py malha <pasta>` → `malha.jpg`: olhe se os blocos começam nas colunas, se os títulos penduram na mesma linha e se o vazio tem direção.
3. `banca.py <pasta>`: além do contraste e do resto, confere a grade em cada slide (coluna, linha de pendurar/sentar, alinhamento, margem) e o **sistema** (eixos, zona, altura e tamanho do título, lugar do número, plano da pessoa e linha dos olhos pelo Vision do Mac).
4. Banca visual (`banca-visual.md`), critério 7 "Sistema e grade".
