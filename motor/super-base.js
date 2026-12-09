// super-carrossel · peças comuns aos looks K9 a K13 (código original)
// Carregado depois do base.js do motor e antes do Carrossel.monta().
(function () {
  const C = window.CARROSSEL;
  const X = C.extra || {};

  // cor de uma variável da marca -> é clara? (para escolher texto escuro ou claro em cima dela)
  function claro(variavel) {
    const v = getComputedStyle(document.documentElement).getPropertyValue("--" + variavel).trim();
    const c = document.createElement("canvas").getContext("2d");
    c.fillStyle = v || "#000";
    const hex = c.fillStyle;
    let r, g, b;
    if (hex.startsWith("#")) { r = parseInt(hex.slice(1, 3), 16); g = parseInt(hex.slice(3, 5), 16); b = parseInt(hex.slice(5, 7), 16); }
    else { [r, g, b] = (hex.match(/\d+/g) || [0, 0, 0]).map(Number); }
    const L = (x) => { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); };
    return 0.2126 * L(r) + 0.7152 * L(g) + 0.0722 * L(b) > 0.42;
  }

  // ícones de interação genéricos (traço simples, nenhum logo de rede)
  const ICONES = {
    coracao: '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
    balao: '<path d="M4 5h16v11H9l-5 4z"/>',
    enviar: '<path d="M21 3 3 10l7 3 3 7z"/><path d="m10 13 4-4"/>',
    salvar: '<path d="M6 3h12v18l-6-4-6 4z"/>',
  };
  function icones(lista) {
    return (lista || ["coracao", "balao", "enviar", "salvar"]).map((k) =>
      `<svg class="sc-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round">${ICONES[k]}</svg>`).join("");
  }

  // palavra gigante: cresce até ocupar a largura (sem passar da altura máxima)
  function preencheLargura(el, largura, alturaMax) {
    el.style.fontSize = "100px";
    el.style.whiteSpace = "nowrap";
    const larg0 = el.style.width;
    el.style.width = "max-content";
    const w = el.getBoundingClientRect().width || 1;
    el.style.width = larg0;
    let f = 100 * largura / w;
    if (alturaMax) f = Math.min(f, alturaMax / 0.8);
    el.style.fontSize = f.toFixed(1) + "px";
  }

  // seta fina "arraste ⟶"
  const setaFina = '<svg class="sc-seta" viewBox="0 0 60 12" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M0 6h56M50 1l6 5-6 5"/></svg>';

  // papel: fibra + grão (gerado; nada de textura de terceiro)
  const papel = "url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='400' height='400'><filter id='p'><feTurbulence type='fractalNoise' baseFrequency='.012 .9' numOctaves='2' seed='4'/><feColorMatrix values='0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 .18 0'/></filter><rect width='100%' height='100%' filter='url(%23p)'/></svg>\")";

  window.SC = { X, claro, icones, preencheLargura, setaFina, papel };
})();
