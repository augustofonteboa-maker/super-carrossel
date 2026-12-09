// super-carrossel · motor de composição "revista" (código original) · looks K15 noturno, K16 galeria, K17 estudio-cor
//
// DIAGRAMAÇÃO EM GRADE (5ª versão, 08/12): referencias/diagramacao.md
//   Tudo mora numa grade fixa, igual em todos os slides (Müller-Brockmann, Vignelli, Samara; medido nas referências):
//   margens 90 nas laterais, 180 em cima (a moldura @ · 01/08 fica dentro dela), 108 embaixo;
//   6 colunas de 135 com intervalo de 18 · 6 linhas de 162 com intervalo de 18 (módulo 135×162 = 4:5, a proporção da página).
//   Linhas de pendurar (topo da maiúscula): L1 180 · L2 360 · L3 540 · L4 720 · L5 900 · L6 1080. Linha de base: 1242.
//   Texto SEMPRE alinhado à esquerda, numa linha de coluna. Três tamanhos fixos (título, apoio, moldura): se não cabe, corta o texto.
//
// Campos do slide (grade):
//   bloco         "1-4 topo"  colunas (1 a 6) + onde o bloco (número + título + apoio) mora:
//                 topo = pendura na L1 · L2..L6 = pendura nessa linha · base = senta na linha de base (1242) · B1..B5 = senta no fim da linha N
//                 padrão: miolo "1-4 topo", capa "1-5 topo", CTA "1-6 topo"
//   bloco_apoio   manda o apoio para outro lugar da grade (ex.: "1-3 base")
//   bloco_extra   manda a lista/comentário para outro lugar (ex.: "3-6 base")
//   glinha        linha (1 a 6) onde pendura a palavra gigante (ou gy em px)
//   pessoa        {x: %, y: px, escala}  move/encolhe foto + recorte juntos, presos no chão
//   (legado: pos / apoio_pos / extra_pos / num_pos / largura viram posições da grade)
//
// Outros campos: gigante, gblur, galign · arte (selecao, fontes, aperto, marca, cores, caindo, escolha, comentario) · linhas (quebra manual)
//   degraus ["Quer o","passo","a passo?"] (cada linha desce uma coluna) · apoio_tarja · ponte · marca_area · impresso · amostras
//   entrelinha (px) só quando um acento de maiúscula (É, Á) encosta na linha de cima: abre a entrelinha daquele título (padrão 108; use 122)
//   quadro:false · arrasta:false · arrasta_pos:"esq" · grao:false · veu_topo (true|"forte") · adesivo:false · sem_foto · cor_fundo · fundo
//
// PÁGINAS SÓ DE TEXTO (09/12, referencias/linha-editorial.md): slide sem foto = página de revista. A letra É a imagem.
//   Mesmo sistema dos slides com foto (título pendurado em L1, mesmos tamanhos); a pessoa da metade de baixo vira um objeto tipográfico.
//   fundo        "papel" (papel com textura) · "escuro" (o fundo do look) · "cor" (bloco na cor do look: virada)
//   monumento    palavra ou número enorme sentado no eixo, sangrando pela base (e pela direita, se for longo): o lugar da pessoa
//                mon_fonte "serifa" | "titulo" | "contorno" · mon_cor "acento" | "tinta" | "fantasma" · mon_corte (fração cortada, 0.16)
//   classe       verbete: "di·re·ção · substantivo feminino", linha mono logo acima do monumento (a palavra do dicionário)
//   pagina       "citacao": título em serifada itálica + aspas gigantes sangrando no canto de baixo · assina: "Augusto Fonte"
//   indice       ["Roteiro","Referência",…]: sumário em lista grande numerada (zona própria, padrão "1-6 L3"; bloco_indice muda)
//   riscado      palavra do título riscada à mão · correcao: a palavra certa escrita à mão por cima (corr_lado "cima" | "baixo")
//   secao        (no topo do slides.json) nome da seção/série na moldura, na coluna 4: a linha editorial do perfil
(function () {
  // ---- a grade ----
  const G = { W: 1080, H: 1350, ml: 90, mt: 180, mb: 108, col: 135, gc: 18, row: 162, gr: 18 };
  const colX = (c) => G.ml + (c - 1) * (G.col + G.gc);
  const spanW = (n) => n * G.col + (n - 1) * G.gc;
  const linhaY = (k) => G.mt + (k - 1) * (G.row + G.gr);          // topo da linha k: 180, 360, 540, 720, 900, 1080
  const fimY = (k) => linhaY(k) + G.row;                           // fim da linha k: 342, 522, 702, 882, 1062, 1242
  const BASE = G.H - G.mb;                                         // 1242
  SC.grade = { G, colX, spanW, linhaY, fimY, BASE };

  const LEGADO = { "alto-esq": "1-4 topo", "alto-dir": "4-6 topo", alto: "1-6 topo", "base-esq": "1-4 base", "base-dir": "4-6 base",
    base: "1-6 base", "meio-esq": "1-4 L3", "meio-dir": "4-6 L3", centro: "1-6 L3" };

  // "1-4 topo" -> {x, w, top|bottom, ancora}
  function lugar(txt, largura) {
    const t = String(txt || "1-4 topo").trim().split(/\s+/);
    const cols = (t.find((p) => /^\d(-\d)?$/.test(p)) || "1-4").split("-").map(Number);
    const c0 = Math.max(1, Math.min(6, cols[0])), c1 = Math.max(c0, Math.min(6, cols[1] || cols[0]));
    let n = c1 - c0 + 1;
    if (largura) n = Math.max(1, Math.min(7 - c0, Math.round((largura + G.gc) / (G.col + G.gc))));
    const z = (t.find((p) => !/^\d(-\d)?$/.test(p)) || "topo").toLowerCase();
    const r = { x: colX(c0), w: spanW(n), c0, n };
    if (z === "base") return { ...r, ancora: "base", fim: BASE };
    if (/^b[1-6]$/.test(z)) return { ...r, ancora: "base", fim: fimY(+z[1]) };
    if (/^l[1-6]$/.test(z)) return { ...r, ancora: "topo", ini: linhaY(+z[1]) };
    return { ...r, ancora: "topo", ini: linhaY(1) };
  }
  const css = (L) => L.ancora === "base"
    ? `left:${L.x}px;width:${L.w}px;top:${G.mt}px;height:${L.fim - G.mt}px;`
    : `left:${L.x}px;width:${L.w}px;top:${L.ini}px;height:${BASE - L.ini}px;`;

  function blocoDe(s, a) {
    if (s.bloco) return lugar(s.bloco);
    if (s.pos) return lugar(LEGADO[s.pos] || s.pos, s.largura);
    if (s.tipo === "capa") return lugar("1-5 topo");
    if (a.ultimo) return lugar("1-6 topo");
    return lugar("1-4 topo");
  }
  const outroLugar = (novo, legado) => (novo ? lugar(novo) : legado ? lugar(LEGADO[legado] || legado) : null);

  function partes(s) {
    const t = String(s.titulo || "");
    const d = s.destaque && t.toLowerCase().includes(s.destaque.toLowerCase()) ? s.destaque : "";
    const i = d ? t.toLowerCase().indexOf(d.toLowerCase()) : -1;
    return {
      antes: i >= 0 ? t.slice(0, i).trim() : t,
      meio: i >= 0 ? t.slice(i, i + d.length) : "",
      depois: i >= 0 ? t.slice(i + d.length).trim() : "",
    };
  }

  // ---- tipografia conceitual: a letra conta a ideia do slide (campo "arte") ----
  const CORES = ["#FF3D7F", "#2BE07A", "#FFB21E", "#29B6FF", "#B44DFF", "#FF6A2B", "#F6F05A"];
  const letras = (w, fn) => [...String(w)].map((c, i) => (c === " " ? " " : fn(c, i))).join("");
  function arteNaPalavra(w, s, a) {
    const e = a.esc;
    switch (s.arte) {
      case "fontes": return letras(w, (c, i) => `<span class="rv-fx rv-fx-${i % 7}">${e(c)}</span>`);
      case "cores": { const P = s.cores || CORES; return letras(w, (c, i) => `<span style="color:${P[i % P.length]}">${e(c)}</span>`); }
      case "caindo": {
        const n = [...String(w)].length;
        // giro de no máximo 12° (mais que isso o "h" vira "b") e queda curta: a palavra se lê no 1º olhar
        return letras(w, (c, i) => { const k = i / Math.max(1, n - 1);
          return `<span class="rv-cai" style="transform:translate(${(k * 0.04).toFixed(2)}em,${(k * k * 0.6).toFixed(2)}em) rotate(${(k * k * (i % 2 ? 12 : -10)).toFixed(0)}deg)">${e(c)}</span>`; });
      }
      case "selecao": return `<span class="rv-sel">${e(w)}<i class="rv-h rv-h1"></i><i class="rv-h rv-h2"></i><i class="rv-h rv-h3"></i><i class="rv-h rv-h4"></i><b class="rv-sel-nome">${e(s.sel_nome || w.toLowerCase())}</b></span>`;
      default: return e(w);
    }
  }
  // título em linhas definidas (quebra manual; o tamanho NÃO muda por linha: a grade tem um tamanho de título só)
  function emLinhas(s, a, meioHtml) {
    return (s.linhas || []).map((l) => {
      const d = s.destaque && l.toLowerCase().includes(String(s.destaque).toLowerCase()) ? s.destaque : "";
      const esm = (t) => (s.arte === "aperto" && t.trim() ? `<span class="rv-esmaga">${a.esc(t)}</span>` : a.esc(t));
      const i = d ? l.toLowerCase().indexOf(d.toLowerCase()) : -1;
      const html = d ? esm(l.slice(0, i)) + `<em class="rv-em-${s.arte || "normal"}">${meioHtml}</em>` + esm(l.slice(i + d.length)) : esm(l);
      return `<span class="rv-l">${html}</span>`;
    }).join("");
  }
  function extraDaArte(s, a) {
    if (s.arte === "escolha") return `<div class="rv-escolha">${(s.opcoes || []).map(([t, ok]) =>
      `<div class="rv-op ${ok ? "rv-op-sim" : "rv-op-nao"}"><i>${ok ? '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>' : ""}</i><span>${a.esc(t)}</span></div>`).join("")}</div>`;
    if (s.arte === "comentario") return `<div class="rv-coment ${s.caixa_tam === "grande" ? "rv-coment-grande" : ""}">${a.avatar("rv-coment-av")}<span class="rv-coment-txt">${a.esc(s.caixa || "")}<i class="rv-caret"></i></span><b>Publicar</b></div>`;
    return "";
  }

  // composição: palavra de 1 ou 2 letras ("o", "a", "é", "de", "no") nunca fica sozinha no fim da linha
  // (duas passadas, para "é o que" colar inteiro; vale também logo depois do ** do negrito)
  const cola1 = (t) => t.replace(/(^|[\s(]|\*\*)([A-Za-zÀ-ÿ]{1,2})\s+(?=\S)/g, "$1$2\u00a0");
  const cola = (t) => cola1(cola1(String(t || "")));
  SC.revista = function (tema) {
    return {
      desenha(s, a) {
        const X = SC.X || {};
        const L = blocoDe(s, a);
        const { antes, meio, depois } = partes(s);
        // a palavra gigante já é o destaque: não repete no título
        const repete = s.gigante && meio && String(s.gigante).toLowerCase().includes(meio.toLowerCase().replace(/[.?!]$/, ""));
        const naGigante = s.gigante && s.arte === "selecao";
        const meioHtml = naGigante ? a.esc(meio) : arteNaPalavra(meio, s, a);
        const em = meio && !repete ? `${s.quebra === "destaque" ? "<br>" : " "}<em class="rv-em-${s.arte || "normal"}">${meioHtml}</em>` : "";
        const antesHtml = s.arte === "aperto" ? `<span class="rv-esmaga">${a.esc(antes)}</span>` : a.esc(antes);
        const titulo = s.degraus
          ? s.degraus.map((l, k) => `<span class="rv-dg" style="--k:${k}">${k ? `<em class="rv-em-normal">${a.esc(l)}</em>` : a.esc(l)}</span>`).join("")
          : s.linhas ? emLinhas(s, a, meioHtml) : `${antesHtml}${em}${depois ? " " + a.esc(depois) : ""}`;
        const p = s.pessoa || {};
        const pessoaCss = `--px:${p.x || 0}%;--py:${p.y || 0}px;--pesc:${p.escala || 1}${s.contorno ? `;--contorno:${s.contorno}px` : ""}`;

        // página só de texto: sem foto (nem recorte no papel) → o fundo vira papel, escuro ou cor, e a letra ocupa o lugar da pessoa
        const soTexto = !!(s.pagina || s.monumento || s.indice || (!s.foto && !X.recorte && !s.impresso));
        const fp = soTexto ? ({ claro: "papel", papel: "papel", cor: "cor", escuro: "escuro" }[s.fundo] || (tema === "galeria" ? "papel" : "escuro")) : null;
        // camadas: fundo (foto cheia) · véu · gigante · pessoa (recorte) · texto · moldura
        const claro = fp ? fp === "papel" : X.fundo === "claro" || (tema === "galeria" && X.fundo !== "escuro");
        const fotoCheia = (tema !== "galeria" || s.cheia) && !s.sem_foto && !s.impresso;
        // a foto deixa alguma borda do quadro descoberta? (encolhida OU deslocada: mover x/y também abre uma faixa vazia)
        const pe = p.escala || 1, tx = (p.x || 0) * 10.8, ty = p.y || 0;
        const fl = 540 - 540 * pe + tx > 1, fr = 540 + 540 * pe + tx < 1079, ft = 1350 - 1350 * pe + ty > 1, fb = 1350 + ty < 1349;
        const encolhe = pe < 1 || fl || fr || ft || fb ? "rv-encolhe" : "";
        // atrás dela, a mesma foto ampliada e desfocada continua a luz e a vinheta do estúdio (sem retângulo de cor chapada)
        const ext = s.foto && fotoCheia && encolhe && s.fundo_ext !== false ? `<div class="rv-fundo-ext">${a.foto(s.foto, s.foco, "foto-cheia")}</div>` : "";
        // a borda só esfuma do lado em que a foto fica dentro do quadro (o lado que sangra continua nítido)
        const mascara = encolhe ? `-webkit-mask-image:linear-gradient(90deg,${fl ? "transparent 0,#000 22%" : "#000 0"},${fr ? "#000 78%,transparent 100%" : "#000 100%"}),linear-gradient(180deg,${ft ? "transparent 0,#000 24%" : "#000 0"},${fb ? "#000 76%,transparent 100%" : "#000 100%"});-webkit-mask-composite:source-in;mask-composite:intersect;` : "";
        const foto = s.foto && fotoCheia ? `${ext}<div class="rv-fundo ${encolhe}" style="${pessoaCss};${mascara}">${a.foto(s.foto, s.foco, "foto-cheia rv-foto")}</div>` : "";
        // véu só do lado do texto (para ler sem caixa)
        const ladoVeu = L.ancora === "base" ? "base" : L.c0 >= 4 ? "dir" : L.ini >= linhaY(3) ? (L.c0 >= 3 ? "dir" : "esq") : "alto";
        const veu = (fotoCheia && s.foto && !claro && s.veu !== false ? `<div class="rv-veu rv-veu-${ladoVeu}"></div>` : "")
          + (s.veu_topo ? `<div class="rv-veu-topo ${s.veu_topo === "forte" ? "rv-forte" : ""}"></div>` : "");
        const usaRecorte = X.recorte && !s.impresso && (tema === "galeria" ? !s.cheia : (!!s.gigante || !!s.sem_foto));
        const im = s.impresso;
        const impresso = im && s.foto ? `<div class="rv-impresso" style="left:${im.x}px;top:${im.y}px;width:${im.w}px;transform:rotate(${im.rot || 0}deg)">${a.foto(s.foto, s.foco, "rv-impresso-img")}</div>` : "";
        const pessoa = usaRecorte ? `<img class="rv-pessoa" src="${X.recorte}" style="${pessoaCss}" alt="">` : "";
        const gig = s.gigante ? (() => {
          const pal = String(s.gigante).split(/\s+/).filter(Boolean);
          const linhas = pal.length > 2 ? [pal.slice(0, -1).join(" "), pal[pal.length - 1]] : pal.length === 2 && s.gquebra ? pal : [pal.join(" ")];
          const top = s.glinha ? linhaY(s.glinha) : s.gy != null ? s.gy : linhaY(3);
          return `<div class="rv-gig rv-gig-${s.galign || "esq"}" style="top:${top}px;${s.gblur ? `filter:blur(${s.gblur}px);` : ""}">${linhas.map((l, k) =>
            `<span class="rv-g ${k === linhas.length - 1 ? "rv-g-ult" : ""}">${k === linhas.length - 1 && s.arte === "selecao" ? arteNaPalavra(l, s, a) : a.esc(l)}</span>`).join("")}</div>`;
        })() : "";

        // número da lista: sempre no mesmo lugar, logo acima do título, no mesmo eixo (nunca pula de canto)
        const numHtml = s.tipo === "numero" && s.numero ? `<div class="rv-num">${a.esc(String(s.numero).replace(/^0+(?=\d)/, ""))}</div>` : "";
        const LA = outroLugar(s.bloco_apoio, s.apoio_pos);
        const LE = outroLugar(s.bloco_extra, s.extra_pos);
        const apl = s.apoio_largura ? `style="max-width:${s.apoio_largura}px"` : "";
        const apoio = s.apoio ? (s.apoio_tarja
          ? `<p class="rv-apoio rv-apoio-tarja" ${a.fit("apoio", 999)} ${apl}><span class="rv-tarja">${a.rico(cola(s.apoio))}</span></p>`
          : `<p class="rv-apoio" ${a.fit("apoio", 999)} ${apl}>${a.rico(cola(s.apoio))}</p>`) : "";
        const h = s.tipo === "capa" ? "h1" : "h2";
        const extra = extraDaArte(s, a);
        // título e apoio não encolhem (um tamanho só na grade): se não couber, o motor avisa e o texto é que diminui
        const tipoCls = s.tipo === "capa" && s.gigante ? "capa-sub" : s.tipo;  // capa com palavra gigante: o título é o tamanho do sistema, a gigante domina
        // revisão: a palavra errada riscada à mão e a certa escrita por cima (marca de revisor)
        let titHtml = titulo;
        if (s.riscado) {
          const r = a.esc(s.riscado), k = titHtml.indexOf(r);
          if (k >= 0) titHtml = titHtml.slice(0, k) + `<span class="rv-risca">${r}<svg class="rv-risco" viewBox="0 0 100 20" preserveAspectRatio="none"><path d="M1 13 C 22 8, 48 12, 70 8 S 92 6, 99 7"/></svg>`
            + `</span>` + (s.correcao && (s.corr_lado || "lado") === "lado" ? `<b class="rv-fx-rev rv-corr rv-corr-lado">${a.esc(s.correcao)}</b>` : "") + titHtml.slice(k + r.length);
          if (s.correcao && (s.corr_lado || "lado") !== "lado") titHtml = titHtml.replace(`<svg class="rv-risco"`, `<b class="rv-fx-rev rv-corr rv-corr-${s.corr_lado}">${a.esc(s.correcao)}</b><svg class="rv-risco"`);
        }
        const citacao = s.pagina === "citacao";
        const bloco = `${numHtml}<${h} class="rv-tit rv-tit-${tipoCls} ${citacao ? "rv-tit-citacao" : ""} ${s.linhas ? "rv-linhas" : ""} ${s.degraus ? "rv-degraus" : ""} rv-arte-${s.arte || "normal"}" ${a.fit("titulo", 999)}${s.entrelinha ? ` style="line-height:${+s.entrelinha}px"` : ""}>${titHtml}</${h}>${LE ? "" : extra}`;
        const assina = s.assina ? `<div class="rv-assina" data-papel="meta">${a.esc(s.assina)}</div>` : "";
        const zcls = `rv-z rv-z-${L.ancora} ${s.degraus ? "rv-z-degraus" : ""}`;
        const dg = s.degraus ? `--degrau:${s.degrau || G.col + G.gc}px;--dgn:${s.degraus.length - 1};` : "";
        const arrastaBloco = a.primeiro && s.arrasta !== false && (s.monumento || s.arrasta_pos === "bloco") ? `<div class="rv-arrasta rv-arrasta-bloco" data-papel="meta"><span>Arrasta</span>${SC.setaFina}</div>` : "";
        let texto = `<div class="${zcls}" style="${css(L)}${dg}" data-zona="titulo" data-grade="${L.c0}-${L.c0 + L.n - 1} ${L.ancora}">${bloco}${LA ? "" : apoio}${LA ? "" : assina}${arrastaBloco}</div>`;
        if (LA && apoio) texto += `<div class="rv-z rv-z-${LA.ancora} rv-z-so-apoio" style="${css(LA)}" data-zona="apoio">${apoio}${assina}</div>`;
        const extraZona = LE && extra ? `<div class="rv-z rv-z-${LE.ancora} rv-z-extra" style="${css(LE)}" data-zona="acao">${extra}</div>` : "";
        // sumário: lista grande numerada, numa zona própria da grade (o número mono fica na coluna 1, a palavra começa na coluna 2)
        const LI = (s.indice || []).length ? lugar(s.bloco_indice || "1-6 L3") : null;
        const indice = LI ? `<div class="rv-z rv-z-${LI.ancora} rv-z-indice" style="${css(LI)}" data-zona="itens" data-grade="${LI.c0}-${LI.c0 + LI.n - 1} ${LI.ancora}">${s.indice.map((t, k) =>
          `<div class="rv-ix"><span class="rv-ix-n" data-papel="meta">${String(k + 1).padStart(2, "0")}</span><span class="rv-ix-t">${a.rico(t)}</span></div>`).join("")}</div>` : "";
        // monumento: a palavra (ou o número) é a imagem; senta no eixo e sangra pela base. Tamanho e altura saem em depoisDasFontes
        // mon_repete N: a palavra empilhada N vezes, cada linha mais apagada, descendo para fora da página (repetição, monotonia)
        // monumento: "Refe-|rência" quebra em linhas (pôster suíço: a palavra longa cresce em 2 linhas em vez de sair pequena)
        // mon_lado "alto": pendura logo abaixo do título (a revisão: a palavra certa colada na riscada), o apoio vai para a base
        const rep = Math.max(1, +s.mon_repete || 1);
        const monLinhas = rep > 1 ? Array(rep).fill(String(s.monumento || "")) : String(s.monumento || "").split("|");
        const mon = s.monumento ? `<div class="rv-mon rv-mon-${s.mon_fonte || "serifa"} rv-mon-${s.mon_cor || "acento"} ${rep > 1 ? "rv-mon-repete" : ""} ${monLinhas.length > 1 && rep === 1 ? "rv-mon-linhas" : ""}" data-lado="${s.mon_lado || "base"}" data-repete="${rep}" data-corte="${s.mon_corte ?? ""}" data-sobra="${s.mon_sobra ?? ""}" data-max="${s.mon_max || 980}">${monLinhas.map((l, k) =>
          `<span class="rv-mon-p" style="opacity:${(rep > 1 ? Math.max(0.1, 1 - k * 0.3) : 1).toFixed(2)}">${a.esc(l)}</span>`).join("")}</div>`
          + (s.classe ? `<div class="rv-classe" data-papel="meta">${a.esc(s.classe)}</div>` : "") : "";
        const aspas = citacao ? `<div class="rv-aspas" aria-hidden="true">”</div>` : "";

        // ação: só no último slide, discreta
        const acao = a.ultimo && s.chamada ? `<div class="rv-acao rv-acao-${s.acao_pos || "base-esq"}"><span>${a.esc(s.chamada)}</span></div>` : "";
        // moldura fixa (sistema): @ na coluna 1, contador fechando a coluna 6, mesma altura em todo slide; "Arrasta" só na capa
        const dd = (k) => String(k).padStart(2, "0");
        const sec = s.secao === false ? "" : s.secao || X.secao || "";
        const quadro = s.quadro === false ? "" : `<div class="rv-quadro"><span>${a.arroba()}</span>${sec ? `<span class="rv-secao">${a.esc(sec)}</span>` : ""}<span>${dd(a.n)} / ${dd(a.total)}</span></div>`;
        // com monumento na capa, a base é da palavra: o "Arrasta" entra no bloco, logo abaixo do texto, no mesmo eixo
        const arrastaNoBloco = a.primeiro && s.arrasta !== false && (s.monumento || s.arrasta_pos === "bloco");
        const arrasta = a.primeiro && s.arrasta !== false && !arrastaNoBloco ? `<div class="rv-arrasta ${s.arrasta_pos === "esq" ? "rv-arrasta-esq" : ""}"><span>Arrasta</span>${SC.setaFina}</div>` : "";
        const marcaTxt = `<div class="rv-marca">${Array.from({ length: 14 }, () =>
          `<span>${Array.from({ length: 6 }, () => a.esc(s.marca || "banco de imagens")).join(" · ")}</span>`).join("")}</div>`;
        const marca = s.arte === "marca" ? (s.marca_area
          ? `<div class="rv-marca-caixa" style="${s.marca_tam ? `--marca-t:${s.marca_tam}px;` : ""}clip-path:polygon(${String(s.marca_area).trim().split(/\s+/).map((q) => q.split(",").map((v) => v + "px").join(" ")).join(",")})">${marcaTxt}</div>`
          : marcaTxt) : "";
        const cores = { acento: "var(--acento)", tinta: "var(--tinta)", num: "var(--num)" };
        const pontes = (s.pontes || (s.ponte ? [s.ponte] : [])).map((q) =>
          `<div class="rv-ponte rv-ponte-${q.fonte || "fina"} rv-ponte-${q.z || "atras"}" style="left:${q.x}px;top:${q.y}px;font-size:${q.tam || 600}px;color:${cores[q.cor] || q.cor || "var(--num)"}">${a.esc(q.texto)}</div>`).join("");
        const amostras = (s.amostras || []).length ? `<div class="rv-amostras" style="${s.amostras_css || ""}">${s.amostras.map((c, k) =>
          `<i style="background:${c};--k:${k}"></i>`).join("")}</div>` : "";
        const malha = s.malha || (C0().malha) ? malhaHtml() : "";

        const bg = s.cor_fundo ? `background:${s.cor_fundo};` : "";
        const cls = `rv rv-${tema} ${claro ? "rv-claro" : ""} ${fp ? `rv-pg rv-pg-${fp}` : ""} ${s.quadro === false ? "" : "rv-com-quadro"} ${s.grao === false ? "" : "rv-grao"} ${s.adesivo === false ? "rv-sem-adesivo" : ""} ${s.contorno ? "rv-com-contorno" : ""}`;
        return `<div class="${cls}" style="position:absolute;inset:0;${bg}">
          ${foto}${veu}${pontes}${gig}${mon}${aspas}${impresso}${pessoa}${marca}${amostras}${texto}${extraZona}${indice}${acao}${quadro}${arrasta}${a.figsDoSlide()}${malha}</div>`;
      },
      depoisDasFontes(alvo) {
        // monumento: o maior tamanho que (1) cabe na largura do eixo até a borda direita + sobra e (2) não sobe até o texto
        // (fica >= 72 px abaixo da última linha do bloco). Senta com mon_corte da altura da maiúscula abaixo da borda de baixo.
        alvo.querySelectorAll(".rv-mon").forEach((m) => {
          const ls = [...m.querySelectorAll(".rv-mon-p")];
          const n = ls.length, rep = +m.dataset.repete || 1, lado = m.dataset.lado || "base";
          // mede a TINTA (canvas): altura acima da linha de base, recuo da itálica e largura real de cada linha
          const ctx = document.createElement("canvas").getContext("2d");
          const cs = getComputedStyle(ls[0]);
          ctx.font = `${cs.fontStyle} ${cs.fontWeight} 100px ${cs.fontFamily}`;
          if ("letterSpacing" in ctx) ctx.letterSpacing = cs.letterSpacing;
          const med = ls.map((q) => ctx.measureText(q.textContent));
          const asc100 = Math.max(...med.map((t) => t.actualBoundingBoxAscent));
          const esq100 = med[0].actualBoundingBoxLeft;
          const larg100 = Math.max(...med.map((t) => t.actualBoundingBoxLeft + t.actualBoundingBoxRight));
          const ultimo = ls[n - 1].textContent;
          // corte: quanto fica abaixo da borda. Com minúscula, pela altura do "x" (18%); senão pela maiúscula (16%)
          const xh100 = ctx.measureText("x").actualBoundingBoxAscent;
          const corteAbs100 = m.dataset.corte !== "" ? +m.dataset.corte * asc100 : /[?!.:;]$/.test(ultimo.trim()) && ultimo.trim().length <= 2 ? -0.1 * asc100
            : /[a-zà-ÿ]/.test(ultimo) ? 0.18 * xh100 : 0.16 * asc100;
          // sobra pela direita: 40 px de sangria; palavra que termina em pontuação fica inteira, a 30 px da borda (ponto cortado parece erro)
          const pont = ls.some((q) => /[.,!?…:;]$/.test(q.textContent.trim()));
          const sobra = m.dataset.sobra !== "" ? +m.dataset.sobra : pont ? -30 : 40, max = +m.dataset.max || 980;
          // entrelinha das linhas do monumento (× tamanho): o acento da linha de baixo (ê, ã) nunca toca a de cima
          const ascResto = n > 1 ? Math.max(...med.slice(1).map((t) => t.actualBoundingBoxAscent)) : 0;
          const descAntes = n > 1 ? Math.max(...med.slice(0, -1).map((t) => t.actualBoundingBoxDescent)) : 0;
          const LH = rep > 1 ? 0.86 : Math.max(0.9, (ascResto + descAntes) / 100 + 0.07);
          const raiz = m.closest(".rv").getBoundingClientRect();
          // texto acima (zonas penduradas no topo) e texto abaixo (zonas sentadas na base)
          let fimTexto = raiz.top + G.mt, iniBase = raiz.top + G.H;
          m.closest(".rv").querySelectorAll(".rv-z").forEach((z) => {
            [...z.children].forEach((k) => {
              if (!k.offsetHeight) return;
              const rr = document.createRange(); rr.selectNodeContents(k);
              const qs = [...rr.getClientRects()].filter((q) => q.height > 1);
              if (!qs.length) return;
              if (z.classList.contains("rv-z-base") && lado === "alto") iniBase = Math.min(iniBase, Math.min(...qs.map((q) => q.top)));
              else fimTexto = Math.max(fimTexto, Math.max(...qs.map((q) => q.bottom)));
            });
          });
          const temClasse = m.nextElementSibling && m.nextElementSibling.classList.contains("rv-classe");
          const larg = G.W - G.ml + sobra;                                        // do eixo (90) até a borda direita + sobra
          const fW = 100 * larg / larg100;
          let f, topoTinta;
          if (rep > 1) {                                                          // repetição: largura manda, desce até sair da página
            f = Math.min(fW, max);
            topoTinta = fimTexto - raiz.top + 80;
          } else if (lado === "alto") {                                           // logo abaixo do título, sem encostar no que está na base
            const livre = (iniBase - raiz.top - 60) - (fimTexto - raiz.top + 54 + (temClasse ? 72 : 0));
            const desc100 = Math.max(...med.map((t) => t.actualBoundingBoxDescent));
            f = Math.min(fW, 100 * livre / (asc100 + desc100 + (n - 1) * LH * 100), max);
            topoTinta = fimTexto - raiz.top + 54 + (temClasse ? 72 : 0);
          } else {                                                                // base: sangra; altura visível = asc + (n-1)·LH − corte
            const livre = G.H - (fimTexto - raiz.top) - 72 - (temClasse ? 72 : 0);
            f = Math.min(fW, 100 * livre / (asc100 + (n - 1) * LH * 100 - corteAbs100), max);
            topoTinta = G.H + corteAbs100 * f / 100 - (n - 1) * LH * f - asc100 * f / 100;
          }
          ls.forEach((q) => { q.style.fontSize = f.toFixed(1) + "px"; q.style.lineHeight = (LH * f).toFixed(1) + "px"; });
          const asc = asc100 * f / 100;
          // onde fica a linha de base da 1ª linha dentro da caixa: marcador de altura zero
          const mk = document.createElement("i");
          mk.style.cssText = "display:inline-block;width:0;height:0;vertical-align:baseline";
          ls[0].appendChild(mk);
          const dBase = mk.getBoundingClientRect().top - m.getBoundingClientRect().top;
          mk.remove();
          m.style.top = (topoTinta + asc - dBase).toFixed(1) + "px";             // a tinta da 1ª linha começa em topoTinta
          m.style.left = (G.ml + esq100 * f / 100).toFixed(1) + "px";            // a tinta (não a caixa) começa no eixo
          const cl = m.nextElementSibling;
          if (cl && cl.classList.contains("rv-classe")) cl.style.top = (topoTinta - 60).toFixed(1) + "px";
        });
        alvo.querySelectorAll(".rv-gig").forEach((g) => {
          const ult = g.querySelector(".rv-g-ult");
          const max = parseFloat(getComputedStyle(g).getPropertyValue("--gmax")) || 330;
          const larg = parseFloat(getComputedStyle(g).getPropertyValue("--glarg")) || spanW(6);
          if (ult) SC.preencheLargura(ult, larg, max);
          const f = ult ? parseFloat(ult.style.fontSize) : 200;
          g.querySelectorAll(".rv-g:not(.rv-g-ult)").forEach((l) => { SC.preencheLargura(l, larg, f * 0.8); });
        });
      },
    };
  };

  // malha de conferência (super.py malha): colunas, linhas, linha de base e margens por cima do slide
  const C0 = () => (window.CARROSSEL && window.CARROSSEL.extra) || {};
  function malhaHtml() {
    let h = "";
    for (let c = 1; c <= 6; c++) h += `<i class="rv-mc" style="left:${colX(c)}px;width:${G.col}px"></i>`;
    for (let k = 1; k <= 6; k++) h += `<i class="rv-ml" style="top:${linhaY(k)}px;height:${G.row}px"></i>`;
    return `<div class="rv-malha">${h}<i class="rv-mb" style="top:${BASE}px"></i></div>`;
  }
})();
