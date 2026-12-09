// super-carrossel · look noturno · usa o motor de composição revista (motor/revista.js, carregado depois deste arquivo)
Carrossel.registra("noturno", {
  desenha: (s, a) => SC.revista("noturno").desenha(s, a),
  depoisDasFontes: (alvo, a) => SC.revista("noturno").depoisDasFontes(alvo, a),
});
