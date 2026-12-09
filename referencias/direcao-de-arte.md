# Direção de arte: uma cena por slide (07/12/2026)

Por que existe: a 1ª versão (foto qualquer + texto em cima) foi reprovada: "sem graça, sem criatividade, sem usar o máximo da fonte, de diagramação, de conceitos de design, de criação de uma foto top para o fundo".

## Regra
Cada slide = 1 ideia = 1 METÁFORA VISUAL com a pessoa dentro. Exemplos que funcionaram (carrossel "5 sinais de criativo amador"):

| Ideia | Cena |
|---|---|
| capa "cara de amador" | ele cético, celular na mão iluminando o rosto; topo vazio |
| fonte demais | leque de cartas, cada uma com uma letra de fonte diferente; cartas voando |
| nada respira | espremido dentro de uma caixa de acrílico pequena, mãos no vidro |
| foto de banco | segurando com nojo um pôster de aperto de mão corporativo |
| cor sem critério | braços cruzados, olhos fechados, explosão de pó colorido em volta |
| sem gancho | anzol dourado gigante no ombro |
| virada / CTA | fotos boas do Drive (vista de cima; banquinho no estúdio branco) |

## Receita do prompt (Gemini, inglês)
1ª: `Create an image (vertical 4:5, 1080x1350). Use the man in these 3 photos as the exact same person: same face, round glasses, mustache, hair, black turtleneck. Editorial magazine cover photo, art directed. <CENA>. Strong purple rim light from behind (#9D6BFF) and a thin warm golden accent light (#E8B84A) on one side. Subtle haze, film grain, shallow depth of field, 85mm lens. Leave the <ONDE> clean dark background (space for big typography). No text, no logos, no watermark.`
Seguintes: `Same man, same look, same lighting style and palette, new image vertical 4:5. Concept: <NOME>. <CENA>. Keep the <ONDE> mostly empty dark background. No readable words, no logos, no watermark.`
- Peça o vazio do lado onde o texto vai entrar e a pessoa **grande e baixa**. Use o bloco COMPOSITION de `diagramacao.md` §5: cabeça com ~25% da altura, topo do cabelo logo abaixo de onde o texto daquele slide termina, ombros de borda a borda.
- Se a cena vier com a cabeça alta, nunca encolha a foto. Isso está proibido desde 08/12, porque deixa a pessoa pequena e pinta uma faixa em volta. Amplie e desça (`motor/sangra.py`), ou gere de novo.

## Gemini pelo Chrome (detalhes que travam)
- Upload: antes de clicar em "+ › Enviar arquivos", rode na página:
  `const o=HTMLInputElement.prototype.click;HTMLInputElement.prototype.click=function(){if(this.type==='file'){this.id='pega-arquivo';this.style.display='none';if(!this.isConnected)document.body.appendChild(this);return;}return o.call(this);}`
  depois `find "file input"` e `file_upload` no último input (até 10 MB por chamada).
- Baixar: passe o mouse na imagem e clique no ícone de download (canto superior direito): "Fazendo o download no tamanho original" → `~/Downloads/Gemini_Generated_Image_*.jpeg` (1844×2304). O `fetch` do blob da prévia falha; o canvas da prévia dá só 1080×1350.
- A página só carrega a imagem quando rola até ela: role para o fim antes de procurar.

## Tipografia do K14 (o que fez a diferença)
- Palavra-chave gigante em Instrument Serif itálico, enchendo 1000 px de largura, ATRÁS da pessoa (recorte na frente): a cabeça pode morder só o pé da palavra.
- Título em Bricolage Grotesque 800 condensada (wdth 75) maiúscula + palavra de destaque em serifada itálica na cor de destaque (contraste de família, não só de peso).
- Número fantasma em contorno dourado de 560–820 px atrás da pessoa.
- Cabeçalho de revista em JetBrains Mono (@ · seção · 01/07) com fio fino; rodapé "Arrasta ⟶".
- Apoio em Figtree 35 px com fio em cima; negrito branco só na frase que importa.

## 2ª rodada (07/12): refino + diagramação que varia
Ele aprovou o salto, mas pediu: menos elementos e linhas, apoio menor, diagramação que não seja sempre esquerda/direita. Resultado: motor `motor/revista.js` (K15 noturno · K16 galeria · K17 estudio-cor) e regras na seção 5c da SKILL.md (crivo do `design-machine` do cofre).

### Receita estudio-cor (Gemini, funcionou de primeira em 7 de 8)
1ª: `New series, new style. Create an image, vertical 4:5. Use the same man from the reference photos earlier in this chat: exact same face, round glasses, mustache, hair, black turtleneck. Editorial fashion photo shot in a studio on a seamless deep violet paper backdrop (#3B2470), hard on-camera flash with a soft crisp shadow on the backdrop, slight film grain, 50mm lens, high-end magazine campaign. Concept: "<ideia>". He is <ONDE ELE FICA: small in the BOTTOM RIGHT corner / on the LEFT third / BOTTOM CENTER…> <ação>. The <ONDE FICA O VAZIO> is EMPTY plain violet backdrop (space for giant typography). No text, no logos, no watermark.`
Seguintes: `Same man, same violet seamless backdrop, same hard flash and style, new image vertical 4:5. Concept: "<ideia>". …`
- O `pos` do slide = o vazio pedido. Cenas da vitrine: capa no canto de baixo/direita; letras de madeira caindo (terço esquerdo); coberto de post-its (base central); pôster de banco (direita); sentado manchado de tinta (base esquerda); anzol dourado vazio (pessoa à direita, vazio embaixo/esquerda); pequeno num círculo de luz (base central, 2/3 vazios); apontando para o botão (base esquerda).
- Recusa: "moldura dourada na frente do rosto com sorriso falso" foi recusada 2× ("I'm having a hard time…"). Trocar a ideia, não insistir.
- O download agora sai em 1080×1350 (pedindo 4:5): já no tamanho do slide.
