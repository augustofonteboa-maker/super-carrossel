// super-carrossel · look K11 tarja-pop · código original
// Foto ou cor chapada; cada linha do título vira uma tarja (faixa de fundo), condensada e em caixa alta.
// Fundo do miolo gira entre as cores da marca: escuro → destaque → papel.
Carrossel.registra("tarja-pop", {
  desenha(s, a) {
    const X = (window.SC && SC.X) || {};
    const ciclo = ["escuro", "cor", "claro"];
    const fundoNome = X.fundo || (s.foto ? "foto" : ciclo[(a.n - 1) % 3]);
    const tema = fundoNome === "foto" ? "escuro" : fundoNome;
    let fundo = `<div class="k11-chapa k11-${tema}"></div>`;
    if (s.foto) fundo += a.foto(s.foto, s.foco, "foto-cheia k11-foto") + `<div class="k11-tinta"></div>`;
    const cab = `<div class="k11-cab"><span>${a.esc(s.rotulo || (X.etiquetas && X.etiquetas[0]) || a.C.perfil.nome)}</span><span>${a.arroba()}</span></div>`;
    const rod = `<div class="k11-rod"><span>${a.ultimo ? "salva esse post" : "arrasta pro lado"}</span><span>${String(a.n).padStart(2, "0")}</span></div>`;
    const tarjas = (txt, dq, cls, min) => `<h1 class="k11-titulo ${cls || ""}" ${a.fit("titulo", min)}><span class="k11-linha">${a.titulo(txt, dq)}</span></h1>`;
    const apoio = s.apoio ? `<p class="k11-apoio" ${a.fit("apoio", 28)}><span>${a.rico(s.apoio)}</span></p>` : "";
    let corpo = "";
    switch (s.tipo) {
      case "lista":
        corpo = `<div class="k11-z-alto" data-zona="titulo">${tarjas(s.titulo, s.destaque, "k11-t-lista", 52)}</div>
          <div class="k11-z-itens" data-zona="itens">${s.itens.map((t, i) =>
            `<div class="k11-item" style="transform:rotate(${i % 2 ? 1.6 : -1.8}deg);align-self:${i % 2 ? "flex-end" : "flex-start"}"><span class="item-txt" ${a.fit("itens", 30)}>${a.rico(t)}</span></div>`).join("")}</div>`;
        break;
      case "numero":
        corpo = `<div class="k11-z-meio" data-zona="titulo"><div class="k11-numero" ${a.fit("numero", 120)}>${a.esc(s.numero)}</div>${tarjas(s.titulo, s.destaque, "k11-t-num", 46)}${apoio}</div>`;
        break;
      case "cta":
        corpo = `<div class="k11-z-meio" data-zona="titulo">${tarjas(s.titulo, s.destaque, "", 56)}
          ${s.chamada ? `<div class="k11-chamada" ${a.fit("chamada", 36)}>${a.esc(s.chamada)}</div>` : ""}${apoio}</div>
          ${a.fig("selo-salva", { x: 800, y: 1010, w: 180, rot: -12, cor: "destaque", tinta: "bg" })}`;
        break;
      default: {
        const capa = s.tipo === "capa";
        const pos = s.foto ? "k11-z-baixo" : "k11-z-meio";
        const caixa = s.caixa ? `<div class="k11-nota" ${a.fit("caixa", 28)}>${a.fig("fita", { x: 40, y: -26, w: 150, rot: -6 })}${a.rico(s.caixa)}</div>` : "";
        corpo = `<div class="${pos}" data-zona="titulo">${tarjas(s.titulo, s.destaque, capa ? "k11-t-capa" : "", capa ? 64 : 54)}${apoio}${caixa}</div>`;
      }
    }
    return `<div class="k11-tema-${tema}" style="position:absolute;inset:0">${fundo}${cab}${corpo}${rod}${a.figsDoSlide()}<div class="camada grao" style="--grao:.12"></div></div>`;
  },
  depoisDasFontes(alvo) {
    // texto escuro ou claro em cima da cor de destaque
    alvo.closest("body").classList.add(SC.claro("destaque") ? "k11-dq-claro" : "k11-dq-escuro");
  },
});
