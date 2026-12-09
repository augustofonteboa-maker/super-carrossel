// super-carrossel · look K12 colagem-pop · código original
// Papel com textura, serifa condensada itálica, foto em polaroide ou recorte com borda de adesivo,
// tarjas de texto, estrelas, fita e @ repetido no alto e no rodapé. Bom para analogia de cultura pop.
Carrossel.registra("colagem-pop", {
  desenha(s, a) {
    const X = (window.SC && SC.X) || {};
    const r = a.acaso;
    const ciclo = ["fundo", "papel", "cor", "papel"];
    const tema = X.fundo === "claro" ? "papel" : X.fundo === "escuro" ? "fundo" : X.fundo === "cor" ? "cor" : (a.primeiro ? "fundo" : ciclo[(a.n - 1) % 4]);
    const arr = a.esc(a.C.perfil.arroba);
    const faixa = (cls) => `<div class="k12-faixa ${cls}">${Array(4).fill(`<span>${arr}</span>`).join("")}</div>`;
    const estrela = (x, y, w, rot) => a.fig("brilho", { x, y, w, rot, cls: "k12-estrela" });
    const tit = (min, cls) => `<h1 class="k12-titulo ${cls || ""}" ${a.fit("titulo", min)}>${a.titulo(s.titulo, s.destaque)}</h1>`;
    const tarja = s.apoio ? `<div class="k12-tarja" ${a.fit("apoio", 26)}>${a.rico(s.apoio)}</div>` : "";
    const nota = s.rotulo ? `<div class="k12-nota">${a.esc(s.rotulo)}</div>` : "";
    // imagem: recorte com borda de adesivo > polaroide > nada
    let imagem = "";
    if (X.recorte) imagem = `<img class="k12-adesivo" src="${X.recorte}" style="object-position:${s.foco || "50% 30%"}" alt="">`;
    else if (s.foto) imagem = `<div class="k12-polaroide" style="transform:rotate(${(r() * 6 - 3).toFixed(1)}deg)">${a.fig("fita", { x: 150, y: -28, w: 160, rot: -4 })}<img src="${s.foto}" style="object-position:${s.foco || "50% 30%"}" alt=""></div>`;
    let corpo = "";
    switch (s.tipo) {
      case "lista":
        corpo = `<div class="k12-z-alto" data-zona="titulo">${tit(54)}</div>
          <div class="k12-z-itens" data-zona="itens">${s.itens.map((t, i) =>
            `<div class="k12-item" style="transform:rotate(${i % 2 ? 1.4 : -1.2}deg)"><b>${i + 1}</b><span class="item-txt" ${a.fit("itens", 28)}>${a.rico(t)}</span></div>`).join("")}</div>`;
        break;
      case "numero":
        corpo = `<div class="k12-z-meio" data-zona="titulo"><div class="k12-numero" ${a.fit("numero", 120)}>${a.esc(s.numero)}</div>${tit(48)}${tarja}</div>`;
        break;
      case "frase":
        corpo = `<div class="k12-z-meio" data-zona="titulo"><div class="k12-aspas">“</div>${tit(54, "k12-t-frase")}${nota}</div>`;
        break;
      case "cta":
        corpo = `<div class="k12-z-meio" data-zona="titulo">${tit(56)}
          ${s.chamada ? `<div><span class="k12-chamada" ${a.fit("chamada", 34)}>${a.esc(s.chamada)}</span></div>` : ""}${tarja}${nota}</div>
          ${a.fig("seta", { x: 760, y: 1000, w: 220, rot: 150, cls: "k12-seta" })}`;
        break;
      default: {
        const comImg = !!imagem;
        const caixa = s.caixa ? `<div class="k12-tarja k12-tarja-clara" ${a.fit("caixa", 26)}>${a.rico(s.caixa)}</div>` : "";
        corpo = (comImg ? `<div class="k12-imagem ${s.tipo === "capa" ? "k12-img-capa" : ""}">${imagem}</div>` : "") +
          `<div class="${comImg ? (s.tipo === "capa" ? "k12-z-capa" : "k12-z-baixo") : "k12-z-meio"}" data-zona="titulo">
            ${tit(s.tipo === "capa" ? 60 : 50, s.tipo === "capa" ? "k12-t-capa" : "")}${nota}${tarja}${caixa}</div>`;
      }
    }
    const deco = estrela(18 + r() * 30, 560 + r() * 200, 60 + r() * 24, r() * 40) + estrela(970 + r() * 30, 980 + r() * 160, 50 + r() * 24, r() * 40);
    return `<div class="k12-tema-${tema}" style="position:absolute;inset:0"><div class="k12-papel"></div>${faixa("k12-f-alto")}${deco}${corpo}${faixa("k12-f-baixo")}
      ${a.figsDoSlide()}<div class="camada grao" style="--grao:.16"></div></div>`;
  },
  depoisDasFontes(alvo) {
    alvo.closest("body").classList.add(SC.claro("destaque") ? "k12-dq-claro" : "k12-dq-escuro");
  },
});
