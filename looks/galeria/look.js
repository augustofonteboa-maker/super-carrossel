// super-carrossel · look galeria · usa o motor de composição revista (motor/revista.js, carregado depois deste arquivo)
Carrossel.registra("galeria", {
  desenha: (s, a) => SC.revista("galeria").desenha(s, a),
  depoisDasFontes: (alvo, a) => SC.revista("galeria").depoisDasFontes(alvo, a),
});
