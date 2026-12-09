# K11 · `tarja-pop`

> cada linha do título vira uma tarja, condensada em caixa alta, sobre foto ou cor chapada que gira

super-carrossel · esqueleto nosso, roda no motor do carrossel-machine. A cor vem sempre do `marca.json` do cliente: o look só decide **onde** vai cada cor.

## Como é
Título em Anton caixa alta; cada linha ganha uma faixa de fundo (tarja), e o `destaque` ganha a tarja na cor da marca. Sem foto, o fundo gira entre escuro → cor de destaque → papel. Cabeçalho e rodapé em mono com fio fino (`rotulo` à esquerda, @ à direita; "arrasta pro lado" e o número). Lista vira etiquetas soltas e giradas; `caixa` vira bilhete de papel com fita; CTA com selo "salva este post".

## Para quem
Conteúdo de opinião, desculpas e objeções, lista de erros, humor, público jovem; posts para comentar e compartilhar.

## Jeito do texto
- Títulos curtos e falados: 3 a 8 palavras.
- Lista: frases entre aspas funcionam muito ("Amanhã eu gravo").
- Use `rotulo` como chapéu do slide ("lamento em dizer", "mito").
- O fundo gira sozinho; force com `fundo` (`escuro`, `cor`, `claro`).
- Regras de todos os looks: um slide, uma ideia; o primeiro promete; o último pede uma ação; nada de número, print ou depoimento inventado.

## Onde vai cada cor da marca
tarja = `paper` + `paper_ink` (no claro, inverte); tarja de destaque e fundo "cor" = `destaque` (o texto em cima escolhe claro ou escuro sozinho pelo contraste); fundo escuro = `bg`.

## De onde veio
Família Laura Gross / Motivos para continuar acreditando / Kaisa TDAH / Dann Okane (R11-068, R14-076, R14-078, R22-105). Pasta com as imagens: `referencias/biblioteca-pinterest.md`. Só o JEITO foi estudado; nenhum texto, foto ou marca das referências entra no look.

## Fontes (OFL, de `estudio-video/fontes/` do cofre)
Ver `look.css`.

## 3 slides de amostra
`amostra.json` (usado pelo `super.py amostras <pasta-do-cliente> --looks K11`).
