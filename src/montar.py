"""Gera bloco-wordpress.html (para colar no WordPress) e index.html (prévia completa)."""
import json, pathlib, re
r = pathlib.Path(__file__).resolve().parent.parent
b = (r/'src/bloco.html').read_text()
C = [['Amsterdã','Europe/Amsterdam',492,115],['Lisboa','Europe/Lisbon',456,160],['Londres','Europe/London',480,118],
     ['Berlim','Europe/Berlin',513,115],['Milão','Europe/Rome',504,138],['Nova York','America/New_York',284,154],
     ['Toronto','America/Toronto',272,144],['Buenos Aires','America/Argentina/Buenos_Aires',321,406],
     ['Dubai','Asia/Dubai',635,206],['Tóquio','Asia/Tokyo',859,170],['Sydney','Australia/Sydney',893,404]]
F = ['Divórcio no consulado','Homologação no STJ','Apostilamento','Autorização de viagem','Inventário à distância',
     'Pensão entre países','Procuração online','Registro de filho nascido fora','Voo cancelado','Nacionalidade']
f = ''.join(f'<span>{x}</span>' for x in F)
for k, v in {'FAIXA': f+f, 'PONTOS': (r/'src/mapa-pontos.txt').read_text().strip(),
             'CIDADES': ''.join(f'<button type="button" aria-pressed="{str(i==0).lower()}">{c[0]}</button>' for i, c in enumerate(C)),
             'DADOS': json.dumps(C, ensure_ascii=False),
             'SETA': '<svg viewBox="0 0 48 24" width="48" aria-hidden="true"><path d="M0 12h44M34 2l11 10-11 10" fill="none" stroke="currentColor" stroke-width="2.5"/></svg>'}.items():
    b = b.replace(f'@@{k}@@', v)
b = re.sub(r'\n\n+', '\n', b)  # sem linhas vazias: o WordPress as transformaria em parágrafos
(r/'bloco-wordpress.html').write_text(b)
p = re.sub(r'/wp-content/uploads/\d+/\d+/', 'imagens/', b)
p = re.sub(r'href="/', 'href="https://www.nathaliacortezadv.com/', p)
css, corpo = p.split('</style>', 1)
(r/'index.html').write_text((r/'src/moldura.html').read_text().replace('@@CSS@@', css+'</style>').replace('@@CORPO@@', corpo))
