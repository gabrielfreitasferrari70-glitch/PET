#!/usr/bin/env python3
"""Gera /cuidar-e-aprender/ (Preciso de ajuda) e /cuidar-e-aprender/aprender/ (Quero aprender) e a abertura da pagina inicial.
Usa a moldura (cabecalho, menu, rodape) da propria cuidar-e-aprender/index.html e os desenhos de desenhos.py.
Rode antes de aplicar-navegacao.py e versionar.py:  python3 ferramentas/gerar-cuidar.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desenhos import CASAS, cena, icone

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AJUDA, APRENDER = '/cuidar-e-aprender/', '/cuidar-e-aprender/aprender/'
ler = lambda p: open(os.path.join(RAIZ, p), encoding='utf-8', newline='').read()


def gravar(p, h):
    c = os.path.join(RAIZ, p)
    os.makedirs(os.path.dirname(c), exist_ok=True)
    with open(c, 'w', encoding='utf-8', newline='') as f:
        f.write(h)


def abas(atual=None):
    m = lambda u: " aria-current='page'" if u == atual else ''
    return f"<nav class='ca-abas' aria-label='Cuidar e aprender'><a href='{AJUDA}'{m(AJUDA)}>Preciso de ajuda</a><a href='{APRENDER}'{m(APRENDER)}>Quero aprender</a></nav>"


def foto(nome, larguras, alt, w, h, sizes, extra="loading='lazy'"):
    s = ', '.join(f'/assets/media/{nome}-{x}.webp {x}w' for x in larguras)
    return f"<img src='/assets/media/{nome}.jpg' srcset='{s}' sizes='{sizes}' alt='{alt}' width='{w}' height='{h}' {extra}>"


LUGARES = [('/encaminhado/', 'Recebi um papel do PET', 'O caminho até a consulta pelo SUS'), ('/doar/', 'Quero doar sangue ou medula', 'Veja se você pode e onde ir'),
           ('/leve-o-pet/', 'Quero o PET na escola ou no bairro', 'Peça uma ação, é gratuito'), ('/comunidade/?tipo=duvida', 'Tenho uma dúvida de saúde', 'Escreva e receba a resposta por e-mail')]
defs = "<svg class='ca-defs' aria-hidden='true' focusable='false'><defs><g id='ca-rua'>" + cena() + '</g></defs></svg>'


def lugar(i, u, t, s):
    cel = f"<svg class='ca-casa-cel' viewBox='0 0 280 262' aria-hidden='true' focusable='false'><rect y='240' width='280' height='22' fill='var(--b-chao)'/>{CASAS[i]()}</svg>"
    return f"<li><a href='{u}'><svg class='ca-cena' viewBox='{i * 300} 0 300 400' aria-hidden='true' focusable='false'><use href='#ca-rua'/></svg>{cel}<span><strong>{t}</strong>{s}</span></a></li>"


GRUPO = ('grupo-pet-2026', (800, 1440), 'Integrantes do PET Medicina UFMT e estudantes da Turma 78 reunidos em uma sala da UFMT', 1440, 786)
MESA = ('podcast-mesa-2026', (566,), 'Quatro pessoas em volta da mesa de gravação do podcast De Jaleco e Fone, com microfones', 566, 425)

ajuda = (f"<div class='wrap ca-cab'><h1>Aonde você precisa chegar?</h1>{abas(AJUDA)}</div>{defs}"
         "<section class='ca-bairro' aria-label='Caminhos de atendimento'><ul>" + ''.join(lugar(i, *l) for i, l in enumerate(LUGARES)) + '</ul></section>'
         f"<div class='wrap'><section class='ca-ajuda' aria-labelledby='ca-aj-t'>{foto(*GRUPO, '300px')}<div aria-live='polite'><h2 id='ca-aj-t'>Não achou o seu caso?</h2><p id='ca-pergunta'>Para quem é a ajuda?</p>"
         "<div class='ca-opcoes' id='ca-escolher'><a href='/comunidade/?tipo=duvida'>Escrever para o PET</a></div></div></section>"
         "<div class='ca-rodape'><a class='text-link' href='/agenda/'>Ver as próximas ações →</a><a class='text-link' href='/qr/'>Veio por um QR code ou link? →</a><a class='text-link' href='/alcance/'>Onde o PET já esteve →</a></div></div>")

GUIAS = [('/aprender/visao-nas-escolas/', 'olho', 'Visão da criança', 'Do teste na escola aos óculos'), ('/aprender/saude-auditiva/', 'som', 'Audição do bebê', 'O Teste da Orelhinha'),
         ('/aprender/ar-e-saude/', 'ar', 'Ar e queimadas', 'O ar que respiramos'), ('/aprender/comunicacao-acessivel/', 'fala', 'Libras na saúde', 'Comunicar também é cuidar'),
         ('/doar/', 'gota', 'Doação', 'Sangue e medula, passo a passo')]
aprender = (f"<div class='wrap'><div class='ca-cab'><h1>O que você quer entender hoje?</h1>{abas(APRENDER)}</div>"
            "<div class='ca-testar'><section class='ca-jogo' id='ca-jogo' aria-labelledby='ca-jogo-t'><h2 id='ca-jogo-t'>“A vacina da gripe pode causar gripe.”</h2><p id='ca-jogo-txt' role='status'>Uma das dez frases do Fato ou Fake. O que você acha?</p>"
            "<div class='ca-par'><button type='button' class='ca-botao' data-resposta='fato'>É fato</button><button type='button' class='ca-botao ca-fake' data-resposta='fake'>É fake</button></div></section>"
            "<section class='ca-idade' aria-labelledby='ca-id-t'><h2 id='ca-id-t'>Sua saúde está em dia?</h2><p>Veja as vacinas e os exames que o SUS indica para a sua idade.</p><div class='ca-linha'><label for='ca-idade'>Idade<input id='ca-idade' type='number' inputmode='numeric' min='0' max='120' placeholder='Ex.: 34'></label><button type='button' class='ca-botao' id='ca-idade-ir'>Ver minha lista</button></div></section></div>"
            "<section class='ca-sec' aria-labelledby='ca-gu-t'><h2 id='ca-gu-t'>Guias por assunto</h2><ul class='ca-guias'>"
            + ''.join(f"<li><a href='{u}'><span class='ca-quadro'>{icone(i)}</span><strong>{t}</strong><span>{s}</span></a></li>" for u, i, t, s in GUIAS) +
            "</ul><p class='ca-mais'>Leia também: <a class='text-link' href='/aprender/setembro-azul/'>Setembro Azul</a>, <a class='text-link' href='/aprender/formacao-medica/'>formação médica</a> e <a class='text-link' href='/aprender/manual-pet/'>o que é o PET</a>. Coleções: <a class='text-link' href='/colecoes/infancia/'>infância</a>, <a class='text-link' href='/colecoes/inclusao/'>inclusão</a> e <a class='text-link' href='/colecoes/formacao/'>formação</a>.</p></section>"
            f"<section class='ca-ouvir' aria-labelledby='ca-ou-t'>{foto(*MESA, '(max-width: 760px) 100vw, 600px')}<div class='ca-sec-txt'><h2 id='ca-ou-t'>Para ouvir no caminho</h2><p>De Jaleco e Fone é o podcast do PET. No YouTube, há aulas e eventos com resumo.</p><div class='ca-opcoes'><a href='/de-jaleco-e-fone/'>Ouvir o podcast</a><a href='/youtube/'>Ver os vídeos</a></div></div></section>"
            "<div class='ca-rodape'><a class='text-link' href='/comunidade/?tipo=tema'>Escolher o tema do próximo guia →</a><a class='text-link' href='/voce-perguntou/'>Você perguntou →</a></div></div>")


def pagina(rel, titulo, desc, conteudo):
    h = re.sub(r'\?v=[0-9a-f]{10}', '', ler('cuidar-e-aprender/index.html'))
    url = 'https://pet-conecta.vercel.app/' + rel.replace('index.html', '')
    h = re.sub(r"<title>.*?</title>", f'<title>{titulo} · PET Conecta</title>', h, count=1)
    h = re.sub(r"(<meta name='description' content=')[^']*", lambda m: m.group(1) + desc, h)
    h = re.sub(r"(<meta property='og:description' content=')[^']*", lambda m: m.group(1) + desc, h)
    h = re.sub(r"(<meta property='og:(?:title|image:alt)' content=')[^']*", lambda m: m.group(1) + titulo + ' · PET Conecta', h)
    h = re.sub(r"(<link rel='canonical' href='|<meta property='og:url' content=')[^']*", lambda m: m.group(1) + url, h)
    h = re.sub(r"<script src='/(?:ciclo|cuidar)\.js[^>]*></script>", "<script src='/cuidar.js' defer></script>", h)
    h = re.sub(r"<main id='conteudo'>.*?</main>", lambda m: f"<main id='conteudo'>{conteudo}</main>", h, flags=re.S)
    gravar(rel, h)


pagina('cuidar-e-aprender/index.html', 'Cuidar e aprender', 'Recebeu um papel do PET, quer doar sangue, pedir uma ação ou tirar uma dúvida? Comece por aqui.', ajuda)
pagina('cuidar-e-aprender/aprender/index.html', 'Quero aprender', 'Guias curtos de saúde, o jogo Fato ou Fake, vacinas e exames para a sua idade, vídeos e podcast do PET.', aprender)

# ---------- Abertura da pagina inicial ----------
LISTA = [('/comunidade/', 'fala', 'Falar com o PET', 'Tire uma dúvida ou vote no próximo tema'), ('/encaminhado/', 'papel', 'Fui encaminhado', 'E agora? O caminho do papel até a consulta'),
         ('/doar/', 'gota', 'Doar sangue ou medula', 'Veja se pode doar hoje e onde agendar'), ('/leve-o-pet/', 'escola', 'Levar o PET até você', 'Peça uma ação para a escola ou o bairro')]
desenho = lambda i: f"<svg viewBox='0 0 280 250' aria-hidden='true' focusable='false'>{CASAS[2]()}</svg>" if i == 'escola' else icone(i)
QUADROS = [(MESA, '/de-jaleco-e-fone/', 'De Jaleco e Fone', 'O podcast do PET, com conversas sobre saúde e formação médica.', 'Ouvir o podcast'),
           (('processo-seletivo-2027-recorte', (480, 800), 'Arte do processo seletivo 2027.1 do PET Medicina UFMT: Seja um Petiano', 1440, 1080), '/seja-petiano/', 'Seja um Petiano', 'A seleção 2027.1 terminou. Veja os resultados e como se preparar para a próxima.', 'Ver o processo seletivo'),
           (('arte-na-veia-palco-2026', (480, 800), 'Duas pessoas no palco do Arte na Veia, uma toca violão e a outra canta', 1300, 975), '/projetos/arte-na-veia/', 'Arte na Veia', 'Música e palco com arrecadação de alimentos. Em 2026, o tema foi o Túnel do Tempo.', 'Conhecer o projeto')]


def quadro(k, q):
    f, u, t, s, b = q
    on, tab = (' is-on', '0') if k == 0 else ('', '-1')
    return (f"<figure class='hm-slide{on}' role='group' aria-roledescription='slide' aria-label='{k + 1} de {len(QUADROS)}'{'' if k == 0 else ' hidden'}><a href='{u}' tabindex='{tab}'>{foto(*f, '(max-width: 1000px) 100vw, 420px')}</a>"
            f"<figcaption><strong>{t}</strong><p>{s}</p><a href='{u}' tabindex='{tab}'>{b} <span aria-hidden='true'>→</span></a></figcaption></figure>")


abertura = (f"<section class='ca-topo' aria-labelledby='ca-t'><picture>{foto(*GRUPO, '(max-width: 760px) 100vw, 70vw', chr(102) + 'etchpriority=' + chr(39) + 'high' + chr(39))}</picture><div class='wrap ca-topo-txt'><h1 id='ca-t'>Estudantes de Medicina, do seu lado.</h1><p>Conte o que você precisa. É gratuito e feito por quem estuda Medicina na UFMT.</p>{abas()}</div></section>"
            "<div class='wrap hm'>\n<section class='ca-inicio' aria-labelledby='cx-portas-t'><div><h2 id='cx-portas-t'>Precisa de algo? Comece por aqui.</h2><ul class='ca-lista'>"
            + ''.join(f"<li><a href='{u}'>{desenho(i)}<span><strong>{t}</strong><span>{s}</span></span><i aria-hidden='true'>›</i></a></li>" for u, i, t, s in LISTA) +
            f"</ul><div class='ca-links'><a class='text-link' href='{AJUDA}'>Ver todos os caminhos →</a><a class='text-link' href='/qr/'>Veio por um QR code ou link? →</a></div></div>"
            "<section class='hm-car ca-car' aria-roledescription='carrossel' aria-label='Destaques do PET'><div class='hm-car-palco' id='hm-car-palco'>" + ''.join(quadro(k, q) for k, q in enumerate(QUADROS)) +
            "</div><div class='hm-car-ctrl'><button type='button' class='hm-car-seta' data-car='ant' aria-label='Destaque anterior' aria-controls='hm-car-palco'>←</button><div class='hm-car-pontos'>"
            + ''.join(f"<button type='button' data-ir='{k}' aria-label='Mostrar destaque {k + 1}'{' aria-current=' + chr(39) + 'true' + chr(39) if k == 0 else ''}></button>" for k in range(len(QUADROS))) +
            "</div><button type='button' class='hm-car-seta' data-car='pausa' aria-label='Pausar troca automática' aria-controls='hm-car-palco'>Ⅱ</button><button type='button' class='hm-car-seta' data-car='prox' aria-label='Próximo destaque' aria-controls='hm-car-palco'>→</button></div></section></section>\n")
h = ler('index.html')
h, n = re.subn(r"(<main id='conteudo'>).*?(<section class='hm-duo')", lambda m: m.group(1) + abertura + m.group(2), h, count=1, flags=re.S)
assert n == 1
gravar('index.html', h)
print('ok')
