# K13 · `manchete-bloco`

> cabeçalho com 3 palavras, manchete pesada em caixa alta centralizada, fundo alternando e cartão branco de ficha

super-carrossel · esqueleto nosso, roda no motor do carrossel-machine. A cor vem sempre do `marca.json` do cliente: o look só decide **onde** vai cada cor.

## Como é
Cabeçalho com as 3 `etiquetas` espalhadas (esquerda, centro, direita) e rodapé com @ e nome. Manchete em Montserrat 900, caixa alta, centralizada, com o `destaque` na cor da marca. Capa com foto escurecida embaixo; miolo alterna escuro → papel → cor. Quadradinhos soltos na margem. `rotulo` vira a linha de cima ("Se eu fosse você,"). `caixa` vira ficha branca de texto justificado (com `caixa_rotulo` em negrito: "NÃO É PARA VOCÊ..."). CTA com caixa branca de botão.

## Para quem
Assessoria, agência, tráfego, high ticket, B2B: alerta, erro, "não é para você", lista de proibições.

## Jeito do texto
- Manchete de alerta: "ANÚNCIO QUE SÓ COPIA O CONCORRENTE."
- `rotulo` como pré-título falado ("Se eu fosse você,").
- Ficha para o texto que filtra o público ("Não é para você que...").
- CTA direto: "clique no link da bio e fale conosco" ou palavra-chave.
- Regras de todos os looks: um slide, uma ideia; o primeiro promete; o último pede uma ação; nada de número, print ou depoimento inventado.

## Onde vai cada cor da marca
fundo = `bg`/`panel`, `paper` ou `destaque` (gira); destaque e quadradinhos = `destaque` (no papel, `destaque_no_claro`); ficha = branco; botão = `ink` sobre `bg`.

## De onde veio
Família G01 Assessoria / Rodrigo Mello / Nath Barbosa / Práticas Banidas (R07-053, R16-091, R18-097, R18-099). Pasta com as imagens: `referencias/biblioteca-pinterest.md`. Só o JEITO foi estudado; nenhum texto, foto ou marca das referências entra no look.

## Fontes (OFL, de `estudio-video/fontes/` do cofre)
Ver `look.css`.

## 3 slides de amostra
`amostra.json` (usado pelo `super.py amostras <pasta-do-cliente> --looks K13`).
