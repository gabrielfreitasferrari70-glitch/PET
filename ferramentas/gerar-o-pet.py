#!/usr/bin/env python3
"""Gera /o-pet/: a ficha do grupo (identificacao, motivo, historia, habitos, exames e conduta) com fotos grandes no meio.
Numeros: alcance-dados.json. Historia: resumo da tabela pet_marcos (completa em /o-pet/linha-do-tempo/).
A idade e contada a partir de 2010 na hora de gerar.
Rode antes de aplicar-navegacao.py e versionar.py:  python3 ferramentas/gerar-o-pet.py
"""
import datetime, html, json, os, re

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
DESC = 'A ficha do PET Medicina UFMT: quem é o grupo, a história desde 2010, a rotina, os resultados e como participar.'


def foto(nome, larguras, alt, w, h, sizes, extra=" loading='lazy'"):
    s = ', '.join(f'/assets/media/{nome}-{x}.webp {x}w' for x in larguras)
    return f"<img src='/assets/media/{nome}.jpg' srcset='{s}' sizes='{sizes}' alt='{alt}' width='{w}' height='{h}'{extra}>"


IDADE = datetime.date.today().year - 2010
IDENT = [('Nome', 'PET Medicina UFMT', 1), ('Idade', f'{IDADE} anos', 0), ('Natural de', 'Cuiabá, MT', 0),
         ('Sobrenome', 'Programa de Educação Tutorial', 1), ('Formado por', 'estudantes de Medicina', 0), ('Acompanhado por', 'um professor tutor', 0)]
HISTORIA = [('2010', 'O grupo nasce na Faculdade de Medicina da UFMT.'),
            ('2012', "Sai o primeiro <a href='/publicacoes/anamnese/'>Jornal Anamnese</a>. No mesmo ano, o PET mede pressão na Ação Global e ajuda a plantar cerca de 200 mudas no campus."),
            ('2019', "O <a href='/projetos/curso-aph/'>Curso de Atendimento Pré-Hospitalar</a> chega à 5ª edição."),
            ('2023', "Começa o <a href='/projetos/trote-solidario/'>Trote Solidário</a> com o MT Hemocentro, e o grupo entra nas escolas."),
            ('2026', "Triagem de visão nas escolas com o <a href='/projetos/acuidade-visual/'>Acuidade Visual</a>, podcast no ar e o jornal na edição 48.")]
CHAPAS = [('podcast-equipe-2026', (480, 782), 'Quatro pessoas em volta da mesa de gravação do podcast De Jaleco e Fone', 782, 428, 'No microfone', 'O De Jaleco e Fone conversa sobre saúde e formação médica.', '/de-jaleco-e-fone/', 'Ouvir o podcast'),
          ('arte-na-veia-apresentacao-2026', (480, 800), 'Homem de terno claro fala ao microfone no palco do Arte na Veia', 860, 560, 'Com a palavra', 'Arte na Veia, 2026.', '', ''),
          ('arte-na-veia-bateria-2026', (480, 640), 'Estudantes com instrumentos de bateria no palco do Arte na Veia', 640, 960, 'Com a turma', 'A bateria também subiu ao palco em 2026.', '', '')]
CONDUTA = [('Chamar o PET', 'Leve uma ação de saúde à sua escola, unidade ou bairro. É gratuito.', '/leve-o-pet/', 'Fazer o pedido'),
           ('Conhecer os projetos', 'Veja o que o grupo faz hoje e como cada projeto funciona.', '/projetos/', 'Ver os projetos'),
           ('Ler o jornal', 'O Anamnese tem edições para buscar por tema ou ano.', '/publicacoes/', 'Abrir o jornal')]

ident = ''.join(f"<div{' class=fi-largo' if g else ''}><dt>{E(a)}</dt><dd>{E(b)}</dd></div>" for a, b, g in IDENT).replace('class=fi-largo', "class='fi-largo'")
historia = ''.join(f'<li><b>{a}</b><span>{t}</span></li>' for a, t in HISTORIA)
NUM = json.load(open(os.path.join(RAIZ, 'alcance-dados.json'), encoding='utf-8'))['numeros']
exames = ''.join(f"<tr><th scope='row'>{E(n['rotulo'].removeprefix('de ').capitalize())}</th><td>{E(n['valor'])}</td><td><a href='{n['url']}'>{E(n['detalhe'])}</a></td></tr>" for n in NUM)
chapas = ''.join(f"<figure>{foto(n, l, a, w, h, '(max-width: 760px) 100vw, 600px')}<figcaption><strong>{t}</strong><span>{x}</span>{f'<a href={u!r}>{r}</a>' if u else ''}</figcaption></figure>" for n, l, a, w, h, t, x, u, r in CHAPAS)
conduta = ''.join(f"<li><h3>{t}</h3><p>{x}</p><a href='{u}'>{r}</a></li>" for t, x, u, r in CONDUTA)


def parte(ident_, titulo, sub, corpo):
    return f"<section class='wrap fi-parte' id='{ident_}' aria-labelledby='fi-{ident_}'><header><h2 id='fi-{ident_}'>{titulo}</h2><p>{sub}</p></header><div>{corpo}</div></section>"


CORPO = f"""<div class='fi-capa'>{foto('grupo-pet-2026', (800, 1440), 'Integrantes do PET Medicina UFMT com estudantes da Turma 78, em uma sala da UFMT', 1440, 786, '100vw', " fetchpriority='high'")}
<div class='wrap'><h1>Ficha do PET</h1><p>Todo atendimento começa com uma boa conversa. Aqui, quem se apresenta é o grupo.</p></div></div>
<div class='wrap fi-papel'><svg class='fi-clipe' viewBox='0 0 28 64' aria-hidden='true' focusable='false'><path d='M22 18 V46 a8 8 0 0 1 -16 0 V14 a6 6 0 0 1 12 0 V42 a3 3 0 0 1 -6 0 V20' fill='none' stroke='currentColor' stroke-width='2.5' stroke-linecap='round'/></svg><dl>{ident}</dl></div>
{parte('oque', 'Motivo da visita', 'O que move o grupo', "<p class='fi-motivo'>Aprender Medicina também fora da sala: na escola, no hospital, no palco e no microfone.</p>")}
{parte('historia', 'História', 'O que aconteceu até aqui', f"<ol class='fi-hist'>{historia}</ol><a class='text-link' href='/o-pet/linha-do-tempo/'>Ver todos os marcos →</a>")}
{parte('funciona', 'Hábitos', 'Como é a rotina', "<p class='fi-caneta'>20 horas por semana de PET.<br>Reunião toda quinta, às 18h.<br>Ensino, pesquisa e extensão, tudo junto.</p>")}
<section class='fi-cena' aria-labelledby='fi-palco'>{foto('arte-na-veia-palco-2026', (480, 800, 1300), 'Dois músicos no palco do Arte na Veia, um ao violão e outro ao microfone', 1300, 975, '100vw')}<div class='wrap'><h2 id='fi-palco'>No palco</h2><p>O ingresso do Arte na Veia é 1 kg de alimento. Em 2023, o teatro lotou e foram 249 kg.</p><a href='/projetos/arte-na-veia/'>Conhecer o Arte na Veia</a></div></section>
{parte('exames', 'Exames', 'Resultados que o PET publicou', f"<table class='fi-exames'><thead><tr><th scope='col'>Exame</th><th scope='col'>Resultado</th><th scope='col'>Coleta</th></tr></thead><tbody>{exames}</tbody></table>")}
<section class='fi-chapas' aria-labelledby='fi-img'><div class='wrap'><header><h2 id='fi-img'>Exames de imagem</h2><p>O grupo visto por dentro</p></header><div class='fi-luz'>{chapas}</div></div></section>
{parte('conduta', 'Conduta', 'O que fazer agora', f"<ul class='fi-conduta'>{conduta}</ul>")}
<section class='fi-convite' aria-labelledby='fi-conv'><div class='wrap'><h2 id='fi-conv'>Quer entrar nessa foto?</h2><a class='tr-botao' href='/seja-petiano/'>Seja um Petiano</a></div></section>
<div class='wrap'><p class='cx-nota' id='portal'>O PET Conecta é uma proposta independente, que reúne registros públicos do PET Medicina UFMT, e não é operado oficialmente pelo grupo. <a class='text-link' href='/para-o-pet/'>O que o portal oferece ao grupo</a> · <a class='text-link' href='/termos/'>Termos e transparência</a></p></div>"""

arq = os.path.join(RAIZ, 'o-pet', 'index.html')
h = open(arq, encoding='utf-8', newline='').read()
h, n = re.subn(r"<main id='conteudo'[^>]*>.*?</main>", lambda m: "<main id='conteudo'>" + CORPO.replace('\n', '') + '</main>', h, flags=re.S)
assert n == 1
h = re.sub(r"(<meta (?:name='description'|property='og:description') content=')[^']*'", lambda m: m.group(1) + DESC + "'", h)
h = re.sub(r"<script src='/o-pet\.js[^']*' defer></script>", '', h)
open(arq, 'w', encoding='utf-8', newline='').write(h)
print('gerada /o-pet/')
