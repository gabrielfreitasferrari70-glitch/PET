#!/usr/bin/env python3
"""Gera /seja-petiano/: tudo do processo seletivo do PET Medicina UFMT num lugar so, com o arquivo direto em cada passo.
Fonte: edital 014/2026 PROEG (pasta do processo seletivo 2027.1 no Drive do PET) e o link da bio do @petmedicina.ufmt.
Para um novo edital: troque EDICAO, FATOS, REQUISITOS, ETAPAS, NOTA e DOCS e rode antes de aplicar-navegacao.py:
   python3 ferramentas/gerar-seja-petiano.py
O estado de cada etapa (concluida, agora, em breve) e calculado no navegador pelas datas (seja-petiano.js).
"""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desenhos import estrada, icone, pessoa

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://pet-conecta.vercel.app'
URL = SITE + '/seja-petiano/'
TITULO = 'Seja um Petiano'
DESC = 'Processo seletivo do PET Medicina UFMT: requisitos, etapas, datas, edital, anexos, material de estudo e resultados, cada um com o arquivo direto.'

D = 'https://drive.google.com/file/d/{}/view'
DOC = 'https://docs.google.com/document/d/{}/edit'
PASTA = 'https://drive.google.com/drive/folders/{}'

EDICAO = {'nome': 'Processo seletivo 2027.1', 'edital': 'Edital 014/2026 PROEG/CFD/GPE', 'email': 'selecaopetmedicinaufmt@gmail.com',
          'pasta': PASTA.format('1yr9QoVW5UdYMA7Rtkjb-xwRUcErOoLa_'), 'edital_url': D.format('1F5mylE-1WllSIig1MpxaVFa3UTwEQ-QY')}

FATOS = [('3', 'vagas de bolsista'), ('R$ 700', 'de bolsa por mês'), ('20 h', 'por semana no programa'), ('Quinta, 18h', 'reunião semanal do grupo')]

REQUISITOS = [
    'Estar no 1º, 2º, 3º ou 4º semestre de Medicina na data da seleção.',
    'Coeficiente de rendimento igual ou maior que 7,0 e nenhuma reprovação no curso.',
    'Não receber outra bolsa (Capes, CNPq, IES, CIEE, IEL ou institucional), exceto a Bolsa Permanência do MEC, ou abrir mão dela.',
    'Ter 20 horas por semana para o PET e poder ir às reuniões de quinta, a partir das 18h.',
    'Conhecer o programa (Manual de Orientações Básicas e legislação) e as atividades do PET Medicina em 2026 e 2027.',
    'Participar das três etapas nas datas do edital, com histórico escolar e Currículo Lattes atualizados.',
]

# Cada arquivo: (tipo, titulo, url, detalhe). Tipos: PDF, DOC, PASTA, SITE, FORM.
EDITAL = ('PDF', 'Edital do processo seletivo', EDICAO['edital_url'], 'Edital 014/2026 · 6 páginas')
ANEXO1 = ('DOC', 'Anexo I · Declaração de não receber bolsa', DOC.format('1ux1FJIP0qBz-819LL9SQPLnv7ui6nB_MrRoFZrF-B9w'), 'Modelo para preencher e assinar')
ANEXO2 = ('DOC', 'Anexo II · Declaração de 20 horas semanais', DOC.format('1RUQvXxyWnP4gNwYe6igeIEvsimI1ss0QoNtPXLUbRK4'), 'Modelo para preencher e assinar')
ANEXO3 = ('DOC', 'Anexo III · Normas do projeto de extensão', DOC.format('1B9HYtHastFdIJNeLMWO2J1onXUkXPoPN6tKjVWhsfdM'), 'Formatação da etapa II')
ANEXO4 = ('DOC', 'Anexo IV · Critérios de avaliação do projeto', DOC.format('1PRInwyj5p0lOq8w2K3FiIP91qnKw_MfWqwpQ4LGTn-c'), 'Como o projeto é corrigido')
MOB = ('PDF', 'MOB · Manual de Orientações Básicas do PET', D.format('1DLNhu9N4NsBjh3O7LH87innB6thiIFVb'), 'Base da prova objetiva')
ESTUDO = ('PASTA', 'Pasta Material de Estudo', PASTA.format('1vBdylD-tvaeYQrEzqAmUdGMvF8SdaDFs'), 'Indicada no edital')
CENAPET = ('PASTA', 'Materiais do processo seletivo · MOB e CENAPET', PASTA.format('1oumVm7Z9C7mchhTrcnjm1jEZXQzFYvwU'), 'Acervo do PET')
MEC_MANUAL = ('SITE', 'Manual básico do PET no portal do MEC', 'http://portal.mec.gov.br/sesu/arquivos/pdf/PET/pet_manual_basico.pdf', 'portal.mec.gov.br')
MEC_LEIS = ('SITE', 'Legislação do PET no portal do MEC', 'http://portal.mec.gov.br/pet/legislacao', 'portal.mec.gov.br')
INSCR = ('PDF', 'Inscrições deferidas e indeferidas', D.format('1i6d-y-AGdhKdyQuCi6HEBkdyc_-CBrvb'), 'Publicado em 17 out')
INSCR_POS = ('PDF', 'Inscrições após recurso', D.format('1p2vEYQvJPBD4xRBJMahkf02EF8aY6WwQ'), 'Publicado em 20 out')
GABARITO = ('PDF', 'Gabarito da prova objetiva', D.format('1hBy8ZgJ7P1IkdrAMdv-18wmXnhKmV0s1'), 'Publicado em 5 nov')
ETAPA2 = ('PDF', 'Classificados para a etapa II', D.format('1QzYt9ThipIJ9HOD1xmKn8UfDwT56VeD3'), 'Publicado em 5 nov')
ETAPA2_NOTAS = ('PDF', 'Notas da etapa I', D.format('14BHlcJi1uFA1joXrCH4ExN0LHO4jcRKp'), 'Publicado em 5 nov')
ETAPA3_PARCIAL = ('PDF', 'Classificação parcial para a etapa III', D.format('11sOHDB379ju-saru4lGoQCE-x1jn9FXE'), 'Publicado em 18 nov')
ETAPA3 = ('PDF', 'Classificados para a etapa III', D.format('1Nu_TtC6_jIYoUa5BQstSc8a1-k820q_O'), 'Publicado em 21 nov')
CRONO = ('PDF', 'Cronograma das entrevistas', D.format('1TlF7UZHPzhiNo928nf74LARxsVHfxY7P'), 'Publicado em 26 nov')
RESULTADOS = ('PASTA', 'Pasta com todos os resultados', PASTA.format('1NMPMFAiJAM5Z_6vyyL79C3wZKyULX27d'), 'Atualizada a cada divulgação')

# Etapas no formato passo a passo. inicio/fim em horario de Cuiaba (-04:00); o navegador marca o estado.
ETAPAS = [
    {'id': 'estudar', 'titulo': 'Conheça o PET e estude', 'quando': 'Antes da inscrição', 'inicio': '2026-09-24T00:00:00-04:00', 'fim': '2026-10-16T23:59:00-04:00',
     'texto': 'A prova objetiva cobra o Manual de Orientações Básicas e a legislação do programa. A entrevista pergunta o que o PET Medicina fez em 2026 e como você entraria nessas atividades.',
     'itens': [], 'arquivos': [MOB, ESTUDO, CENAPET, MEC_MANUAL, MEC_LEIS], 'extra': ('Conheça os projetos do PET', '/projetos/', 'Os 12 projetos do PET Medicina, o que cada um faz e como você entraria neles')},
    {'id': 'inscricao', 'titulo': 'Faça a inscrição', 'quando': '12 a 16 de outubro', 'inicio': '2026-10-12T00:00:00-04:00', 'fim': '2026-10-19T23:59:00-04:00',
     'texto': 'Pelo formulário do edital, com estes documentos:',
     'itens': ['Documento de identidade e CPF', 'Histórico escolar atualizado (no 1º semestre, o comprovante de matrícula)', 'Currículo Lattes atualizado', 'Anexo I e Anexo II preenchidos'],
     'arquivos': [ANEXO1, ANEXO2, INSCR, INSCR_POS], 'datas': [('17 out, 18h', 'Inscrições deferidas e indeferidas'), ('18 out', 'Recurso contra indeferimento'), ('19 out, 18h', 'Resultado final das inscrições')]},
    {'id': 'objetiva', 'titulo': 'Etapa I · Prova objetiva', 'quando': '5 de novembro, 18h30 às 19h30', 'inicio': '2026-11-05T18:30:00-04:00', 'fim': '2026-11-09T23:59:00-04:00',
     'texto': '20 questões de quatro alternativas, 0,5 ponto cada. Passam para a etapa II os 20 primeiros com pelo menos 7 pontos (e os empatados na 20ª posição).',
     'itens': [], 'arquivos': [GABARITO, ETAPA2_NOTAS, ETAPA2], 'datas': [('5 nov, 21h', 'Classificação preliminar'), ('6 nov', 'Recurso, por e-mail'), ('9 nov, 18h', 'Classificação definitiva')]},
    {'id': 'projeto', 'titulo': 'Etapa II · Projeto de extensão', 'quando': 'Entrega até 5 de novembro, 23h59', 'inicio': '2026-11-05T00:00:00-04:00', 'fim': '2026-11-21T23:59:00-04:00',
     'texto': 'Um projeto de extensão escrito, enviado por e-mail para ' + EDICAO['email'] + ', nas normas do Anexo III. Passam para a etapa III os 15 melhores na soma das etapas I e II.',
     'itens': [], 'arquivos': [ANEXO3, ANEXO4, ETAPA3_PARCIAL, ETAPA3], 'datas': [('18 nov, 18h', 'Classificação preliminar'), ('19 nov', 'Recurso, por e-mail'), ('21 nov, 18h', 'Classificados para a entrevista')]},
    {'id': 'entrevista', 'titulo': 'Etapa III · Entrevista', 'quando': '28 de novembro, a partir das 13h30', 'inicio': '2026-11-26T18:00:00-04:00', 'fim': '2026-11-28T23:59:00-04:00',
     'texto': 'Sala 54 da Faculdade de Medicina (CCBSI), campus Cuiabá. O horário de cada candidato está na ata do cronograma, publicada em 26 de novembro. Tolerância de 3 minutos. São 15 minutos ao todo:',
     'itens': ['3 minutos para preparar a apresentação', '6 minutos para apresentar o projeto de extensão', '6 minutos de arguição',
               'Sem pendrive? Envie a apresentação para petmedicina.ufmt@gmail.com até 23h59 da véspera'],
     'arquivos': [CRONO]},
    {'id': 'resultado', 'titulo': 'Resultado', 'quando': '29 de novembro a 5 de dezembro', 'inicio': '2026-11-29T00:00:00-04:00', 'fim': '2026-12-05T23:59:00-04:00',
     'texto': 'Os 3 primeiros viram bolsistas e os 4 seguintes ficam classificados, com validade de 6 meses. Tudo sai no Instagram do PET e entra na pasta de resultados.',
     'itens': [], 'arquivos': [RESULTADOS], 'datas': [('29 nov, 20h', 'Classificação preliminar da entrevista'), ('30 nov', 'Recurso, por e-mail'), ('3 dez, 18h', 'Aprovados na seleção'),
                                                    ('4 dez', 'Recurso contra o resultado'), ('5 dez, 18h', 'Resultado final')]},
]

NOTA = [('Etapa I', 'Prova objetiva', 2), ('Etapa II', 'Projeto de extensão', 3), ('Etapa III', 'Entrevista', 5)]

ANTERIORES = [
    ('2024', [('SITE', 'Edital retificado', 'https://cms.ufmt.br/files/publication/473/E03a041cec4e74ff5a6063172d09a58d46a8f7cb0.pdf', 'ufmt.br'),
              ('PASTA', 'Edital e materiais de estudo', PASTA.format('13l-dqmScZ1-IHKu5KGWOxlUBra434PZv'), 'Drive do PET'),
              ('PDF', 'Classificados para a etapa II', D.format('1Hd7Gepiae0K3ZVI-Y67uLZxA8azfYJhc'), 'Drive do PET'),
              ('PDF', 'Classificados para a etapa III', D.format('1YWP_naYgbWnKzHjDoFBMRU-BVbaXBlrX'), 'Drive do PET'),
              ('PDF', 'Resultado final', D.format('1_vbdD9tH_H8iCJurJiB-_MPRiU3_5AXw'), 'Drive do PET')]),
    ('2023', [('PDF', 'Edital', D.format('1Vh8N93FxyGOuTfqU8rCWQQy2dKOp9dOO'), 'Drive do PET'),
              ('SITE', 'Resultado dos recursos de inscrição', 'https://petmedicina.com/ps-2023-resultado-da-analise-dos-recursos-contra-indeferimento-divulgados/', 'petmedicina.com')]),
    ('2022', [('PDF', 'Anexo 1 · Redação', D.format('11Srq7DLS6mGeadf-0tRUX7dz9qSqawN6'), 'Drive do PET')]),
]

PERGUNTAS = [
    ('Em que semestre preciso estar?', 'No 1º, 2º, 3º ou 4º semestre de Medicina na data da seleção.'),
    ('O PET paga bolsa?', 'Sim. O edital 014/2026 prevê bolsa mensal de R$ 700,00 para os 3 aprovados, cadastrados no SIGPET quando os petianos atuais entram no internato.'),
    ('Quanto tempo o PET ocupa?', '20 horas por semana, com reunião do grupo toda quinta-feira a partir das 18h.'),
    ('Onde saem os resultados?', 'No Instagram @petmedicina.ufmt e na pasta de resultados do Drive. O resultado final das inscrições também sai na página de editais da UFMT.'),
    ('Como peço revisão de um resultado?', 'Cada etapa tem um dia de recurso, sempre até 23h59. Nas etapas I, II e III e no resultado final, o recurso vai para ' + EDICAO['email'] + '.'),
    ('Perdi este processo. Quando abre o próximo?', 'O PET abre seleção quando há vagas, em geral uma vez por ano. Acompanhe o Instagram do PET e volte a esta página.'),
]

# Textos de cada parada da trilha. 'so_aberto' aparece apenas enquanto a etapa esta valendo; 'numeros' sao os destaques.
PARADAS = {
    'estudar': {'nome': 'Estudar', 'curta': 'Antes de tudo', 'icone': 'livro', 'titulo': 'Estude o que a prova cobra',
                'texto': 'A prova cobra o Manual de Orientações Básicas e a legislação do programa. Na entrevista, perguntam o que o PET Medicina fez no ano e como você entraria nisso.',
                'lista': ['Ler o Manual de Orientações Básicas', 'Ler a legislação do programa', 'Conhecer o que o PET fez no ano', 'Escolher os projetos em que você entraria'],
                'botoes': [('Abrir o manual', MOB[2]), ('Conhecer os projetos', '#projetos')]},
    'inscricao': {'nome': 'Inscrição', 'curta': '12 a 16 out', 'icone': 'ficha', 'titulo': 'Separe os documentos', 'prazo': '2026-10-16T23:59:00-04:00',
                  'texto': 'A inscrição é pelo formulário do edital. Tenha em mãos:', 'lista': ['Documento de identidade e CPF', 'Histórico escolar atualizado (no 1º semestre, o comprovante de matrícula)', 'Currículo Lattes atualizado', 'Anexo I e Anexo II preenchidos'], 'botoes': [('Ler o edital', EDICAO['edital_url'])]},
    'objetiva': {'nome': 'Prova', 'curta': '5 nov', 'icone': 'prova', 'titulo': 'Prova objetiva', 'prazo': '2026-11-05T18:30:00-04:00',
                 'numeros': [('20', 'questões de quatro alternativas'), ('1 hora', 'de prova'), ('7 pontos', 'é o mínimo para seguir')],
                 'texto': 'Cada questão vale 0,5 ponto. Passam os 20 primeiros com pelo menos 7 pontos, e quem empatar na 20ª posição.'},
    'projeto': {'nome': 'Projeto', 'curta': 'até 5 nov', 'icone': 'projeto', 'titulo': 'Projeto de extensão', 'prazo': '2026-11-05T23:59:00-04:00',
                'numeros': [('30%', 'da nota final'), ('15', 'candidatos seguem para a entrevista')],
                'texto': 'Você escreve um projeto de extensão nas normas do Anexo III e envia por e-mail à comissão. O Anexo IV mostra como ele é corrigido.', 'lista': ['Escrever nas normas do Anexo III', 'Conferir com os critérios do Anexo IV', 'Enviar por e-mail à comissão']},
    'entrevista': {'nome': 'Entrevista', 'curta': '28 nov', 'icone': 'fala', 'titulo': 'Quinze minutos de entrevista', 'prazo': '2026-11-28T13:30:00-04:00',
                   'tempo': [(3, 'preparar'), (6, 'apresentar o projeto'), (6, 'responder perguntas')],
                   'texto': 'É a etapa que mais pesa: metade da nota final. A tolerância de atraso é de 3 minutos.', 'lista': ['Montar uma apresentação de 6 minutos', 'Preparar o que dizer sobre os projetos do PET', 'Conferir o seu horário no cronograma'],
                   'so_aberto': 'Sala 54 da Faculdade de Medicina (CCBSI), campus Cuiabá. Seu horário está no cronograma. Sem pendrive? Envie a apresentação para petmedicina.ufmt@gmail.com até 23h59 da véspera.'},
    'resultado': {'nome': 'Resultado', 'curta': '5 dez', 'icone': 'jaleco', 'titulo': 'Quem entra no PET',
                  'numeros': [('3', 'primeiros viram bolsistas'), ('4', 'seguintes ficam classificados'), ('6 meses', 'é a validade da lista')],
                  'texto': 'Tudo sai no Instagram do PET e entra na pasta de resultados.', 'botoes': [('Ver os resultados', RESULTADOS[2])]},
}

E = html.escape
FORA = " target='_blank' rel='noopener noreferrer'"
fora = lambda u: '' if u[0] in '/#' else FORA
marca = lambda u: '' if u[0] in '/#' else " <span aria-hidden='true'>↗</span>"


def botao(txt, url, principal):
    return f"<a class='tr-botao{'' if principal else ' tr-vazado'}' href='{E(url)}'{fora(url)}>{E(txt)}{marca(url)}</a>"


def arquivo(a):
    tipo, titulo, url, det = a
    return (f"<li><a href='{E(url)}'{fora(url)}><span class='tr-tipo'>{tipo if tipo in ('PDF', 'DOC') else tipo.capitalize()}</span>"
            f"<span><strong>{E(titulo)}</strong><small>{E(det)}</small></span><i aria-hidden='true'>↗</i></a></li>")


def parada(n, e):
    p = PARADAS[e['id']]
    return (f"<a class='tr-parada' id='aba-{e['id']}' href='#etapa-{e['id']}' data-parada='{e['id']}'><span class='tr-bola'>{icone(p['icone'])}</span>"
            f"<span class='tr-nome'><strong>{p['nome']}</strong><small>{p['curta']}</small></span></a>")


def painel(i, e):
    p = PARADAS[e['id']]
    meio = ''
    if p.get('numeros'):
        meio += "<ul class='tr-numeros'>" + ''.join(f"<li><b>{E(a)}</b><span>{E(b)}</span></li>" for a, b in p['numeros']) + '</ul>'
    if p.get('tempo'):
        meio += "<ol class='tr-tempo'>" + ''.join(f"<li class='tr-t{m}'><b>{m} min</b><span>{E(t)}</span></li>" for m, t in p['tempo']) + '</ol>'
    if p.get('lista'):
        meio += "<ul class='tr-docs'>" + ''.join(f"<li>{E(t)}</li>" for t in p['lista']) + '</ul>'
    if e['id'] == 'entrevista':
        meio += "<p class='tr-lembra' data-lembra hidden></p>"
    if p.get('so_aberto'):
        meio += f"<p class='tr-aberto' data-so-aberto hidden>{E(p['so_aberto'])}</p>"
    bts = ''.join(botao(t, u, k == 0) for k, (t, u) in enumerate(p.get('botoes', [])))
    bts = f"<div class='tr-botoes'>{bts}</div>" if bts else ''
    datas = ''.join(f"<li><b>{E(d)}</b><span>{E(t)}</span></li>" for d, t in e.get('datas', []))
    datas = f"<h3 data-datas-titulo>Como foi em 2026</h3><ol class='tr-datas'>{datas}</ol>" if datas else ''
    ant, prox = (ETAPAS[i - 1] if i else None), (ETAPAS[i + 1] if i + 1 < len(ETAPAS) else None)
    nav = (f"<a class='text-link' href='#etapa-{ant['id']}' data-parada='{ant['id']}'>← {PARADAS[ant['id']]['nome']}</a>" if ant else '<span></span>')
    nav += (f"<a class='text-link' href='#etapa-{prox['id']}' data-parada='{prox['id']}'>{PARADAS[prox['id']]['nome']} →</a>" if prox else '<span></span>')
    prazo = f" data-prazo='{p['prazo']}'" if p.get('prazo') else ''
    return (f"<section class='tr-painel' id='etapa-{e['id']}' data-inicio='{e['inicio']}' data-fim='{e['fim']}'{prazo} data-nome='{p['nome']}' aria-labelledby='tt-{e['id']}'>"
            f"<div class='tr-colunas'><div><h2 id='tt-{e['id']}'>{E(p['titulo'])}</h2><p class='tr-quando' data-quando>{E(e['quando'])}</p><p>{E(p['texto'])}</p>{meio}{bts}</div>"
            f"<div><h3>Arquivos desta parada</h3><ul class='tr-arqs'>{''.join(arquivo(a) for a in e['arquivos'])}</ul>{datas}</div></div><div class='tr-nav'>{nav}</div></section>")


grupos = [('Edital e anexos', [EDITAL, ANEXO1, ANEXO2, ANEXO3, ANEXO4]), ('Material de estudo', [MOB, ESTUDO, CENAPET, MEC_MANUAL, MEC_LEIS]),
          ('Resultados publicados', [CRONO, ETAPA3, ETAPA3_PARCIAL, ETAPA2, ETAPA2_NOTAS, GABARITO, INSCR_POS, INSCR, RESULTADOS])]
total = sum(len(l) for _, l in grupos)
docs = ''.join(f"<div><h3>{E(n)}</h3><ul class='tr-arqs'>{''.join(arquivo(a) for a in l)}</ul></div>" for n, l in grupos)
antes = ''.join(f"<div><h3>{a}</h3><ul class='tr-arqs'>{''.join(arquivo(x) for x in l)}</ul></div>" for a, l in ANTERIORES)
faq = ''.join(f"<details class='tr-abre'><summary>{E(q)}</summary><p>{E(r)}</p></details>" for q, r in PERGUNTAS)
# Projetos em destaque: os dados saem de projetos-dados.json; 'grupo' e o interesse usado no filtro.
GRUPOS_PROJ = [('escolas', 'Crianças e escolas'), ('doacao', 'Doação'), ('arte', 'Arte e acolhimento'), ('com', 'Comunicação'), ('aulas', 'Aulas e palestras')]
ORDEM_PROJ = [('acuidade-visual', 'escolas'), ('trote-solidario', 'doacao'), ('arte-na-veia', 'arte'), ('de-jaleco-e-fone', 'com'), ('curso-aph', 'aulas'), ('cartas-coracao', 'arte'), ('saude-sexual', 'aulas'),
              ('12-e-30', 'arte'), ('petnews', 'com'), ('jornal-anamnese', 'com'), ('cadastro-do-bem', 'doacao'), ('tarjapet', 'aulas'), ('menstruacao', 'escolas'), ('papo-cabeca', 'escolas')]
DADOS = json.load(open(os.path.join(RAIZ, 'projetos-dados.json'), encoding='utf-8'))
DADOS['de-jaleco-e-fone'] = {'nome': 'De Jaleco e Fone', 'status': 'Podcast', 'resumo': 'O podcast do PET: saúde em pauta, em conversas para ouvir no seu ritmo.', 'url': '/de-jaleco-e-fone/'}
DADOS['jornal-anamnese'] = {'nome': 'Jornal Anamnese', 'status': 'Desde 2012', 'resumo': 'O jornal dos petianos, com edições para buscar por tema ou ano.', 'url': '/publicacoes/anamnese/'}
DADOS['curso-aph']['nome'] = 'Curso de APH'
def passos(k):
    l = DADOS[k].get('passos', [])[:3]
    return "<ol class='tr-passos' hidden>" + ''.join(f'<li>{E(x)}</li>' for x in l) + '</ol>' if l else ''


proj_url = lambda k: DADOS[k].get('url', f'/projetos/{k}/')
mural = ''.join(f"<li data-grupo='{g}'><a href='{proj_url(k)}' data-proj='{k}'><img src='/assets/capas/{k}.svg' alt='' width='1600' height='900' loading='lazy'><strong>{E(DADOS[k]['nome'])}</strong><span>{E(DADOS[k]['resumo'])}</span><small>{E(DADOS[k]['status'])}</small></a>{passos(k)}<button type='button' class='tr-guarda' data-guarda='{k}' aria-pressed='false'>Guardar</button></li>" for k, g in ORDEM_PROJ)
filtro = "<button type='button' aria-pressed='true' data-interesse=''>Todos</button>" + ''.join(f"<button type='button' aria-pressed='false' data-interesse='{g}'>{n}</button>" for g, n in GRUPOS_PROJ) + "<button type='button' aria-pressed='false' data-interesse='guardados' hidden>Guardados <span data-quantos></span></button>"
projetos = (f"<section class='tr-proj' id='projetos' aria-labelledby='tr-proj-t'><div class='wrap'><div class='tr-proj-cab'><div><h2 id='tr-proj-t'>Em qual projeto você se vê?</h2><p>A entrevista pergunta o que o PET fez no ano e como você entraria nisso. Guarde os que combinam com você e volte a eles antes da entrevista.</p></div></div>"
            f"<div class='tr-filtro' role='group' aria-label='Filtrar projetos por interesse'>{filtro}</div>"
            f"<div class='tr-vitrine'><div class='tr-palco' data-palco></div><div><ul class='tr-mural' data-mural>{mural}</ul><a class='tr-botao tr-linha' href='/projetos/'>Ver todos os projetos, ano a ano</a></div></div></div></section>")
pessoa_svg = "<svg class='tr-pessoa' viewBox='-18 -98 36 100' aria-hidden='true' focusable='false'>" + pessoa(0, 0, '#c98d62', '#2c1d15', 'var(--b-agua)', '#26332e', jaleco=True, longo=True) + '</svg>'

CORPO = f"""<div class='tr-pagina'><div class='tr-topo'><div class='wrap tr-cab'><div><h1>Seja um Petiano</h1><p data-situacao>A seleção 2027.1 terminou. Dá para começar a se preparar para a próxima.</p></div>
<div class='tr-botoes'><a class='tr-botao' href='#posso' data-acao>Quem pode se inscrever</a><a class='tr-botao tr-vazado' href='#projetos'>Conhecer os projetos</a></div></div></div>
<div class='tr-rolo' data-rolo><div class='tr-cena'><svg class='tr-fundo' viewBox='0 36 1200 200' preserveAspectRatio='none' aria-hidden='true' focusable='false'>{estrada()}</svg>
<nav class='tr-paradas' aria-label='Etapas do processo seletivo'>{''.join(parada(i, e) for i, e in enumerate(ETAPAS))}</nav>{pessoa_svg}</div></div>
<div class='wrap tr-paineis'>{''.join(painel(i, e) for i, e in enumerate(ETAPAS))}</div>
{projetos}
<section class='tr-convite' aria-labelledby='tr-conv'><div class='wrap'><div><h2 id='tr-conv'>O que muda quando você entra</h2><p>Você participa de projetos de ensino, pesquisa e extensão com o grupo, junto com o curso de Medicina.</p></div><ul class='tr-fatos'>{''.join(f"<li><b>{E(a)}</b><span>{E(b)}</span></li>" for a, b in FATOS[1:])}</ul></div></section>
<div class='wrap'>
<section class='tr-posso' id='posso' aria-labelledby='tr-posso-t'><div><h2 id='tr-posso-t'>Quem pode se inscrever</h2><p>Estas são as regras do edital 2027.1. Elas podem mudar no próximo, então confira sempre o documento oficial.</p>{botao('Ler o edital', EDICAO['edital_url'], False)}</div>
<div><ul class='tr-regras'>{''.join(f'<li>{E(r)}</li>' for r in REQUISITOS)}</ul></div></section>
<section class='tr-nota' id='nota' aria-labelledby='tr-nota-t'><div><h2 id='tr-nota-t'>Calcule a sua nota</h2><p>Arraste para ver quanto cada etapa pesa. Nada é enviado nem guardado.</p>
<form data-calc><label for='n-e1'><span>Prova <small>vale 20%</small></span><output data-v='e1'>8,0</output></label><input id='n-e1' name='e1' type='range' min='0' max='10' step='0.5' value='8'>
<label for='n-e2'><span>Projeto <small>vale 30%</small></span><output data-v='e2'>8,0</output></label><input id='n-e2' name='e2' type='range' min='0' max='10' step='0.1' value='8'>
<label for='n-e3'><span>Entrevista <small>vale 50%</small></span><output data-v='e3'>8,0</output></label><input id='n-e3' name='e3' type='range' min='0' max='10' step='0.1' value='8'></form></div>
<div class='tr-placar'><p class='tr-final'><b data-nota>8,00</b> <span>de 10</span></p><div class='tr-barra' aria-hidden='true'><i data-b='e1'></i><i data-b='e2'></i><i data-b='e3'></i></div><p data-conta>Prova 1,60 + projeto 2,40 + entrevista 4,00</p><p data-aviso role='status'>A classificação depende das notas dos outros candidatos.</p><p class='tr-empate'>Empate: primeiro quem tem 60 anos ou mais, depois quem está no semestre mais avançado, depois quem é mais velho.</p></div></section>
<section class='tr-fim' aria-labelledby='tr-fim-t'><h2 id='tr-fim-t'>Arquivos</h2>
<details class='tr-abre' id='documentos'><summary>Todos os arquivos da seleção 2027.1 <small>{total} arquivos</small></summary><div class='tr-grupos'>{docs}</div></details>
<details class='tr-abre'><summary>Seleções anteriores <small>2022 a 2024</small></summary><div class='tr-grupos'>{antes}</div></details></section>
<section class='tr-duvidas' aria-labelledby='tr-cont'><div class='tr-contato'><h2 id='tr-cont'>Ficou com dúvida sobre a seleção?</h2><p>Escreva para a comissão: <b>{EDICAO['email']}</b></p><div class='tr-botoes'><a class='tr-botao' href='mailto:{EDICAO['email']}'>Mandar e-mail <span aria-hidden='true'>↗</span></a>{botao('Instagram do PET', 'https://www.instagram.com/petmedicina.ufmt/', False)}</div></div><div>{faq}</div></section>
<p class='cx-nota'>O PET Conecta é uma proposta independente, sem vínculo oficial com o PET Medicina UFMT. Em caso de diferença, vale o edital publicado pela UFMT e pelo PET.</p>
</div></div>"""

with open(os.path.join(RAIZ, 'participar', 'index.html'), encoding='utf-8', newline='') as f:
    base = re.sub(r"\?v=[0-9a-f]{10}", '', f.read())


def troca(padrao, novo, texto):
    saida, n = re.subn(padrao, lambda m: novo, texto, count=1, flags=re.S)
    assert n == 1, 'molde mudou: ' + padrao
    return saida


h = base
h = troca(r"<title>.*?</title>", f"<title>{TITULO} · PET Conecta</title>", h)
h = troca(r"<meta name='description' content='[^']*'>", f"<meta name='description' content='{DESC}'>", h)
h = troca(r"<link rel='canonical' href='[^']*'>", f"<link rel='canonical' href='{URL}'>", h)
h = troca(r"<meta property='og:title' content='[^']*'>", f"<meta property='og:title' content='{TITULO} · PET Conecta'>", h)
h = troca(r"<meta property='og:description' content='[^']*'>", f"<meta property='og:description' content='{DESC}'>", h)
h = troca(r"<meta property='og:url' content='[^']*'>", f"<meta property='og:url' content='{URL}'>", h)
h = troca(r"<meta property='og:image:alt' content='[^']*'>", f"<meta property='og:image:alt' content='{TITULO} · PET Conecta'>", h)
h = troca(r"(<script src='/site.js' defer></script>)", r"<script src='/site.js' defer></script><script src='/seja-petiano.js' defer></script>", h)
h = troca(r"<main id='conteudo'[^>]*>.*?</main>", "<main id='conteudo'>" + CORPO.replace('\n', '') + "</main>", h)
os.makedirs(os.path.join(RAIZ, 'seja-petiano'), exist_ok=True)
with open(os.path.join(RAIZ, 'seja-petiano', 'index.html'), 'w', encoding='utf-8', newline='') as f:
    f.write(h)
print('gerada /seja-petiano/')
