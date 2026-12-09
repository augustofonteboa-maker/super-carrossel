# Inteligência de design · o que põe um carrossel acima da média (07/12/2026)

Compilado de 3 fontes. Este arquivo é a regra; as fontes ficam onde estão (ponteiros):
- Pesquisa web (cerca de 45 páginas: Adobe, Canva, Pinterest Predicts, Vistaprint, It's Nice That, Kittl, Creative Bloq, Fonts In Use/Muz.li, Stills, Socialinsider, Hootsuite, Buffer, D&AD, Cannes 2026, guias PT-BR): `SSD/_CLAUDE - ARQUIVOS DE TRABALHO/super-carrossel/pesquisa-design/01-pesquisa-web.md`
- Análise das 291 referências da pasta Pinterest [CARROSSEL IDEIAS] do Augusto (36 técnicas de tipografia, 24 de composição, 18 de imagem, os 12 melhores): `.../pesquisa-design/02-analise-pinterest.md`
- Crivo `design-machine` do cofre Agency Machine (`reference/` layout, typeset, quieter, distill, bolder, polish, critique, craft-floor, mode-persuade)
Estatística de blog sem método (ex.: "7–10 slides", "+114%") não entra como regra.

---

## 1. As 12 leis (valem para todo slide)

1. **Uma ideia, um ponto focal, lido em 1 segundo.** Se o slide precisa de 2 leituras para entender, corta.
2. **Uma jogada ousada por slide; o resto quieto.** Escala extrema, corte pela borda, texto atrás da pessoa, letra que conta a ideia: escolha UMA. Cinco efeitos viram ruído (Swiss, Kittl, `quieter`).
3. **Conceito antes de estilo.** Cada slide tem uma metáfora ou tensão visual (cena + letra dizem a mesma coisa). Teste do esqueleto (`bolder`): tira as palavras; a estrutura ainda diz o que é?
4. **Escala que manda.** Palavra dominante ≥ 4× o apoio (bons chegam a 6:2:1). Capa: título 120–220 px e 25–45% da área. Três tamanhos de letra, não cinco parecidos.
5. **Duas famílias (três no máximo) com papéis fixos.** Grotesca forte (Neue Haas) + serifa display em itálico só na palavra de destaque (Instrument Serif); mono pequena só para navegação. Exceção: quando a mistura de fontes É a ideia ("fonte demais").
6. **Sistema fixo, variação dentro da grade (revisto em 08/12).** Margens, moldura, eixo do texto, linha do título, tamanhos e lugar do número nunca mudam: o manual é `diagramacao.md`. A regra antiga "o bloco muda de canto a cada slide" foi reprovada pelo Augusto ("muito mal diagramado"). O que varia é a foto, o fundo, a palavra em cor e o esquema (A/B/C/D) escolhido pela cena.
7. **Texto conversa com a foto.** Atrás da cabeça, cortado por objeto, no vazio que a cena deixou, apontado pelo gesto/olhar. Texto jogado em cima da foto sem relação é o sinal nº 1 do mediano.
8. **Respiro de 35–50%.** Espaço vazio é ativo (cria tensão), não sobra. Mas vazio tem de ter direção: equilibra o peso da pessoa ou do título na diagonal.
9. **Leitura no celular manda.** O slide aparece com 390 px de largura: apoio ≥ 30 px (≈ 11 pt), navegação ≥ 21 px, contraste ≥ 4,5:1 no texto pequeno (pior 10% dos pixels atrás dele) e ≥ 3:1 no grande. Nada de texto pequeno sobre rosto, mão, objeto ou fundo agitado; se precisar, tarja por linha.
10. **Textura humana.** Grão de filme leve sempre; fotografia dirigida (luz nomeada, flash direto, sombra dura, pele com poro), nunca cara de banco ou de IA lisa.
11. **Sequência com ritmo.** Capa provoca → miolo entrega um item por slide → virada (fundo muda: escuro→claro) → CTA com UMA ação. Contador e "Arrasta" puxam o swipe; continuidade (elemento que cruza a borda) é o nível acima.
12. **Acabamento sem falha.** Recorte sempre limpo (sem halo da cor do fundo antigo, sem orelha serrilhada: `limpa_recorte.py`). Zero colisão de texto com texto, rosto, mão ou objeto; zero franja de recorte; título com linhas equilibradas (1ª linha nunca muito maior que a 2ª); alinhamento ótico; nada encostado na borda (48 px).

---

## 2. Capa
- Promessa específica em **5 a 9 palavras** (o título). Sem apoio na capa quando o título já carrega a tensão; no máximo 1 linha.
- 3 a 5 elementos: título · palavra-monumento (ou objeto-metáfora) · pessoa · sinal de swipe · moldura.
- Padrões fortes (do Pinterest dele): pessoa + palavra-monumento atrás da cabeça; frase em 3 níveis; cena conceitual + título de 2 famílias; objeto-metáfora grande.
- Grade do perfil: o 4:5 aparece cortado em 3:4 (≈ 34 px de cada **lateral**; topo e base ficam). Rosto e título longe das laterais. (A pesquisa web disse "topo e base": está errado, 1080×1350 → 3:4 corta os lados.) Conferir com `super.py grade`.

## 3. Miolo
- Um item por slide, número da lista visível, sempre logo acima do título e no mesmo eixo (nunca num canto próprio).
- Título ≤ 4 palavras; apoio ≤ 14 palavras, 2 linhas, com a frase que importa em negrito branco e o resto em tom mais baixo (hierarquia por tom, sem trocar fonte).
- ≤ 32 palavras no slide (ideal < 20).

## 4. Tipografia (o que tem no motor)
| Situação | Técnica | Campo |
|---|---|---|
| título de cartaz | pilha: cada linha enche a largura | `linhas` |
| palavra-chave enorme | palavra-monumento atrás da pessoa (recorte na frente), opcional desfoque de profundidade | `gigante`, `gy`, `galign`, `gblur` |
| ideia "excesso de fontes" | cada letra numa fonte | `arte:"fontes"` |
| ideia "cor sem critério" | cada letra de uma cor (paleta com contraste do fundo!) | `arte:"cores"`, `cores` |
| ideia "perdeu/caiu" | letras despencando | `arte:"caindo"` |
| ideia "aperto/sem espaço" | esmagado + fino espaçado | `arte:"aperto"` |
| design, crítica | caixa de seleção do Figma | `arte:"selecao"`, `sel_nome` |
| genérico, banco, copiado | marca d'água, de preferência só no objeto | `arte:"marca"`, `marca_area` |
| contraste A × B | lista com uma riscada e uma marcada | `arte:"escolha"`, `opcoes` |
| CTA de palavra-chave | campo de comentário sendo digitado | `arte:"comentario"`, `caixa`, `extra_pos` |
| destaque em linha própria | quebra antes do destaque | `quebra:"destaque"` |
| texto sobre foto agitada | tarja por linha | `apoio_tarja` |
| continuidade | texto que cruza a borda e continua no próximo | `ponte` |
| frase que é movimento (passo a passo, subir) | título em escada descendo até a ação | `degraus`, `degrau` |
Medidas: título 96–150 px (capa até 220), tracking −0.045em na grotesca preta; serifa itálica 1.12–1.25× o tamanho da grotesca; apoio 30 px / 1.34; navegação 21 px mono caixa alta +0.08em.
Banidos: Inter/Poppins/Montserrat por padrão; gradiente em texto; mais de 3 famílias (fora a "fontes"); fontes Trial (sem minúscula/dígito); texto fino pequeno sobre foto.

## 5. Composição
- O bloco mora na grade (`bloco: "1-4 topo"`; apoio e ação em `bloco_apoio`/`bloco_extra`), pelos esquemas de `diagramacao.md`. Diagonal (título em cima à esquerda, pessoa/ação embaixo à direita) continua sendo a composição mais forte para 4:5, feita DENTRO da grade.
- O gesto e o olhar da foto apontam para o texto ou para a ação (no estúdio-cor, o dedo aponta para o comentário).
- Moldura fixa: `@` em cima à esquerda, `01 / 08` em cima à direita, "Arrasta ⟶" só na capa, no canto oposto à pessoa (`arrasta_pos`).
- Margens 90 (laterais) · 180 (topo, moldura dentro) · 108 (base); só a gigante, a foto e a marca d'água sangram.
- Ritmo claro/escuro: dois escuros e um claro (virada); papel off-white quente, nunca branco puro.

## 6. Imagem
- **Nem todo slide tem foto (09/12).** O carrossel é com foto, misto (padrão) ou só texto. No slide sem foto, a letra é a imagem: uma jogada tipográfica na metade de baixo, com o mesmo sistema (`linha-editorial.md`).
- Cena dirigida por slide (Gemini, rosto dele, receita em `direcao-de-arte.md`) com o vazio do texto pedido no prompt.
- Luz nomeada (rim light, flash direto, sombra dura), grão, pele com poro, lente (85 mm / 50 mm); nunca "ultra realistic/perfect skin".
- Recorte: no papel (galeria) vira adesivo com contorno branco (esconde franja); foto inteira que precisa ser vista (explosão de pó) vira cópia impressa colada (`impresso`).
- Grão de filme por cima da foto e por baixo do texto (`grao`, ligado por padrão).

## 7. Sequência e CTA
- Slide 1 provoca, 2 entrega; o contador mostra que tem mais.
- CTA da rodada 4 (resposta à banca R3): título à esquerda em degraus que descem até o campo de comentário; pessoa grande apontando, cabeça no terço de cima; pílula do tamanho do conteúdo, palavra-chave em cor, dedo encostando na borda dela. Reprovado: título centralizado, pergunta com 1ª linha curta solta, faixa vazia no meio, pílula pequena.
- CTA: 1 ação, 2 linhas no máximo, elemento de chegada (campo de comentário, a pessoa apontando), mesma assinatura da capa.
- Legenda do post: curta, 1 ação, hashtags (memória `legendas-curtas-com-acao`).

## 8. Antipadrões (reprovam na hora)
Tudo centralizado e do mesmo tamanho · razão de escala < 2:1 · texto > 40 palavras · apoio < 28 px · contraste < 4,5 no texto pequeno · margem/fonte mudando entre slides · capa vaga sem promessa e sem sinal de swipe · tendência sem ideia (cromo, blackletter, Y2K só por moda) · 3+ texturas ou 4+ elementos de colagem · recorte com franja · foto de banco/IA lisa · decoração competindo com o título · título com 1ª linha muito maior que a 2ª · texto sobre o rosto.

## 9. Como se avaliar (obrigatório antes de entregar)
1. `python3 motor/banca.py <pasta>`: banca técnica (contraste real no pixel, texto sobre a pessoa, margem, colisão, tamanho no feed, linhas, escala, palavras). Meta: 0 erro.
2. Banca visual com a rubrica `referencias/banca-visual.md`, de preferência por um agente separado que não viu o seu raciocínio. Meta: nenhum critério < 8 em slide nenhum, média ≥ 9.
3. Corrigir, redesenhar, repetir. Três rodadas é o padrão; parar antes só com as duas metas batidas.
