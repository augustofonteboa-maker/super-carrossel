// super-carrossel · look K13 manchete-bloco · código original
// Cabeçalho com 3 palavras espalhadas, manchete em caixa alta pesada e centralizada, fundo que alterna
// (foto escura → preto → papel → cor), quadradinhos soltos e cartão branco tipo ficha para o texto longo.
Carrossel.registra("manchete-bloco", {
  desenha(s, a) {
    const X = (window.SC && SC.X) || {};
    const r = a.acaso;
    const ciclo = ["escuro", "claro", "cor"];
    const tema = X.fundo || (s.foto ? "foto" : (a.ultimo ? "escuro" : ciclo[(a.n - 2 + 3) % 3]));
    const etq = (X.etiquetas && X.etiquetas.length ? X.etiquetas : [a.C.perfil.nome, "", a.C.perfil.arroba]).slice(0, 3);
    const cab = `<div class="k13-cab">${etq.map((t) => `<span>${a.esc(t)}</span>`).join("")}</div>`;
    const rod = `<div class="k13-rod"><span>${a.arroba()}</span><span>${a.esc(a.C.perfil.nome)}</span></div>`;
    let fundo = `<div class="k13-chapa"></div>`;
    if (s.foto) fundo += a.foto(s.foto, s.foco, "foto-cheia k13-foto") + `<div class="k13-sombra"></div>`;
    const quad = tema === "foto" ? "" : [0, 1, 2, 3].map(() => {
      const lado = r() > 0.5, x = lado ? 22 + r() * 26 : 1034 + r() * 24, y = 160 + r() * 1020;
      return `<i class="k13-q" style="left:${x.toFixed(0)}px;top:${y.toFixed(0)}px"></i>`;
    }).join("");
    const pre = s.rotulo ? `<p class="k13-pre" ${a.fit("rotulo", 28)}>${a.esc(s.rotulo)}</p>` : "";
    const tit = (min, cls) => `<h1 class="k13-titulo ${cls || ""}" ${a.fit("titulo", min)}>${a.titulo(s.titulo, s.destaque)}</h1>`;
    const apoio = s.apoio ? `<p class="k13-apoio" ${a.fit("apoio", 28)}>${a.rico(s.apoio)}</p>` : "";
    let corpo = "";
    switch (s.tipo) {
      case "lista":
        corpo = `<div class="k13-z-alto" data-zona="titulo">${pre}${tit(50)}</div>
          <div class="k13-z-itens" data-zona="itens">${s.itens.map((t, i) =>
            `<div class="k13-item"><b>${String(i + 1).padStart(2, "0")}</b><span class="item-txt" ${a.fit("itens", 28)}>${a.rico(t)}</span></div>`).join("")}</div>`;
        break;
      case "numero":
        corpo = `<div class="k13-z-meio" data-zona="titulo">${pre}<div class="k13-numero" ${a.fit("numero", 120)}>${a.esc(s.numero)}</div>${tit(46)}${apoio}</div>`;
        break;
      case "cta":
        corpo = `<div class="k13-z-meio" data-zona="titulo">${pre}${tit(54)}${apoio}
          ${s.chamada ? `<div class="k13-botao" ${a.fit("chamada", 30)}>${a.esc(s.chamada)}</div>` : ""}</div>`;
        break;
      default: {
        const ficha = s.caixa ? `<div class="k13-ficha" ${a.fit("caixa", 26)}>${s.caixa_rotulo ? `<b class="k13-ficha-r">${a.esc(s.caixa_rotulo)}</b>` : ""}${a.rico(s.caixa)}</div>` : "";
        const z = s.foto ? "k13-z-baixo" : "k13-z-meio";
        corpo = `<div class="${z}" data-zona="titulo">${pre}${tit(s.tipo === "capa" ? 60 : 52, s.tipo === "capa" ? "k13-t-capa" : "")}${apoio}${ficha}</div>`;
      }
    }
    return `<div class="k13-tema-${tema}" style="position:absolute;inset:0">${fundo}${quad}${cab}${corpo}${rod}${a.figsDoSlide()}<div class="camada grao" style="--grao:.1"></div></div>`;
  },
  depoisDasFontes(alvo) {
    alvo.closest("body").classList.add(SC.claro("destaque") ? "k13-dq-claro" : "k13-dq-escuro");
  },
});
