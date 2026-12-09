# Nano Banana 3: editar uma parte da cena sem mexer no resto

> 08/12/2026, dia do lançamento. O Augusto pediu para aplicar na skill. Fontes: anúncio do Google Cloud, guia de desenvolvedor, 9to5Google, The Decoder.
> **Regra:** cena com o rosto certo e um detalhe errado → **edita a região**, não gera de novo. Gerar de novo arrisca perder a semelhança. Editar a região preserva o resto.

## O que mudou
- **Editor novo no app do Gemini** (painel lateral ao abrir a imagem gerada):
  - **Selecionar (Select):** acha a parte pelo toque ou pela descrição; você diz só a mudança.
  - **Apagar (Erase):** tira objeto ou mancha.
  - **Restyle:** estilos prontos.
  - **Resize:** 16:9, 4:3, 1:1, 3:4, 9:16. **Não use:** o carrossel é 4:5 e o Resize inventa fundo.
- **Estilo salvo:** um look pode virar estilo personalizado e ser aplicado a outras imagens com @ no pedido. Salve um por série (ex.: `cinema`, `galeria`, `sm`) e chame nas cenas seguintes: a série fica com a mesma luz e a mesma cor.
- **Edição consistente:** refinar a mesma imagem várias vezes muda menos o que não foi pedido.
- **Resolução:** sai em 1K ou 2K e pode ser ampliada até 8K. No app, baixe pelo botão de baixar da própria imagem, sempre o maior tamanho que ele oferecer. A prévia da página tem só 1080×1350.
- **Flow:** já tem o Nano Banana 3, com ferramentas extras nos planos AI Pro e Ultra.
- **API (`gemini-nano-banana-3`):** é paga e não tem faixa grátis. Só use com o ok do Augusto (é dinheiro).
  - Máscara binária: PNG sem perda, do tamanho exato da cena, branco = editar.
  - Recorte com fundo transparente, camadas e SVG com texto editável.

## Como a skill usa (grátis, pelo app)
1. Ache o defeito na cena, por exemplo:
   - objeto no vazio do texto;
   - fundo manchado;
   - adereço errado;
   - cor do fundo fora da marca;
   - mão estranha.
2. **Caminho A (editor):** abra a imagem → Selecionar → clique ou descreva a parte → escreva SÓ a mudança. Exemplos:
   - "plain charcoal-brown backdrop, nothing else";
   - "remove the object";
   - "make the card matte black".
3. **Caminho B (conversa):** use quando o editor não pegar a parte certa ou não estiver disponível.
   - Rode `python3 motor/super.py marcar <cena> <caixa> [<caixa>…]`.
   - A caixa é x,y,w,h em px ou %, ou um atalho: `topo` = 0,0,100%,45% · `base` · `esquerda` · `direita`.
   - Sai `<cena>-marcada.jpg` com a caixa vermelha. Envie essa imagem na mesma conversa com: "Edit only inside the red box: <mudança>. Keep everything outside the box pixel-identical, keep the face exactly the same. Remove the red box. Vertical 4:5, no text."
4. **Caminho C (máscara):** o mesmo comando gera `<cena>-mascara.png`, a máscara binária do tamanho exato da cena.
   - O rosto sai preto, protegido, salvo `--com-rosto`.
   - Serve para o Flow, para o editor quando ele aceitar máscara e para a API (só com ok).
5. Baixe, confira o tamanho (`sips -g pixelWidth -g pixelHeight`) e rode `super.py recortar` de novo, porque o recorte é da cena nova.

## No Flow (testado em 08/12 nos carrosséis-modelo, 0 crédito)
- **Configurar uma vez:** engrenagem do chat › "Padrões de imagem" › 4:5. O Flow tem 4:5; o Gemini não tem.
- **Lote:** peça 6 a 7 cenas SEPARADAS numa mensagem, com o Personagem "Augusto Fonte" selecionado.
  - Pedido de várias imagens sai em 2K, cerca de 1817×2271.
  - Pedido de uma imagem só sai em 1K, 895×1119. Para uma cena sozinha, baixe pelo ícone da página da imagem › 2K "Aprimorada".
  - O 4K pede upgrade: não use.
- **Edição por região:** abra a imagem › botão "Editar" › varinha "Selecionar" na barra da esquerda › clique no objeto (o Flow recorta sozinho) › escreva em "Descreva as mudanças para: <objeto>" › "Implementar 1 mudança".
  - Leva cerca de 30 s e sai uma imagem nova em 2K, com rosto, pose e fundo idênticos.
  - Caso real: as telas dos notebooks da série Studio Machine saíram cinza e viraram limão #D4FF3A, com o rosto igual. Antes e depois em `testes/cliente-augusto/modelos/nb3-antes-depois.jpg` (SSD).
  - A seleção pega só o objeto. A luz que respinga no rosto vem do texto do pedido e fica fraca. Se a luz precisa ser forte, peça na geração.
- **Baixar:** o botão do item baixa direto, e o arquivo sai com o nome do conteúdo (ex.: `Man_pressing_glass_ceiling_….jpg`).

## Usos que valem
- **Limpar o vazio do esquema:** o topo (esquema A/C) ou a metade livre precisam ser fundo liso para o título. Use `marcar <cena> topo` e peça "plain backdrop".
- **Trocar o adereço da metáfora** sem refazer a pose.
- **Acertar a cor da marca no fundo ou no rim light.** Diga o nome da cor e o hex, ex.: "deep violet #1F0C33".
- **Tirar o que vazou:** texto, logo, marca d'água ou dedo a mais.
- **Antes e depois da mesma pessoa:** edite a roupa, a luz ou o fundo com o rosto protegido pela máscara.

## Não fazer
- Não peça para mudar o rosto, a idade ou o corpo da pessoa.
- Não remova a marca SynthID nem as credenciais C2PA. Elas são do Google e não atrapalham o carrossel.
- Não use o Resize para chegar ao 4:5.
