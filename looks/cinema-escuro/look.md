# K9 · `cinema-escuro`

> foto escura de cinema, título fino com a palavra-chave em negrito e cor, pílula "arraste pro lado"

super-carrossel · esqueleto nosso, roda no motor do carrossel-machine. A cor vem sempre do `marca.json` do cliente: o look só decide **onde** vai cada cor.

## Como é
Foto escura e cinematográfica de ponta a ponta, vinheta forte embaixo. Título em Figtree fino (300) com a palavra de destaque em negrito na cor da marca. Nome do perfil pequeno e espaçado no alto. Pílula "Arraste pro lado" com brilho. Slides sem foto viram uma sala escura com luz de cima. `rotulo` vira palavra-fantasma: enorme e vazada no rodapé; na capa, acesa no alto e, com `recorte`, ATRÁS da pessoa. `"fundo": "claro"` faz um slide de respiro em papel claro no meio.

## Para quem
Criador que aparece e conta a própria virada: história pessoal, bastidor, resultado, mentoria, infoproduto.

## Jeito do texto
- Capa curta e em primeira pessoa ("Isso foi o que virou a chave pra mim esse ano...").
- Destaque de 1 a 3 palavras: é o que ganha o negrito colorido.
- `caixa` vira um cartão de vidro com a cor da marca: bom para número ou resultado.
- Use 1 slide `"fundo": "claro"` no meio para quebrar o ritmo.
- No CTA, `chamada` vira a etiqueta branca ("Me siga para mais", "Comenta CARROSSEL").
- Regras de todos os looks: um slide, uma ideia; o primeiro promete; o último pede uma ação; nada de número, print ou depoimento inventado.

## Onde vai cada cor da marca
fundo e vinheta = `bg`; sala = `panel2` com um toque de `destaque`; palavra-chave, pílula, número e fantasma = `destaque`; texto = `ink`/`ink2`; slide claro = `paper` + `paper_ink` + `destaque_no_claro`.

## De onde veio
Família João Mendes / Alencar / Mente Criativa do Pinterest (P02, P05, P07, P08). Pasta com as imagens: `referencias/biblioteca-pinterest.md`. Só o JEITO foi estudado; nenhum texto, foto ou marca das referências entra no look.

## Fontes (OFL, de `estudio-video/fontes/` do cofre)
Ver `look.css`.

## 3 slides de amostra
`amostra.json` (usado pelo `super.py amostras <pasta-do-cliente> --looks K9`).
