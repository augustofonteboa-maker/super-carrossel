// super-carrossel · look K10 palavra-gigante · código original
// Capa: uma palavra serifada enorme atrás da pessoa (com "recorte") e a frase pequena embaixo.
// Miolo: alterna papel claro e preto; a palavra de destaque vira um bloco condensado gigante.
Carrossel.registra("palavra-gigante", {
  desenha(s, a) {
    const X = (window.SC && SC.X) || {};
    const etq = (X.etiquetas && X.etiquetas.length ? X.etiquetas : ["", "", ""]).slice(0, 3);
    const temFoto = !!s.foto;
    // alterna: capa e cta escuros; miolo claro/escuro um sim um não (ou o "fundo" do slide)
    const claro = X.fundo ? X.fundo === "claro" : (!temFoto && s.tipo !== "capa" && s.tipo !== "cta" && a.n % 2 === 0);
    const cab = `<div class="k10-cab">${etq.map((t, i) => `<span class="k10-etq"><i class="k10-pt k10-pt${i}"></i>${a.esc(t)}</span>`).join("")}</div>`;
    const ano = new Date().getFullYear();
    const rod = `<div class="k10-rod">© ${ano} ${a.esc(a.C.perfil.nome || a.C.perfil.arroba)}. Todos os direitos reservados.</div>`;
    const arraste = a.ultimo ? "" : `<div class="k10-arraste">arraste ${SC.setaFina}</div>`;
    const tit = (min, cls) => `<h1 class="k10-titulo ${cls || ""}" ${a.fit("titulo", min)}>${a.titulo(s.titulo, s.destaque)}</h1>`;
    const apoio = s.apoio ? `<p class="k10-apoio" ${a.fit("apoio", 26)}>${a.rico(s.apoio)}</p>` : "";
    let fundo = claro ? `<div class="k10-papel"></div>` : `<div class="k10-preto"></div>`;
    if (temFoto) fundo += a.foto(s.foto, s.foco, "foto-cheia k10-foto" + (s.tipo === "capa" ? "" : " k10-foto-pb")) + `<div class="k10-sombra ${s.tipo === "capa" ? "" : "k10-sombra-lado"}"></div>`;
    let corpo = "";
    if (s.tipo === "capa") {
      const palavra = s.rotulo || s.destaque || String(s.titulo).split(" ")[0];
      corpo = `<div class="k10-gigante" id="k10g">${a.esc(palavra)}</div>
        ${X.recorte ? `<img class="k10-recorte" src="${X.recorte}" style="object-position:${s.foco || "50% 30%"}" alt="">` : ""}
        <div class="k10-z-capa" data-zona="titulo">${tit(44, "k10-t-capa")}${apoio}<div class="k10-toggle"><i></i></div></div>`;
    } else if (s.tipo === "lista") {
      corpo = `<div class="k10-z-lista" data-zona="itens">
          <div class="k10-lista-col">${s.itens.map((t) => `<div class="k10-li"><span class="item-txt" ${a.fit("itens", 26)}>${a.rico(t)}</span></div>`).join("")}</div>
          <div class="k10-lista-tit">${tit(48, "k10-t-lista")}${apoio}</div>
        </div>`;
    } else if (s.tipo === "numero") {
      corpo = `<div class="k10-z-meio" data-zona="titulo"><div class="k10-numero" ${a.fit("numero", 120)}>${a.esc(s.numero)}</div>${tit(40)}${apoio}${arraste}</div>`;
    } else if (s.tipo === "frase") {
      corpo = `<div class="k10-z-post" data-zona="titulo"><div class="k10-post">
          <div class="k10-post-topo">${a.avatar("k10-av")}<div><b>${a.esc(a.C.perfil.arroba.replace("@", ""))}</b><span>${a.esc(a.C.perfil.nome)}</span></div></div>
          <div class="k10-post-txt" ${a.fit("titulo", 34)}>${a.titulo(s.titulo, s.destaque)}</div>
          ${s.apoio ? `<div class="k10-post-nota" ${a.fit("apoio", 22)}>(${a.rico(s.apoio)})</div>` : ""}
          <div class="k10-post-icos">${SC.icones()}</div></div></div>`;
    } else if (s.tipo === "cta") {
      corpo = `<div class="k10-z-meio" data-zona="titulo">${tit(48, "k10-t-cta")}${apoio}
        ${s.chamada ? `<div><span class="k10-chamada" ${a.fit("chamada", 30)}>${a.esc(s.chamada)}</span></div>` : ""}</div>`;
    } else {
      // conteudo: frase pequena + a palavra de destaque como bloco condensado gigante
      const t = String(s.titulo || ""), d = s.destaque || "";
      const i = d ? t.toLowerCase().indexOf(d.toLowerCase()) : -1;
      const antes = i >= 0 ? t.slice(0, i).trim() : t;
      let meio = i >= 0 ? t.slice(i, i + d.length) : "", depois = i >= 0 ? t.slice(i + d.length).trim() : "";
      if (/^[.,!?:;…]+$/.test(depois)) { meio += depois; depois = ""; }
      const caixa = s.caixa ? `<p class="k10-caixa" ${a.fit("caixa", 24)}>${a.rico(s.caixa)}</p>` : "";
      corpo = `<div class="k10-z-meio ${temFoto ? "k10-esq" : ""}" data-zona="titulo">
          ${antes ? `<p class="k10-pre" ${a.fit("titulo", 30)}>${a.esc(antes)}</p>` : ""}
          ${caixa}
          ${meio ? `<div class="k10-bloco" ${a.fit("titulo", 70)}>${a.esc(meio)}</div>` : ""}
          ${depois ? `<p class="k10-pos" ${a.fit("titulo", 28)}>${a.esc(depois)}</p>` : ""}
          ${apoio}${arraste}</div>`;
    }
    return `<div class="${claro ? "k10-claro" : "k10-escuro"}" style="position:absolute;inset:0">${fundo}${cab}${corpo}${rod}${a.figsDoSlide()}
      <div class="camada grao" style="--grao:${claro ? 0.16 : 0.08}"></div></div>`;
  },
  depoisDasFontes(alvo) {
    const g = alvo.querySelector("#k10g");
    if (g) SC.preencheLargura(g, 1000, 420);
  },
});
