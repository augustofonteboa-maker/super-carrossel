# Engenharia reversa de referências (raio-x)

> 08/12/2026. O Augusto pediu: "quando uma pessoa mandar alguns criativos de referência, ou uma pasta no Pinterest, extrair toda a informação e aplicar ao que a pessoa precisa".
> Regra de ouro: **leva a técnica, nunca o conteúdo.** Da referência saem o sistema, a letra, a cor, a luz, os dispositivos e a estrutura da copy. Não saem o texto, o logo, o nome, o rosto, a foto nem o personagem de ninguém.

## Quando usar
A pessoa manda imagens de criativos, uma pasta do computador, um link de pasta, seção ou pin do Pinterest (inclusive `pin.it/…`), ou fala "no estilo desse", "igual a essa referência", "copia a vibe dessa pasta", "faz parecido com esse perfil".

## As 6 camadas que se extraem

| Camada | O que medir (raio_x.py) | O que ler a olho (a ficha) |
|---|---|---|
| **1 · Sistema e grade** | margens, eixo de cada bloco, zona do título, esquema A/B/C/D/T, se o título fica fixo entre slides, moldura (cabeçalho e rodapé) | o que é fixo e o que varia de um slide para o outro; ritmo dos esquemas |
| **2 · Tipografia** | tamanho do título e do apoio, razão entre eles, níveis, peso (tinta), corte (largura por caractere), caixa alta, palavras por slide, área de texto | classe e família provável (tabela abaixo), par de famílias e o papel de cada uma, tracking, entrelinha, destaque (cor, itálico, sublinhado, marca-texto) |
| **3 · Cor** | fundo, tinta, destaque, paleta do conjunto, claro/escuro, foto/chapado/textura | papel de cada cor e a regra do destaque (uma palavra? um objeto? o número?) |
| **4 · Imagem e pessoa** | presença de pessoa, escala do rosto, lado, linha dos olhos, onde o olhar cai | luz (dura/suave, direção, temperatura), lente e plano, fundo (estúdio, ambiente, cor), pose, gesto, direção do olhar, tratamento (grão, P&B, contraste, duotom), objetos de cena |
| **5 · Dispositivos gráficos** | (o raio-x mostra as caixas e a moldura) | quais técnicas do catálogo `pesquisa-design/02-analise-pinterest.md` (T01–T36) aparecem: palavra atrás da cabeça, interface simulada, etiqueta, número gigante, seta, colagem, marca-texto, recorte com borda… |
| **6 · Copy** | slides por carrossel, palavras por slide, gancho e fecho de cada carrossel (lidos na imagem), verbos de CTA, legenda do pin, hashtags | estrutura (lista, história, virada, tutorial, mito × verdade), fórmula do gancho, voz (2ª pessoa? frases curtas? ironia?), onde fica a virada, como o CTA chega |

## Passo a passo

1. **Coletar.**
   - Pinterest (pasta pública, seção, pin ou `pin.it`): `python3 motor/pinterest.py <link> <saida>`. Baixa a imagem original de cada pin, cada slide dos carrosséis e o `indice.json` com título, legenda e cor de cada pin. O `raio_x.py` faz isso sozinho quando recebe o link.
   - Pasta privada: abra no Chrome logado, role até o fim e rode na página `[...new Set([...document.querySelectorAll('img[src*="pinimg.com"]')].map(i => i.src.replace(/\/\d+x\//, '/originals/')))].join('\n')`. Salve as URLs num `.txt` e passe esse `.txt` ao `raio_x.py`.
   - Imagens da pessoa (pasta, arquivos, prints): passe a pasta. Os slides de um mesmo carrossel se agrupam pelo nome (`001`, `001s1`, `001s2`…). Sem esse padrão, cada imagem conta sozinha.
2. **Medir:** `python3 motor/raio_x.py <link|pasta|arquivo.txt> <saida> [--look nome]` (~1 s por imagem). Sai `raio-x.html` (para o humano: o DNA e cada referência anotada), `raio-x.md` (para o Code), `raio-x.json` e `anotadas/`. Com `--look nome`, cria `looks/<nome>/` com a cor, o peso e a escala medidos, já no motor revista e na grade da skill.
3. **Ler a olho:** abra `raio-x.html` e 6 a 10 referências em tamanho cheio (as que mais representam o conjunto e as que a pessoa mais citou). Preencha a **ficha** abaixo em `<saida>/ficha.md`. O número diz quanto; o olho diz o quê.
4. **Aplicar ao que a pessoa precisa:**
   - **Look:** ajuste o `looks/<nome>/look.css` gerado com a família certa (tabela), o tratamento da foto e os dispositivos. Tamanhos e grade continuam os da skill (`diagramacao.md`), salvo pedido.
   - **Cena:** escreva a receita de prompt (seção 5 do SKILL.md) com a luz, o fundo, o plano e o tratamento lidos, e o vazio do texto no lugar do esquema escolhido.
   - **Copy:** monte a estrutura slide a slide com a mesma fórmula de gancho, a mesma densidade (palavras por slide) e o mesmo tipo de CTA, mas com o assunto, a voz e as provas DA PESSOA.
   - **Campos do motor:** `bloco` pelo esquema dominante; `arte`, `gigante`, `degraus`, `marca_area`… pelos dispositivos.
5. **Conferir:** as duas bancas de sempre, mais uma pergunta na visual: "parece da mesma família das referências, sem ser cópia?". Mostre lado a lado (referência × peça) na página de entrega.

## A ficha (`ficha.md`)

```
# Ficha de referência · <nome>
Fonte: <link/pasta> · <n> imagens · pedido da pessoa: <o que ela vai fazer com isso>
## Medido (do raio-x.md, em 6 linhas)
## Sistema: o que é fixo · o que varia · moldura
## Tipografia: classe/família provável → fonte da skill · par e papéis · destaque
## Cor: fundo · tinta · destaque (regra) · apoio
## Foto e direção de arte: luz · lente/plano · fundo · pose/olhar · tratamento · objetos
## Dispositivos (códigos T do catálogo): …
## Copy: estrutura · fórmula do gancho · voz · densidade · virada · CTA · legenda
## Levar × não levar
- Levar: <técnicas>
- Não levar: textos, logos, nomes, rostos, fotos, marcas d'água, personagens e ilustrações autorais de terceiros
## Aplicação: look <nome> · esquemas por slide · receita de cena · receita de copy
```

## De fonte vista para fonte da skill

| Classe vista | Na skill |
|---|---|
| grotesca pesada, neo-grotesca black (Helvetica/Neue Haas Black, Inter Black) | `Haas` 900 (Neue Haas Display do Mac), `Graphik` Super, `Degular` Black |
| grotesca condensada (Anton, Bebas, Druk, Oswald) | `Anton`, `Barlow Condensed` 700–800 |
| geométrica (Futura, Montserrat, Gilroy) | `Sora`, `Montserrat`, `Manrope` |
| humanista / sem serifa de texto | `Figtree`, `Inter` |
| serifa de alto contraste (didone, display) | `Playfair Display`; itálica elegante: `Instrument Serif` |
| display experimental, bold "de cartaz" | `Mosk`, `PolySans` Bulky, `Brick`, `Moonrock`, `Copyduck`, `Chunq`, `Stigma`, `Genesize`, `Bricolage Grotesque` |
| manuscrita / marcador | `Caveat`, `Permanent Marker` |
| mono / técnica | `JetBrains Mono` · pixel: `Silkscreen` |

Fonte paga que não existe aqui: escolha a mais próxima na tabela e diga isso na ficha. Nunca baixe fonte de site de terceiros sem a licença.

## Limites (dizer à pessoa quando valer)
- O raio-x mede o que está na imagem. Texto muito estilizado, em curva ou sobre foto agitada pode sair mal lido no OCR: confira na folha.
- "Peso" e "corte" são aproximações pela tinta e pela largura. A família, só o olho confirma.
- Referência que centraliza tudo: a skill mantém o eixo à esquerda (lei 3 de `diagramacao.md`) e traz a simetria pela foto, salvo pedido explícito da pessoa. Diga isso na ficha.
- Pasta privada do Pinterest e perfis fechados não abrem sem login: use o plano B (Chrome logado).
