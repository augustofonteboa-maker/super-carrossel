// super-carrossel · look cinema · usa o motor de composição revista (motor/revista.js)
Carrossel.registra("cinema", {
  desenha: (s, a) => SC.revista("cinema").desenha(s, a),
  depoisDasFontes: (alvo, a) => SC.revista("cinema").depoisDasFontes(alvo, a),
});
