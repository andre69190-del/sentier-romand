import json, os, re, sys
D = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'dist', 'data.json'), encoding='utf-8')); E = []
def e(c, m):
    if not c: E.append(m)
for p in D['packs']:
    e(len(p['words']) >= 16 and len(p['phrases']) >= 5, p['id'])
    for w in p['words']: e(len(w) == 3 and all(w), (p['id'], w))
    for i in (0, 1, 2): e(len({w[i] for w in p['words']}) == len(p['words']), ('doppelt', p['id'], i))
allw = [w[0] for p in D['packs'] for w in p['words']]; e(len(allw) == len(set(allw)), ('Wort doppelt', [w for w in allw if allw.count(w) > 1]))
for g in D['gram']:
    e(len(g['items']) == 8, g['id'])
    for x in g['items']: e(x['s'].count('___') == 1 and len(x['o']) == 2 and len({x['a'], *x['o']}) == 3, (g['id'], x))
for v in D['verb']: e(len(v) == 10 and all(v), v)
for t in D['txt']:
    n = lambda s: re.sub(r'[\s«»:,.;!?]+', ' ', s.replace('’', "'")).lower()
    for x in t['an']:
        for part in re.findall(r'«\s*([^»]+?)\s*»', x['c']):
            for q in re.split(r'\[\.\.\.\]| / ', part): e(n(q).strip() in n(t['txt']), ('Zitat nicht im Text', t['id'], q))
    for x in t['q'] + t['an']: e(len({x['a'], *x['o']}) == 3, (t['id'], x))
for f in D['fig']: e(len({z[1] for z in D['fig'] if int(z[2]) <= 1}) >= 4, f)
for s in D['suj']: e(len(set(s['para'])) == 4 and len(set(s['intro'])) == 4, s['id'])
for y in (1, 2, 3, 4):
    e(sum(t['y'] == y for t in D['txt']) >= 2 and sum(s['y'] == y for s in D['suj']) >= 1 and sum(g['y'] == y for g in D['gram']) >= 2, ('Jahr dünn', y))
# Ausbau Jahr 1 und 2: Umfang, Formen, Übersetzungen
for y in (1, 2, 3, 4):
    e(sum(p['y'] == y for p in D['packs']) == 8 and sum(g['y'] == y for g in D['gram']) >= 12 and sum(t['y'] == y for t in D['txt']) >= 7 and sum(f['y'] == y for f in D['forms']) >= 6 and sum(l['y'] == y for l in D['livres']) >= 4, ('Jahr unvollständig', y))
EN = D['en']
for f in D['forms']:
    e(len(f['steps']) >= 4 and f['modele'] and D['check'].get('f_' + f['id']) == f['steps'], f['id'])
    for x in [f['t'], f['quoi'], f['cons']] + f['steps']: e(len(x) == 2 and all(x) and EN.get(x[1]), (f['id'], x))
W = lambda s: len([w for w in re.split(r"[\s']+", s) if re.search(r'\w', w)])
r0 = [f for f in D['forms'] if f['id'] == 'resume'][0]; e(50 <= W(r0['modele']) <= 65, ('Résumé-Modell', W(r0['modele'])))
for alt in ('ids_v01.json', 'ids_v02.json'):
  for k, v in json.load(open(os.path.join(os.path.dirname(__file__), alt))).items(): e([(x['id'] if isinstance(x, dict) else x[0]) for x in D[k]][:len(v)] == v, ('Reihenfolge geändert', k))
e(len(D['krimi']) == 8, 'Krimi: 8 Folgen')
for i, f in enumerate(D['krimi']):
    nw = len(f['txt'].split()); e(70 <= nw <= 210, ('Krimi Länge', i, nw)); e(EN.get(f['t'][1]) and EN.get(f['clue'][1]), ('Krimi EN', i))
    for g in f['gloss']: e(EN.get(g[2]), ('Krimi Glossar EN', g)); e(re.sub(r'[ (].*', '', g[0].replace("l'", '').replace("s'", '')).lower()[:4] in f['txt'].lower() or ' ' in g[0], ('Krimi Glossar nicht im Text', i, g[0]))
    for q in f['q']: e(len(q['o']) >= 2 and q['a'] not in q['o'] and len(set(q['o'])) == len(q['o']) and EN.get(q['w'][1]), ('Krimi Frage', i, q['q']))
print('Inhalte:', 'OK' if not E else 'FEHLER'); [print(' ', x) for x in E]; sys.exit(bool(E))
