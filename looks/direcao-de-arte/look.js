// super-carrossel · look K14 direcao-de-arte · código original
// Uma foto dirigida por slide (cena criada para aquela ideia) + tipografia de revista:
// palavra-chave gigante ATRÁS da pessoa (recorte na frente), serifada itálica misturada com grotesca condensada,
// número fantasma enorme, cabeçalho e rodapé de editorial. Campo "lado" no slide: esq | dir | topo | base.
Carrossel.registra("direcao-de-arte", {
  desenha(s, a) {
    const X = (window.SC && SC.X) || {};
    const claro = X.fundo === "claro";
    const lado = s.lado || (s.tipo === "capa" ? "topo" : "esq");
    const t = String(s.titulo || "");
    const d = s.destaque && t.toLowerCase().includes(s.destaque.toLowerCase()) ? s.destaque : "";
    const i = d ? t.toLowerCase().indexOf(d.toLowerCase()) : -1;
    const antes = i >= 0 ? t.slice(0, i).trim() : t;
    const meio = i >= 0 ? t.slice(i, i + d.length) : "";
    const depois = i >= 0 ? t.slice(i + d.length).trim() : "";
    const tot = String(a.total).padStart(2, "0"), num = String(a.n).padStart(2, "0");

    const foto = s.foto ? a.foto(s.foto, s.foco, "foto-cheia k14-foto") : "";
    const esc = s.escala ? Number(s.escala) : 1;
    const palco = (html) => `<div class="k14-palco ${esc < 1 ? "k14-encolhe" : ""}" style="--esc:${esc}">${html}</div>`;
    const veu = `<div class="k14-veu k14-veu-${lado}"></div>`;
    const rec = X.recorte ? `<img class="k14-recorte" src="${X.recorte}" style="object-position:${s.foco || "50% 30%"}" alt="">` : "";
    const topo = `<header class="k14-topo"><span>${a.arroba()}</span><span class="k14-rot">${a.esc(s.rotulo || "")}</span><span>${num} / ${tot}</span></header>`;
    const pe = a.ultimo ? "" : `<footer class="k14-pe"><span>${a.esc(s.chamada || "Arrasta")}</span>${(window.SC && SC.setaFina) || "→"}</footer>`;
    const apoio = (min) => s.apoio ? `<p class="k14-apoio" ${a.fit("apoio", min || 30)}>${a.rico(s.apoio)}</p>` : "";
    // palavra gigante atrás: cada linha medida para encher a largura
    const gigante = (txt, cls) => {
      const pal = String(txt).split(/\s+/).filter(Boolean);
      const linhas = pal.length > 1 ? [pal.slice(0, -1).join(" "), pal[pal.length - 1]] : pal;
      return `<div class="k14-gigante ${cls || ""}" style="${s.y != null ? `top:${s.y}px;` : ""}${s.cor_gigante ? `color:${s.cor_gigante};` : ""}">${linhas.map((l, k) =>
        `<span class="k14-g k14-g${k}${k === linhas.length - 1 ? " k14-g-ult" : ""}">${a.esc(l)}</span>`).join("")}</div>`;
    };
    let atras = "", frente = "";
    switch (s.tipo) {
      case "capa":
        atras = meio ? gigante(meio, "k14-g-capa") : "";
        frente = `<div class="k14-z-capa" data-zona="titulo"><div class="k14-chapeu" ${a.fit("rotulo", 22)}>${a.esc(s.numero || "")}</div>
            <h1 class="k14-grot" ${a.fit("titulo", 60)}>${a.esc(antes)}</h1></div>
          <div class="k14-z-capa-pe" data-zona="apoio">${apoio(30)}${depois ? `<p class="k14-depois">${a.esc(depois)}</p>` : ""}</div>`;
        break;
      case "numero": {
        const nl = s.num || ({ dir: "esq", esq: "dir", topo: "canto", base: "alto" })[lado] || "esq";
        atras = `<div class="k14-num k14-num-${nl}" style="${s.y != null ? `top:${s.y}px` : ""}">${a.esc(s.numero)}</div>`;
        frente = `<div class="k14-z-sinal k14-z-${lado}" data-zona="titulo">
            <div class="k14-sinal"><i></i>${a.esc(s.rotulo || "Sinal")} ${a.esc(s.numero)}</div>
            <h1 class="k14-tit" ${a.fit("titulo", 64)}>${a.esc(antes)}${meio ? ` <em>${a.esc(meio)}</em>` : ""}${depois ? " " + a.esc(depois) : ""}</h1>
            ${apoio(30)}</div>`;
        break;
      }
      case "frase":
        atras = meio ? gigante(meio, "k14-g-frase") : "";
        frente = `<div class="k14-z-frase" data-zona="titulo"><h1 class="k14-serif" ${a.fit("titulo", 56)}>${a.esc(antes)}</h1>${apoio(30)}</div>`;
        break;
      case "cta":
        atras = s.caixa ? gigante(s.caixa, "k14-g-cta") : "";
        frente = `<div class="k14-z-cta" data-zona="titulo"><h1 class="k14-tit k14-tit-cta" ${a.fit("titulo", 60)}>${a.esc(antes)}${meio ? ` <em>${a.esc(meio)}</em>` : ""}${depois ? " " + a.esc(depois) : ""}</h1>${apoio(30)}</div>
          <div class="k14-z-cta-pe"><div class="k14-botao">${a.esc(s.chamada || "Comenta")}</div></div>`;
        break;
      default:
        frente = `<div class="k14-z-sinal k14-z-${lado}" data-zona="titulo"><h1 class="k14-tit" ${a.fit("titulo", 60)}>${a.esc(antes)}${meio ? ` <em>${a.esc(meio)}</em>` : ""}${depois ? " " + a.esc(depois) : ""}</h1>${apoio(30)}</div>`;
    }
    const bg = s.cor_fundo ? `background:${s.cor_fundo};` : "";
    return `<div class="k14 k14-l-${lado} ${claro ? "k14-claro" : ""}" style="position:absolute;inset:0;${bg}">${palco(foto)}${veu}${atras}${palco(rec)}${frente}${topo}${pe}${a.figsDoSlide()}
      <div class="camada grao" style="--grao:${claro ? 0.10 : 0.12}"></div></div>`;
  },
  depoisDasFontes(alvo) {
    // palavra gigante: a última linha enche a largura; as de cima ficam menores e alinhadas à esquerda
    const larg = 1000;
    alvo.querySelectorAll(".k14-gigante").forEach((g) => {
      const ult = g.querySelector(".k14-g-ult");
      const max = g.classList.contains("k14-g-cta") ? 300 : 340;
      if (ult) SC.preencheLargura(ult, larg, max);
      const f = ult ? parseFloat(ult.style.fontSize) : 200;
      g.querySelectorAll(".k14-g:not(.k14-g-ult)").forEach((l) => { l.style.fontSize = (f * 0.42).toFixed(1) + "px"; });
    });
  },
});
