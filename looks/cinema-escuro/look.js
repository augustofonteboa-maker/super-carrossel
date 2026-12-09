// super-carrossel · look K9 cinema-escuro · código original
// Foto escura de cinema, título fino com a palavra-chave em negrito e cor, pílula "arraste pro lado".
Carrossel.registra("cinema-escuro", {
  desenha(s, a) {
    const X = (window.SC && SC.X) || {};
    const claro = X.fundo === "claro";
    const nome = a.esc((a.C.perfil.nome || a.C.perfil.arroba || "").toUpperCase());
    const temFoto = !!s.foto && !claro;
    const lado = temFoto && s.tipo !== "capa" && s.tipo !== "cta";
    let fundo = claro ? `<div class="k9-papel"></div>` : `<div class="k9-sala"></div>`;
    if (temFoto) fundo += a.foto(s.foto, s.foco, "foto-cheia k9-foto" + (lado ? " k9-foto-dir" : "")) + `<div class="k9-vinheta ${lado ? "k9-v-lado" : ""}"></div>`;
    const fantasma = s.rotulo && s.tipo !== "lista" ? `<div class="k9-fantasma ${s.tipo === "capa" ? "k9-f-alto" : ""}">${a.esc(s.rotulo)}</div>` : "";
    const recorte = X.recorte ? `<img class="k9-recorte" src="${X.recorte}" style="object-position:${s.foco || "50% 30%"}" alt="">` : "";
    const topo = `<div class="k9-nome">${nome}</div>`;
    const pilula = (txt) => `<span class="k9-pilula">${a.esc(txt || "Arraste pro lado")}<i>›</i></span>`;
    const tit = (min) => `<h1 class="k9-titulo" ${a.fit("titulo", min)}>${a.titulo(s.titulo, s.destaque)}</h1>`;
    const apoio = s.apoio ? `<p class="k9-apoio" ${a.fit("apoio", 30)}>${a.rico(s.apoio)}</p>` : "";
    const al = lado ? "k9-esq" : "k9-centro";
    let corpo = "";
    switch (s.tipo) {
      case "capa":
        corpo = `<div class="k9-z-capa ${al}" data-zona="titulo">${tit(58)}${apoio}<div>${pilula(s.chamada)}</div></div>`;
        break;
      case "lista":
        corpo = `<div class="k9-z-lista-t ${al}" data-zona="titulo">${tit(50)}</div>
          <div class="k9-z-itens" data-zona="itens">${s.itens.map((t) =>
            `<div class="k9-item"><i></i><span class="item-txt" ${a.fit("itens", 30)}>${a.rico(t)}</span></div>`).join("")}</div>`;
        break;
      case "numero":
        corpo = `<div class="k9-z-meio ${al}" data-zona="titulo"><div class="k9-numero" ${a.fit("numero", 110)}>${a.esc(s.numero)}</div>${tit(48)}${apoio}</div>`;
        break;
      case "frase":
        corpo = `<div class="k9-z-meio ${al}" data-zona="titulo"><h1 class="k9-titulo k9-frase" ${a.fit("titulo", 56)}>${a.titulo(s.titulo, s.destaque)}</h1>${apoio}</div>`;
        break;
      case "cta":
        corpo = `<div class="k9-z-capa k9-centro ${temFoto ? "" : "k9-sem-foto"}" data-zona="titulo">${tit(54)}${apoio}
          ${s.chamada ? `<div><span class="k9-etiqueta" ${a.fit("chamada", 30)}>${a.titulo(s.chamada, s.chamada.split(" ").slice(-2).join(" "))}</span></div>` : ""}</div>`;
        break;
      default:
        corpo = s.caixa
          ? `<div class="k9-z-meio k9-centro" data-zona="caixa"><div class="k9-cartao">
              <h1 class="k9-titulo" ${a.fit("titulo", 46)}>${a.titulo(s.titulo, s.destaque)}</h1>
              <p class="k9-apoio" ${a.fit("caixa", 28)}>${a.rico(s.caixa)}</p>${a.primeiro ? "" : pilula()}</div></div>`
          : `<div class="k9-z-meio ${al}" data-zona="titulo">${tit(50)}${apoio}<div>${pilula()}</div></div>`;
    }
    const cont = a.primeiro ? "" : `<div class="k9-cont">${a.contador()}</div>`;
    return `<div class="${claro ? "k9-claro" : ""}" style="position:absolute;inset:0">` + fundo + fantasma + recorte + topo + corpo + cont + a.figsDoSlide() +
      `<div class="camada grao" style="--grao:${claro ? 0.14 : 0.09}"></div></div>`;
  },
});
