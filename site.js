/* Gerado por ferramentas/unir-arquivos.py. Nao edite aqui. */
(()=>{'use strict';const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],norm=s=>String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
function read(k){try{const x=JSON.parse(localStorage.getItem(k)||'[]');return new Set(Array.isArray(x)?x:[])}catch{return new Set()}}function persist(k,v){try{localStorage.setItem(k,JSON.stringify([...v]))}catch{}}let done=read('pet-conecta-aprendizado');
// Anos calculados: o HTML traz o valor de 2026 como reserva, e um relogio atrasado nunca o reduz.
const anoAtual=Math.max(new Date().getFullYear(),2026),anosPet=anoAtual-2010;
function porExtenso(n){const un=['','um','dois','três','quatro','cinco','seis','sete','oito','nove'],esp=['dez','onze','doze','treze','quatorze','quinze','dezesseis','dezessete','dezoito','dezenove'],dez=['','','vinte','trinta','quarenta','cinquenta','sessenta','setenta','oitenta','noventa'];const t=n<20?esp[n-10]:dez[Math.floor(n/10)]+(n%10?' e '+un[n%10]:'');return t[0].toUpperCase()+t.slice(1)}
$$('[data-ano-atual]').forEach(n=>{n.textContent=anoAtual});$$('[data-ano-intervalo]').forEach(n=>{n.textContent='2010–'+anoAtual});if(anosPet<100)$$('[data-anos-pet]').forEach(n=>{n.textContent=porExtenso(anosPet)});
// Preserve deep links shared from the previous single-page portal.
function legacy(){if(location.pathname!=='/')return;let h;try{h=decodeURIComponent(location.hash.slice(1))}catch{return;}let target='';if(h.startsWith('projeto='))target='/projetos/'+encodeURIComponent(h.slice(8))+'/';else if(h.startsWith('aprender='))target='/aprender/'+encodeURIComponent(h.slice(9))+'/';else if(h.startsWith('colecao='))target='/colecoes/'+encodeURIComponent(h.slice(8))+'/';else if(h.startsWith('balanco='))target='/publicacoes/balanco-'+encodeURIComponent(h.slice(8))+'/';else target={projetos:'/projetos/',agenda:'/agenda/',acoes:'/agenda/#arquivo',aprender:'/cuidar-e-aprender/aprender/','learning-library':'/cuidar-e-aprender/aprender/',jornal:'/publicacoes/',balanco:'/publicacoes/',impacto:'/agenda/#arquivo',participe:'/participar/',ingresso:'/participar/#ingresso',form:'/participar/#contato'}[h]||'';if(target)location.replace(target)}legacy();window.addEventListener('hashchange',legacy);
const menu=$('#menu-open'),menuNav=$('#mobile-menu');let yMenu=0;
function fechaMenu(foco){if(!menu||!menuNav||menuNav.hidden)return;menu.setAttribute('aria-expanded','false');menuNav.hidden=true;if(foco)menu.focus()}
menu?.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));menuNav.hidden=!open;yMenu=scrollY});
// Menu movel fecha ao tocar fora, ao escolher um item, ao rolar a pagina e ao virar tela larga.
document.addEventListener('click',e=>{if(menuNav&&!menuNav.hidden&&!menuNav.contains(e.target)&&!menu.contains(e.target))fechaMenu()});
menuNav?.addEventListener('click',e=>{if(e.target.closest('a,[data-abrir-leitura]'))fechaMenu()},true);
addEventListener('scroll',()=>{if(menuNav&&!menuNav.hidden&&Math.abs(scrollY-yMenu)>80)fechaMenu()},{passive:true});
matchMedia('(min-width:1001px)').addEventListener?.('change',e=>{if(e.matches)fechaMenu()});
document.addEventListener('keydown',e=>{if(e.key==='Escape'){fechaMenu(true);$('#reading-panel').hidden=true;$('#reading-open').setAttribute('aria-expanded','false')}});
// Altura real do cabecalho fixo em --cab-h (e da barra "Nesta pagina" em --pjnav-h): barras presas e ancoras ficam abaixo dele, nunca atras.
{const raiz=document.documentElement,barra=$('.header-inner'),pj=$('.pj-nav');if(barra){const mede=()=>{raiz.style.setProperty('--cab-h',Math.round(barra.getBoundingClientRect().height)+'px');raiz.style.setProperty('--pjnav-h',pj&&getComputedStyle(pj).position==='sticky'?Math.round(pj.getBoundingClientRect().height)+'px':'0px')};mede();if('ResizeObserver'in window){const ro=new ResizeObserver(mede);ro.observe(barra);if(pj)ro.observe(pj)}addEventListener('resize',mede,{passive:true})}}
// Dados sempre atuais: quando o celular traz a pagina de volta depois de 2 min fora (aba antiga, app reaberto, botao voltar), ela recarrega. Nao recarrega se houver algo digitado ou uma janela aberta.
{let fora=0;const editando=()=>$$('input,textarea,select').some(c=>c.type==='search'||c.id==='global-search'||c.id==='catalog-search'?false:c.tagName==='SELECT'?c.selectedIndex!==Math.max(0,[...c.options].findIndex(o=>o.defaultSelected)):['checkbox','radio'].includes(c.type)?c.checked!==c.defaultChecked:c.value!==c.defaultValue)||!!$('dialog[open]');
const marca=()=>{fora=Date.now()},volta=()=>{if(fora&&Date.now()-fora>=120000&&!editando())location.reload();else fora=0};
addEventListener('pagehide',marca);document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='hidden')marca();else volta()});addEventListener('pageshow',e=>{if(e.persisted)volta()})}
const toast=t=>{const n=$('#toast');n.textContent=t;n.hidden=false;clearTimeout(toast.timer);toast.timer=setTimeout(()=>n.hidden=true,4000)};
// Painel de leitura: tamanho e tema, guardados neste navegador.
const painel=$('#reading-panel'),abrir=$('#reading-open'),corMeta=$('meta[name="theme-color"]'),corBase=corMeta?.content,COR_TEMA={dark:'#0d1715',sepia:'#f4ecdb'},PADRAO={theme:'paper',size:'md'};let leitura={},medidos=[];
function salvaLeitura(){try{localStorage.setItem('pet-reading-plus',JSON.stringify(leitura))}catch{}}
try{const g=JSON.parse(localStorage.getItem('pet-reading-plus')||'{}');if(['paper','sepia','dark'].includes(g?.theme))leitura.theme=g.theme;if(['sm','md','lg'].includes(g?.size))leitura.size=g.size;const velho=JSON.parse(localStorage.getItem('pet-conecta-leitura')||localStorage.getItem('pet-reading')||'{}');if(velho?.large&&!leitura.size){leitura.size='lg';salvaLeitura()}localStorage.removeItem('pet-conecta-leitura');localStorage.removeItem('pet-reading')}catch{}
// O CSS usa medidas em px, entao o tamanho e aplicado sobre o valor calculado de cada texto.
function escala(){medidos.forEach(m=>m.node.style.fontSize=m.original);medidos=[];const r=leitura.size==='sm'?.9375:leitura.size==='lg'?1.125:1;if(r===1)return;const lista=[...document.querySelectorAll('main :is(h1,h2,h3,h4,p,li,dt,dd,figcaption,label),main .pet-number :is(strong,span,small,em)')].map(node=>({node,original:node.style.fontSize,size:parseFloat(getComputedStyle(node).fontSize)}));lista.forEach(m=>m.node.style.fontSize=m.size*r+'px');medidos=lista}
// Sem escolha guardada, o tema e o claro.
function temaAtual(){return leitura.theme||PADRAO.theme}
function aplicaLeitura(){for(const k of Object.keys(PADRAO)){const v=leitura[k]||PADRAO[k],atual=k==='theme'?temaAtual():v;if(atual==='paper'||atual===PADRAO[k])document.documentElement.removeAttribute('data-reading-'+k);else document.documentElement.setAttribute('data-reading-'+k,atual);painel.querySelectorAll(`[data-rp="${k}"]`).forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.value===v)))}if(corMeta)corMeta.content=COR_TEMA[temaAtual()]||corBase;escala()}
aplicaLeitura();
// Impressao sempre em fundo claro, qualquer que seja o tema da tela.
window.addEventListener('beforeprint',()=>document.documentElement.removeAttribute('data-reading-theme'));
window.addEventListener('afterprint',aplicaLeitura);
abrir.addEventListener('click',e=>{const fechado=!painel.hidden;painel.hidden=fechado;abrir.setAttribute('aria-expanded',String(!fechado));if(!fechado&&e.detail===0)painel.querySelector('[data-rp]').focus()});
painel.addEventListener('click',e=>{const b=e.target.closest('[data-rp]');if(!b)return;leitura[b.dataset.rp]=b.dataset.value;salvaLeitura();aplicaLeitura()});
$('#reading-reset').addEventListener('click',()=>{leitura={};salvaLeitura();aplicaLeitura()});
document.addEventListener('click',e=>{if(!painel.hidden&&!painel.contains(e.target)&&!abrir.contains(e.target)){painel.hidden=true;abrir.setAttribute('aria-expanded','false')}});
painel.addEventListener('keydown',e=>{if(e.key==='Escape')abrir.focus()});
let quadroEscala;window.addEventListener('resize',()=>{cancelAnimationFrame(quadroEscala);quadroEscala=requestAnimationFrame(escala)});
function paintDone(){$$('[data-complete]').forEach(b=>{const yes=done.has(b.dataset.complete);b.setAttribute('aria-pressed',String(yes));b.textContent=yes?'Concluído ✓ · desmarcar':'Marcar como concluído ✓'});$$('[data-completed]').forEach(n=>n.textContent=done.has(n.dataset.completed)?'✓ Concluído neste navegador':'');}paintDone();$$('[data-complete]').forEach(b=>b.addEventListener('click',()=>{const id=b.dataset.complete;done.has(id)?done.delete(id):done.add(id);persist('pet-conecta-aprendizado',done);paintDone()}));
async function copy(text){try{await navigator.clipboard.writeText(text);toast('Link copiado.')}catch{toast('Copie o endereço na barra do navegador.')}}$$('.share').forEach(b=>b.addEventListener('click',()=>copy(location.href)));
const catalog=$('[data-catalog]'),cards=catalog?[...$('#catalog-grid').children]:[];
function filterCatalog(){if(!catalog)return;const term=norm($('#catalog-search').value.trim()),filters={theme:$('#theme-filter')?.value||'',period:$('#period-filter')?.value||''};let count=0;cards.forEach(c=>{let yes=(!term||norm(c.dataset.search).includes(term));for(const [key,v]of Object.entries(filters))if(v&&c.dataset[key]!==v)yes=false;c.hidden=!yes;if(yes)count++});$('#catalog-empty').hidden=count!==0;$('#catalog-count').textContent=count+' '+(catalog.dataset.catalog==='projects'?(count===1?'projeto encontrado':'projetos encontrados'):(count===1?'conteúdo encontrado':'conteúdos encontrados'));const q=new URLSearchParams();if(term)q.set('busca',$('#catalog-search').value);for(const [k,v]of Object.entries(filters))if(v)q.set(k,v);history.replaceState(null,'',location.pathname+(q.size?'?'+q.toString():'')+location.hash)}
if(catalog){let query=new URLSearchParams(location.search);$('#catalog-search').value=query.get('busca')||'';for(const[k,id]of Object.entries({theme:'theme-filter',period:'period-filter'}))if($('#'+id))$('#'+id).value=query.get(k)||'';catalog.querySelectorAll('input,select').forEach(x=>x.addEventListener('input',filterCatalog));$('#filter-toggle').addEventListener('click',()=>{let n=$('#catalog-filters');n.hidden=!n.hidden;$('#filter-toggle').setAttribute('aria-expanded',String(!n.hidden))});$('#reset-filters').addEventListener('click',()=>{catalog.querySelectorAll('input,select').forEach(x=>x.value='');filterCatalog()});if([...query.keys()].some(k=>['theme','period'].includes(k))){$('#catalog-filters').hidden=false;$('#filter-toggle').setAttribute('aria-expanded','true')}filterCatalog()}
const dialog=$('#search-dialog'),search=$('#global-search');let index=null;let searchPromise=null;
async function loadSearch(){if(index)return index;if(!searchPromise)searchPromise=fetch('/search-index.json').then(r=>{if(!r.ok)throw Error();return r.json()}).then(d=>index=d).catch(()=>{searchPromise=null;throw Error()});return searchPromise}
async function searchResults(){const n=$('#search-results');try{const data=await loadSearch(),termos=norm(search.value.trim()).split(/\s+/).filter(Boolean),items=termos.length?data.filter(x=>{const t=norm(x.title+' '+x.text);return termos.every(p=>t.includes(p))}):data.slice(0,6);n.replaceChildren();if(!items.length){const p=document.createElement('p');p.textContent='Nenhum resultado. Tente outro termo.';n.append(p)}for(const x of items){let url;try{url=new URL(x.url,location.origin)}catch{continue}if(url.origin!==location.origin||!['https:','http:'].includes(url.protocol))continue;const a=document.createElement('a');a.href=url.href;const kind=document.createElement('span');kind.className='meta';kind.textContent=x.kind;const title=document.createElement('h3');title.textContent=x.title+' →';a.append(kind,title);n.append(a)}}catch{n.textContent='A busca não carregou. Acesse Projetos ou Aprender pelo menu.'}}
$('#search-open').addEventListener('click',()=>{dialog.showModal();search.focus();searchResults()});$('#search-close').addEventListener('click',()=>dialog.close());dialog.addEventListener('click',e=>{if(e.target===dialog){const r=dialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dialog.close()}});search.addEventListener('input',searchResults);document.addEventListener('keydown',e=>{if(e.key==='/'&&!/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)&&!dialog.open){e.preventDefault();dialog.showModal();search.focus();searchResults()}});
$$('.quiz').forEach(q=>q.querySelectorAll('[data-answer]').forEach(b=>b.addEventListener('click',()=>{q.querySelectorAll('[data-answer]').forEach(x=>{delete x.dataset.state;x.setAttribute('aria-pressed','false')});const correct=b.dataset.answer===q.dataset.correct;b.dataset.state=correct?'correct':'retry';b.setAttribute('aria-pressed','true');q.querySelector('.quiz-feedback').textContent=(correct?'Isso mesmo. ':'Vamos rever. ')+q.dataset.explanation})));
// Atalhos para filtrar projetos por tema e periodo.
{const lista=$('[data-catalog="projects"]'),projetos=lista?[...lista.querySelectorAll('.project-card')]:[],tema=$('#theme-filter'),periodo=$('#period-filter');if(projetos.length&&tema&&periodo){const dock=document.createElement('div');dock.className='theme-dock';dock.setAttribute('role','group');dock.setAttribute('aria-label','Atalhos para filtrar projetos');const opcoes=[['Todos','','',projetos.length]];for(const sel of[periodo,tema])for(const o of sel.options){if(!o.value)continue;const tipo=sel===periodo?'period':'theme',total=projetos.filter(c=>c.dataset[tipo]===o.value).length;if(total)opcoes.push([o.value==='2026'?'Em 2026':o.value==='historico'?'Histórico':o.textContent,tipo,o.value,total])}
const marca=()=>dock.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.kind==='theme'?tema.value===b.dataset.value:b.dataset.kind==='period'?periodo.value===b.dataset.value:!tema.value&&!periodo.value)));
for(const[nome,tipo,valor,total]of opcoes){const b=document.createElement('button');b.type='button';b.dataset.kind=tipo;b.dataset.value=valor;b.setAttribute('aria-controls','catalog-grid');b.append(nome+' ');const c=document.createElement('span');c.className='count';c.textContent=total;c.setAttribute('aria-hidden','true');b.append(c);b.addEventListener('click',()=>{if(!tipo)$('#reset-filters').click();else{const sel=tipo==='theme'?tema:periodo;sel.value=sel.value===valor?'':valor;sel.dispatchEvent(new Event('input',{bubbles:true}))}marca()});dock.append(b)}
lista.insertBefore(dock,$('#catalog-grid'));lista.addEventListener('input',marca);$('#reset-filters').addEventListener('click',marca);marca()}}
// O botao do menu movel abre o mesmo painel de leitura do cabecalho.
$('[data-abrir-leitura]')?.addEventListener('click',e=>{e.stopPropagation();$('#reading-open').click()});
// O botao flutuante some quando o rodape ou um bloco de contato aparece na tela.
const fala=$('.fale-flutuante');if(fala&&'IntersectionObserver'in window){const vis=new Set(),io=new IntersectionObserver(es=>{es.forEach(e=>e.isIntersecting?vis.add(e.target):vis.delete(e.target));fala.classList.toggle('is-oculto',vis.size>0)});$$('footer, .hm-fale, #contato').forEach(n=>io.observe(n))}
// Restore the catalog scroll position when returning from a detail page.
if(catalog){const key='pet-scroll:'+location.pathname;try{if(performance.getEntriesByType('navigation')[0]?.type==='back_forward'){const y=Number(sessionStorage.getItem(key)||0);requestAnimationFrame(()=>scrollTo(0,y))}window.addEventListener('pagehide',()=>sessionStorage.setItem(key,String(scrollY)))}catch{}}
})();;
/* Conteúdo externo é carregado somente por escolha explícita, sem consentimento persistente. */
(() => {
  'use strict';
  // Devolve o foco ao controle de busca quando o diálogo é fechado.
  const searchDialog = document.getElementById('search-dialog');
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && searchDialog?.open) {
      event.preventDefault();
      searchDialog.close();
    }
  }, true);
  searchDialog?.addEventListener('close', () => {
    document.getElementById('search-open')?.focus();
  });
  document.querySelectorAll('iframe[data-privacy-src]').forEach(frame => {
    const placeholder = frame.previousElementSibling;
    const button = placeholder?.querySelector('[data-load-embed]');
    if (!button) return;
    const hide = document.createElement('button');
    hide.type = 'button';
    hide.className = 'text-link privacy-hide-embed';
    hide.textContent = 'Ocultar publicação e interromper a conexão';
    hide.hidden = true;
    frame.after(hide);
    button.addEventListener('click', () => {
      let url;
      try { url = new URL(frame.dataset.privacySrc); } catch { return; }
      if (url.origin !== 'https://www.instagram.com' || !/^\/p\/[A-Za-z0-9_-]+\/embed\/$/.test(url.pathname)) return;
      frame.src = url.href;
      frame.hidden = false;
      placeholder.hidden = true;
      hide.hidden = false;
      hide.focus();
    });
    hide.addEventListener('click', () => {
      frame.removeAttribute('src');
      frame.hidden = true;
      placeholder.hidden = false;
      hide.hidden = true;
      button.focus();
    });
  });

  const clear = document.querySelector('[data-clear-local]');
  const feedback = document.getElementById('privacy-storage-status');
  if (feedback && location.hash === '#preferencias-redefinidas') feedback.textContent = 'Favoritos, progresso e preferências foram redefinidos neste navegador. As preferências padrão podem ser gravadas novamente.';
  clear?.addEventListener('click', () => {
    try {
      ['pet-conecta-salvos','pet-conecta-aprendizado','pet-conecta-leitura','pet-reading','pet-reading-plus'].forEach(key => localStorage.removeItem(key));
      Object.keys(sessionStorage).filter(key => key.startsWith('pet-scroll:')).forEach(key => sessionStorage.removeItem(key));
      location.hash = 'preferencias-redefinidas';
      location.reload();
    } catch {
      feedback.textContent = 'O navegador não permitiu redefinir os dados. Use as configurações do navegador para limpar os dados deste site.';
    }
  });
})();;
/* Registro anônimo de uso, para gestão e pesquisa (coleta v2).
   Não guarda IP, nome nem identificador que acompanhe a pessoa entre visitas. Cada registro leva o tipo do evento,
   a página e dados gerais do aparelho. A "sessao" é um código aleatório que vale só para a aba aberta.
   Abrir qualquer página com ?nao-contar=1 tira este aparelho do registro (?nao-contar=0 devolve). */
(() => {
  'use strict';
  const BASE = 'https://eupkdyhngmrsbvmaondp.supabase.co';
  const KEY = 'sb_publishable_XogjNPP1iiEFFF9SlCHdOQ_2taX94S9';
  const FORA = 'pet-nao-contar';
  const DIA = 'pet-visita-dia';
  const JA = 'pet-visita-primeira';
  const ler = k => { try { return localStorage.getItem(k); } catch { return null; } };
  const gravar = (k, v) => { try { v === null ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch { /* sem armazenamento */ } };
  const lerS = k => { try { return sessionStorage.getItem(k); } catch { return null; } };
  const gravarS = (k, v) => { try { sessionStorage.setItem(k, v); } catch { /* sem armazenamento */ } };
  let params = null;
  try { params = new URLSearchParams(location.search); } catch { /* endereço sem parâmetros */ }

  const avisar = texto => {
    const a = document.createElement('p');
    a.className = 'medir-aviso';
    a.setAttribute('role', 'status');
    a.textContent = texto;
    document.body.appendChild(a);
    setTimeout(() => a.remove(), 6000);
  };
  if (params?.has('nao-contar')) {
    const desligar = params.get('nao-contar') !== '0';
    gravar(FORA, desligar ? '1' : null);
    const dizer = () => avisar(desligar ? 'Este aparelho não entra mais na contagem de visitas.' : 'Este aparelho voltou a entrar na contagem de visitas.');
    if (document.body) dizer(); else document.addEventListener('DOMContentLoaded', dizer);
  }

  // Robôs, buscadores e pré-visualizadores de link não entram no registro.
  const robo = /bot|crawl|spider|slurp|preview|facebookexternalhit|headless|lighthouse|pagespeed/i.test(navigator.userAgent || '');
  const ativo = () => location.hostname === 'pet-conecta.vercel.app' && !navigator.webdriver && !robo && ler(FORA) !== '1';
  const pagina = location.pathname.toLowerCase();
  if (!/^\/[a-z0-9/_-]*$/.test(pagina)) return;

  const origem = () => {
    const de = (params?.get('de') || params?.get('utm_source') || '').toLowerCase();
    if (['instagram', 'whatsapp', 'youtube'].includes(de)) return de;
    if (!document.referrer) return 'direto';
    let h = '';
    try { h = new URL(document.referrer).hostname; } catch { return 'outro'; }
    if (h === location.hostname) return 'interno';
    if (/(^|\.)instagram\.com$/.test(h)) return 'instagram';
    if (/(^|\.)(whatsapp\.com|wa\.me)$/.test(h)) return 'whatsapp';
    if (/(^|\.)(youtube\.com|youtu\.be)$/.test(h)) return 'youtube';
    if (/(^|\.)(google\.[a-z.]+|bing\.com|duckduckgo\.com|yahoo\.com)$/.test(h)) return 'busca';
    return 'outro';
  };
  const ua = navigator.userAgent || '';
  const so = /android/i.test(ua) ? 'android' : /iphone|ipad|ipod/i.test(ua) ? 'ios' : /windows/i.test(ua) ? 'windows' : /mac os x/i.test(ua) ? 'mac' : /linux/i.test(ua) ? 'linux' : 'outro';
  const nav = /instagram/i.test(ua) ? 'instagram' : /samsungbrowser/i.test(ua) ? 'samsung' : /edg\//i.test(ua) ? 'edge' : /opr\//i.test(ua) ? 'opera' : /firefox|fxios/i.test(ua) ? 'firefox' : /chrome|crios/i.test(ua) ? 'chrome' : /safari/i.test(ua) ? 'safari' : 'outro';
  const largura = Math.max(document.documentElement.clientWidth || 0, window.innerWidth || 0);
  const idioma = (navigator.language || '').toLowerCase().match(/^[a-z]{2}(-[a-z]{2})?/)?.[0] || null;
  let tema = 'paper';
  try { const g = JSON.parse(ler('pet-reading-plus') || '{}'); if (['paper', 'sepia', 'dark'].includes(g?.theme)) tema = g.theme; } catch { /* preferência ilegível */ }
  let sessao = lerS('pet-sessao');
  if (!/^[a-z0-9]{6,16}$/.test(sessao || '')) { sessao = Math.random().toString(36).slice(2, 12).padEnd(8, '0'); gravarS('pet-sessao', sessao); }
  let ref = null;
  try { const r = new URL(document.referrer); if (r.hostname === location.hostname && /^\/[a-z0-9/_-]{0,79}$/.test(r.pathname.toLowerCase())) ref = r.pathname.toLowerCase(); } catch { /* sem referência */ }
  // Campanha: código opcional no link (?c=stories-vacina), lembrado enquanto a aba estiver aberta.
  let campanha = (params?.get('c') || '').toLowerCase();
  if (/^[a-z0-9-]{1,30}$/.test(campanha)) gravarS('pet-campanha', campanha); else campanha = lerS('pet-campanha') || undefined;
  const comum = { campanha, pagina, origem: origem(), aparelho: largura <= 760 ? 'celular' : 'computador', sessao, so, nav, tela: largura <= 760 ? 'p' : largura <= 1200 ? 'm' : 'g', idioma, tema };

  // Envia pelo próprio endereço do site (/m), que bloqueadores não barram; se não funcionar, vai direto ao banco.
  // Só troca para o envio direto se o endereço /m responder com erro; a escolha vale para a página, não para a visita inteira.
  let via = 'p';
  const direto = corpo => fetch(BASE + '/rest/v1/rpc/pet_registrar', { method: 'POST', keepalive: true, headers: { apikey: KEY, 'Content-Type': 'application/json' }, body: JSON.stringify({ e: { ...corpo, via: 'd' } }) }).catch(() => {});
  const enviar = corpo => {
    try {
      if (via === 'd') { direto(corpo); return; }
      fetch('/m', { method: 'POST', keepalive: true, headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ e: { ...corpo, via: 'p' } }) })
        .then(r => { if (!r.ok) { via = 'd'; direto(corpo); } })
        .catch(() => { direto(corpo); }); // falha passageira (aba fechando, rede): tenta direto só desta vez
    } catch { /* o registro nunca atrapalha a página */ }
  };
  const inteiro = v => Number.isInteger(v) && v >= 0 ? v : undefined;
  const medir = (tipo, extra) => {
    if (!ativo()) return;
    const x = extra || {};
    enviar({ ...comum, tipo, ref,
      novo: x.novo === true || undefined, primeiro: x.primeiro === true || undefined, retorno: inteiro(x.retorno),
      n: inteiro(x.n), ok: typeof x.ok === 'boolean' ? x.ok : undefined, valor: inteiro(x.valor),
      dur: inteiro(x.dur), rolagem: inteiro(x.rolagem), tentativa: inteiro(x.tentativa), posicao: inteiro(x.posicao),
      alvo: typeof x.alvo === 'string' ? x.alvo.toLowerCase().replace(/[^a-z0-9:/._-]/g, '').slice(0, 60) || undefined : undefined,
      faixa: x.faixa, sexo: x.sexo, gestante: typeof x.gestante === 'boolean' ? x.gestante : undefined });
  };
  window.petMedir = medir;
  // Conta quantas vezes algo aconteceu nesta aba (1ª partida, 2ª lista…), para separar a primeira tentativa das repetições.
  window.petVez = chave => { const k = 'pet-vez-' + chave; const v = (Number(lerS(k)) || 0) + 1; gravarS(k, String(v)); return v; };
  // Pergunta de um toque no fim das ferramentas: "Isso foi útil?"
  window.petAvaliar = (onde, alvo) => {
    if (!onde) return;
    const caixa = document.createElement('div'); caixa.className = 'medir-util';
    const p = document.createElement('p'); p.textContent = 'Isso foi útil para você?';
    const sim = document.createElement('button'); sim.type = 'button'; sim.textContent = 'Sim';
    const nao = document.createElement('button'); nao.type = 'button'; nao.textContent = 'Não';
    const responder = ok => () => { medir('avaliacao', { alvo, ok }); p.textContent = 'Obrigado pela resposta.'; sim.remove(); nao.remove(); };
    sim.addEventListener('click', responder(true)); nao.addEventListener('click', responder(false));
    caixa.append(p, sim, nao); onde.appendChild(caixa);
  };
  if (!ativo()) return;

  // Visita: "novo" é a primeira do dia neste aparelho, "primeiro" a primeira de todas, "retorno" os dias desde a última.
  const d = new Date();
  const hoje = d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate();
  const ultima = ler(DIA);
  const novo = ultima !== hoje;
  const primeiro = ler(JA) === null;
  let retorno;
  if (novo && ultima) { const p = ultima.split('-').map(Number); const dias = Math.round((new Date(d.getFullYear(), d.getMonth(), d.getDate()) - new Date(p[0], p[1] - 1, p[2])) / 864e5); if (dias > 0) retorno = Math.min(dias, 999); }
  if (novo) gravar(DIA, hoje);
  if (primeiro) gravar(JA, hoje);
  medir('visita', { novo, primeiro, retorno });

  // Saída: tempo com a aba visível e até onde a página foi rolada. Enviada uma vez, quando a aba é escondida ou fechada.
  let visivelDesde = document.visibilityState === 'visible' ? Date.now() : 0;
  let tempo = 0, rolou = 0, saiu = false;
  const medirRolagem = () => { const alt = document.documentElement.scrollHeight - window.innerHeight; const pct = alt <= 0 ? 100 : Math.round((window.scrollY || 0) / alt * 100); if (pct > rolou) rolou = Math.min(100, pct); };
  window.addEventListener('scroll', medirRolagem, { passive: true });
  const sair = () => {
    if (visivelDesde) { tempo += Date.now() - visivelDesde; visivelDesde = 0; }
    if (saiu) return;
    saiu = true; medirRolagem();
    medir('saida', { dur: Math.min(86400, Math.round(tempo / 1000)), rolagem: rolou });
  };
  document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'hidden') sair(); else if (!visivelDesde) visivelDesde = Date.now(); });
  window.addEventListener('pagehide', sair);

  // Cliques em links que saem do site e uso da busca (sem guardar o que foi digitado).
  document.addEventListener('click', ev => {
    const a = ev.target.closest?.('a[href]');
    if (!a) return;
    let u; try { u = new URL(a.href, location.href); } catch { return; }
    if (u.hostname === location.hostname || !/^https?:$/.test(u.protocol)) return;
    const h = u.hostname.toLowerCase();
    const grupo = /instagram\.com$/.test(h) ? 'instagram' : /(youtube\.com|youtu\.be)$/.test(h) ? 'youtube' : /(wa\.me|whatsapp\.com)$/.test(h) ? 'whatsapp' : /google\.com$/.test(h) ? 'google' : /gov\.br$/.test(h) ? 'governo' : 'outro';
    medir('clique', { alvo: grupo + ':' + h });
  }, true);
  let buscou = false;
  document.getElementById('search-dialog')?.addEventListener('input', () => { if (!buscou) { buscou = true; medir('busca'); } });
})();;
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
