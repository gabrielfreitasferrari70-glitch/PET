// Seja um Petiano: trilha com uma etapa por vez, situacao pela data, projetos com guardados e calculadora de nota.
(function () {
  'use strict';
  var um = function (s, r) { return (r || document).querySelector(s); }, todos = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var el = function (tag, txt, cls) { var e = document.createElement(tag); if (txt) { e.textContent = txt; } if (cls) { e.className = cls; } return e; };
  var trilha = um('.tr-cena'); if (!trilha) { return; }
  var abas = todos('.tr-parada'), paineis = todos('.tr-painel'), rolo = um('[data-rolo]'), calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- Trilha ----------
  um('.tr-paradas').setAttribute('role', 'tablist');
  abas.forEach(function (a) { a.setAttribute('role', 'tab'); a.setAttribute('aria-controls', 'etapa-' + a.dataset.parada); });
  paineis.forEach(function (p) { p.setAttribute('role', 'tabpanel'); });
  function vai(id, foco) {
    abas.forEach(function (a, i) {
      var on = a.dataset.parada === id; a.setAttribute('aria-selected', String(on)); a.tabIndex = on ? 0 : -1;
      if (on) {
        trilha.dataset.em = i;
        rolo.scrollTo({ left: a.offsetLeft - (rolo.clientWidth - a.offsetWidth) / 2, behavior: calmo ? 'auto' : 'smooth' });
        if (foco) { a.focus({ preventScroll: true }); }
      }
    });
    paineis.forEach(function (p) { p.hidden = p.id !== 'etapa-' + id; });
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest('[data-parada]'); if (!a) { return; }
    e.preventDefault(); vai(a.dataset.parada, !a.classList.contains('tr-parada'));
    if (!a.classList.contains('tr-parada') && trilha.getBoundingClientRect().bottom < 90) { trilha.scrollIntoView({ block: 'start', behavior: calmo ? 'auto' : 'smooth' }); }
  });
  um('.tr-paradas').addEventListener('keydown', function (e) {
    var i = abas.indexOf(document.activeElement), n = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: abas.length - 1 }[e.key];
    if (i < 0 || n === undefined) { return; } e.preventDefault(); vai(abas[(n + abas.length) % abas.length].dataset.parada, true);
  });

  // ---------- Entre selecoes ou com edital aberto ----------
  function situacao(agora) {
    var atual = null, proxima = null;
    paineis.forEach(function (p) {
      var ini = Date.parse(p.dataset.inicio), fim = Date.parse(p.dataset.prazo || p.dataset.fim);
      if (agora >= ini && agora <= Date.parse(p.dataset.fim)) { if (!atual || agora <= fim) { atual = p; } } else if (agora < ini && !proxima) { proxima = p; }
    });
    var aberta = !!(atual || proxima), foco = atual || proxima, txt = um('[data-situacao]'), acao = um('[data-acao]');
    todos('[data-so-aberto]').forEach(function (x) { x.hidden = !aberta; });
    todos('[data-datas-titulo]').forEach(function (x) { x.textContent = aberta ? 'Datas desta etapa' : 'Como foi em 2026'; });
    paineis.forEach(function (p) { var q = um('[data-quando]', p), t = q.dataset.texto || (q.dataset.texto = q.textContent); q.textContent = aberta || p.id === 'etapa-estudar' ? t : 'Em 2026: ' + t.charAt(0).toLowerCase() + t.slice(1); });
    if (aberta) {
      var dia = function (t) { return Math.floor((t - 144e5) / 864e5); }, prazo = Date.parse(foco.dataset.prazo || ''), dias = dia(prazo) - dia(agora);
      txt.textContent = (atual ? 'Agora: ' : 'A seguir: ') + foco.dataset.nome.toLowerCase() + '.' + (dias > 1 ? ' Faltam ' + dias + ' dias.' : dias === 1 ? ' É amanhã.' : dias === 0 && agora <= prazo ? ' É hoje.' : '');
      acao.textContent = 'Ler o edital ↗'; acao.href = um('#etapa-inscricao .tr-botao').href; acao.target = '_blank'; acao.rel = 'noopener noreferrer';
    } else {
      txt.textContent = 'A seleção 2027.1 terminou. Dá para começar a se preparar para a próxima.';
      acao.textContent = 'Quem pode se inscrever'; acao.setAttribute('href', '#posso'); acao.removeAttribute('target');
    }
    trilha.classList.toggle('is-aberta', aberta);
    return foco ? foco.id.slice(6) : 'estudar';
  }
  var primeira = situacao(Date.now()), h = location.hash.slice(1);
  vai(h.indexOf('etapa-') === 0 && document.getElementById(h) ? h.slice(6) : primeira);
  window.petianoNaData = function (quando) { vai(situacao(quando)); };
  function abreHash() { var d = document.getElementById(location.hash.slice(1)); if (d && d.tagName === 'DETAILS') { d.open = true; } }
  abreHash(); addEventListener('hashchange', abreHash);

  // ---------- O que fica salvo neste aparelho ----------
  function le(chave) { try { var v = JSON.parse(localStorage.getItem(chave) || '[]'); return Array.isArray(v) ? v : []; } catch (e) { return []; } }
  function salva(chave, v) { try { localStorage.setItem(chave, JSON.stringify(v)); } catch (e) { /* sem armazenamento */ } }

  // ---------- Projetos: lista com a capa ao lado, filtro por interesse e guardados ----------
  var mural = um('[data-mural]'), palco = um('[data-palco]'), itens = todos('[data-mural] > li'), filtros = todos('[data-interesse]'), PJ = 'pet-selecao-projetos', guardados = le(PJ), atualLi = null, filtro = '';
  var nomeDe = function (li) { return um('strong', li).textContent; }, chaveDe = function (li) { return um('[data-guarda]', li).dataset.guarda; };
  function rotulo(b, on, nome) { b.textContent = on ? 'Guardado ✓' : 'Guardar'; b.setAttribute('aria-pressed', String(on)); b.setAttribute('aria-label', (on ? 'Guardado: ' : 'Guardar ') + nome); }
  function mostra(li) {
    if (!li || li === atualLi) { return; } atualLi = li;
    itens.forEach(function (x) { x.classList.toggle('is-on', x === li); });
    var a = um('a', li), img = um('img', li).cloneNode(), ps = um('.tr-passos', li), bts = el('div', '', 'tr-botoes'), ver = el('a', 'Conhecer o projeto', 'tr-botao tr-claro'), g = el('button', '', 'tr-botao tr-linha');
    img.loading = 'eager'; ver.href = a.getAttribute('href'); g.type = 'button'; g.dataset.guarda = chaveDe(li); rotulo(g, guardados.indexOf(chaveDe(li)) >= 0, nomeDe(li)); bts.append(ver, g);
    palco.textContent = ''; palco.append(img, el('h3', nomeDe(li)), el('p', um('span', a).textContent), bts);
    if (ps) { ps = ps.cloneNode(true); ps.hidden = false; palco.append(el('h4', 'Como acontece'), ps); }
  }
  function filtra(qual) {
    if (qual === 'guardados' && !guardados.length) { qual = ''; } filtro = qual;
    filtros.forEach(function (x) { x.setAttribute('aria-pressed', String(x.dataset.interesse === qual)); });
    itens.forEach(function (li) { li.hidden = !!qual && (qual === 'guardados' ? guardados.indexOf(chaveDe(li)) < 0 : li.dataset.grupo !== qual); });
  }
  function pintaGuardados() {
    var nomes = [];
    itens.forEach(function (li) { var on = guardados.indexOf(chaveDe(li)) >= 0; li.classList.toggle('is-guardado', on); if (on) { nomes.push(nomeDe(li)); } });
    todos('[data-guarda]').forEach(function (b) { rotulo(b, guardados.indexOf(b.dataset.guarda) >= 0, nomeDe(itens.filter(function (li) { return chaveDe(li) === b.dataset.guarda; })[0])); });
    um('[data-quantos]').textContent = nomes.length; um('[data-interesse="guardados"]').hidden = !nomes.length;
    var l = um('[data-lembra]'); l.hidden = !nomes.length; l.textContent = 'Projetos que você guardou: ' + nomes.join(', ') + '.';
    if (filtro === 'guardados') { filtra('guardados'); if (atualLi.hidden) { mostra(um('[data-mural] > li:not([hidden])')); } }
  }
  mostra(itens[0]); pintaGuardados();
  mural.addEventListener('pointerover', function (e) { if (e.pointerType === 'mouse') { mostra(e.target.closest('[data-mural] > li')); } });
  mural.addEventListener('focusin', function (e) { mostra(e.target.closest('[data-mural] > li')); });
  um('.tr-vitrine').addEventListener('click', function (e) {
    var b = e.target.closest('[data-guarda]'); if (!b) { return; }
    var i = guardados.indexOf(b.dataset.guarda); if (i < 0) { guardados.push(b.dataset.guarda); } else { guardados.splice(i, 1); }
    salva(PJ, guardados); pintaGuardados();
  });
  filtros.forEach(function (b) { b.addEventListener('click', function () { filtra(b.dataset.interesse); mural.scrollLeft = 0; mostra(um('[data-mural] > li:not([hidden])')); }); });

  // ---------- Nota: (prova x 2 + projeto x 3 + entrevista x 5) / 10 ----------
  var calc = um('[data-calc]'), PESO = { e1: 2, e2: 3, e3: 5 }, br = function (n, c) { return n.toFixed(c).replace('.', ','); };
  function conta() {
    var v = {}, p = {}, soma = 0;
    Object.keys(PESO).forEach(function (k) { v[k] = Number(calc.elements[k].value); p[k] = v[k] * PESO[k] / 10; soma += p[k]; um('[data-v="' + k + '"]').textContent = br(v[k], 1); um('[data-b="' + k + '"]').style.width = p[k] * 10 + '%'; });
    um('[data-nota]').textContent = br(soma, 2);
    um('[data-conta]').textContent = 'Prova ' + br(p.e1, 2) + ' + projeto ' + br(p.e2, 2) + ' + entrevista ' + br(p.e3, 2);
    um('[data-aviso]').textContent = v.e1 < 7 ? 'Abaixo de 7 na prova, a pessoa não segue para a próxima etapa.' : v.e2 === 0 || v.e3 === 0 ? 'Nota zero no projeto ou na entrevista desclassifica.' : 'A classificação depende das notas dos outros candidatos.';
  }
  calc.addEventListener('input', conta); calc.addEventListener('submit', function (e) { e.preventDefault(); }); conta();
})();
