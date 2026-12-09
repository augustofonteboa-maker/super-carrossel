# K10 · `palavra-gigante`

> palavra serifada gigante atrás da pessoa na capa; miolo alternando papel cinza e preto com a palavra-chave condensada enorme

super-carrossel · esqueleto nosso, roda no motor do carrossel-machine. A cor vem sempre do `marca.json` do cliente: o look só decide **onde** vai cada cor.

## Como é
Capa: foto cheia, uma palavra em Playfair Display que ocupa a largura toda (`rotulo`, ou o `destaque`), e, com `recorte`, a pessoa passa NA FRENTE da palavra. Frase pequena embaixo com a parte forte em negrito itálico, botão de liga-desliga e linha de direitos. Cabeçalho com as 3 `etiquetas` do post. Miolo alterna papel claro texturizado e preto: a frase vem pequena e o `destaque` vira um bloco condensado e fino (Bricolage 75) gigante, seguido de "arraste ⟶". Foto no miolo entra em preto e branco à direita. `frase` vira um post de rede (avatar, @, texto e ícones genéricos).

## Para quem
Designer, estrategista, agência, marca pessoal com tom de manifesto e provocação.

## Jeito do texto
- A palavra da capa é UMA palavra curta (VOCÊ, CANSANDO, DETALHE).
- Gere o `recorte` da foto da capa (`super.py recortar`): é o que dá o efeito.
- No miolo, o `destaque` precisa ser a palavra que fecha a frase ("...copia também a **irrelevância**").
- Texto curto: a força está no contraste de tamanho.
- Ponha 3 `etiquetas` no alto do slides.json ("Estratégia", "Autoridade", "Criatividade").
- Regras de todos os looks: um slide, uma ideia; o primeiro promete; o último pede uma ação; nada de número, print ou depoimento inventado.

## Onde vai cada cor da marca
palavra gigante = `paper`; fundo escuro = `bg`/`panel`; papel = `paper` + `paper_ink`; marcadores das etiquetas e fio da lista = `destaque`.

## De onde veio
Família Alien Designs do Pinterest (P04, P06 e seus 6 slides, R03-031, R04-045, R06-052). Pasta com as imagens: `referencias/biblioteca-pinterest.md`. Só o JEITO foi estudado; nenhum texto, foto ou marca das referências entra no look.

## Fontes (OFL, de `estudio-video/fontes/` do cofre)
Ver `look.css`.

## 3 slides de amostra
`amostra.json` (usado pelo `super.py amostras <pasta-do-cliente> --looks K10`).
