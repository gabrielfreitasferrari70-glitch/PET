/* Cuidar e aprender: ajuda para escolher, uma frase do Fato ou Fake e a idade que segue para o Minha Saúde em Dia. */
(function () {
  'use strict';
  function el(tag, txt, cls) { var e = document.createElement(tag); e.textContent = txt; if (cls) { e.className = cls; } return e; }
  var caixa = document.getElementById('ca-escolher');
  if (caixa) {
    var titulo = document.getElementById('ca-pergunta'), CASOS = {
      'Para mim': ['O que você precisa?', [['Recebi um papel de encaminhamento', '/encaminhado/'], ['Quero doar sangue ou medula', '/doar/'], ['Ver minhas vacinas e exames', '/saude-em-dia/'], ['É outra coisa', '/comunidade/?tipo=duvida']]],
      'Para uma criança': ['O que aconteceu?', [['Fez o teste de visão na escola', '/acao/acuidade-visual/'], ['Quero ver as vacinas dela', '/saude-em-dia/'], ['É outra coisa', '/comunidade/?tipo=duvida']]],
      'Para uma escola ou um grupo': ['O que vocês querem?', [['Pedir uma ação do PET', '/leve-o-pet/'], ['Propor uma parceria', '/comunidade/?tipo=parceria']]]
    };
    var inicio = function (foco) {
      titulo.textContent = 'Para quem é a ajuda?'; caixa.textContent = '';
      Object.keys(CASOS).forEach(function (k) { var b = el('button', k); b.type = 'button'; b.addEventListener('click', function () { passo(k); }); caixa.append(b); });
      if (foco) { caixa.firstChild.focus({ preventScroll: true }); }
    };
    var passo = function (k) {
      titulo.textContent = CASOS[k][0]; caixa.textContent = '';
      CASOS[k][1].forEach(function (o) { var a = el('a', o[0]); a.href = o[1]; caixa.append(a); });
      var v = el('button', 'Voltar', 'ca-voltar'); v.type = 'button'; v.addEventListener('click', function () { inicio(true); }); caixa.append(v);
      caixa.firstChild.focus({ preventScroll: true });
    };
    inicio(false);
  }
  var jogo = document.getElementById('ca-jogo');
  if (jogo) {
    jogo.addEventListener('click', function (e) {
      var b = e.target.closest('[data-resposta]'); if (!b) { return; }
      var certo = b.getAttribute('data-resposta') === 'fake', txt = document.getElementById('ca-jogo-txt'), a = el('a', 'Jogar as dez frases', 'ca-botao');
      txt.textContent = (certo ? 'Isso mesmo, é fake. ' : 'É fake. ') + 'A vacina é feita com vírus inativados e fragmentados, que não conseguem provocar a doença. Fonte: Ministério da Saúde e Instituto Butantan.';
      a.href = '/fato-ou-fake/'; jogo.querySelector('.ca-par').replaceWith(a); a.focus({ preventScroll: true });
    });
  }
  var ir = document.getElementById('ca-idade-ir'), campo = document.getElementById('ca-idade');
  if (ir && campo) {
    var segue = function () { try { sessionStorage.setItem('pet-idade', campo.value); } catch (e) { /* sem armazenamento: a pessoa digita de novo */ } location.href = '/saude-em-dia/'; };
    ir.addEventListener('click', segue);
    campo.addEventListener('keydown', function (e) { if (e.key === 'Enter') { segue(); } });
  }
})();
