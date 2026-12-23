/* Celular: recolhe os trechos mais longos e poe um botao para abrir. Abre sozinho se o link apontar para dentro ou se o foco entrar. */
(function () {
  'use strict';
  if (!window.matchMedia || !matchMedia('(max-width: 760px)').matches) { return; }
  var LISTA = [['#saiba', 'Ler tudo', 460], ['.pj-fontes', 'Ver todas as fontes', 220], ['.tl-rolagem', 'Ver a tabela inteira', 340], ['.dr-novas', 'Ver todas as mudanças', 380], ['#medula', 'Ler sobre a medula', 480], ['[aria-labelledby="dr-fontes"], [aria-labelledby="en-fontes"]', 'Ver todas as fontes', 260]];
  function abre(e, foco) {
    var b = e.nextElementSibling; e.classList.remove('cel-fecha'); e.style.removeProperty('--cel-alt');
    if (b && b.className === 'cel-mais') { b.remove(); }
    if (foco) { e.tabIndex = -1; e.focus({ preventScroll: true }); }
  }
  LISTA.forEach(function (l) {
    [].forEach.call(document.querySelectorAll(l[0]), function (e) {
      if (e.scrollHeight < l[2] + 200) { return; }
      var b = document.createElement('button'); b.type = 'button'; b.className = 'cel-mais'; b.textContent = l[1];
      e.classList.add('cel-fecha'); e.style.setProperty('--cel-alt', l[2] + 'px'); e.after(b);
      b.addEventListener('click', function () { abre(e, true); });
      e.addEventListener('focusin', function (ev) {
        if (!e.classList.contains('cel-fecha') || ev.target === e) { return; }
        e.scrollTop = 0;
        if (ev.target.getBoundingClientRect().bottom > e.getBoundingClientRect().bottom - 40) { abre(e); ev.target.scrollIntoView({ block: 'nearest' }); }
      });
    });
  });
  function alvo() {
    var d = null; try { d = location.hash.length > 1 && document.getElementById(decodeURIComponent(location.hash.slice(1))); } catch (x) { return; }
    var e = d && d.closest('.cel-fecha'); if (e) { abre(e); d.scrollIntoView(); }
  }
  alvo(); addEventListener('hashchange', alvo);
})();
