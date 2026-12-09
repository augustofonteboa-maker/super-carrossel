// super-carrossel · look estudio-cor · usa o motor de composição revista (motor/revista.js, carregado depois deste arquivo)
Carrossel.registra("estudio-cor", {
  desenha: (s, a) => SC.revista("estudio-cor").desenha(s, a),
  depoisDasFontes: (alvo, a) => SC.revista("estudio-cor").depoisDasFontes(alvo, a),
});
