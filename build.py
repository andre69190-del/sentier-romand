#!/usr/bin/env python3
"""Sentier Romand – Build: content/*.py + src/* -> index.html (Webseite, PWA) und dist/index.html (Vorschau als Artifact)."""
import json, os, sys
R = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(R, 'content'))
import re, vocab, grammar, litterature as L, methode as M, en
PLAN = [["Moyen Âge et XVIe siècle, le récit et la poésie, premier texte argumentatif.", "Mittelalter und 16. Jahrhundert, Erzählung und Lyrik, erste argumentative Texte."],
 ["XVIe et XVIIe siècles, le théâtre, la dissertation générale et l'explication de texte.", "16. und 17. Jahrhundert, Theater, allgemeine Dissertation und Textanalyse."],
 ["XVIIIe et XIXe siècles, la littérature d'idées, la dissertation littéraire.", "18. und 19. Jahrhundert, Literatur der Ideen, literarische Dissertation."],
 ["XIXe et XXe siècles, préparation de la maturité.", "19. und 20. Jahrhundert, Vorbereitung auf die Matura."]]
data = dict(packs=vocab.PACKS, gram=grammar.TOPICS, verb=grammar.VERBS, fig=L.FIGURES, epo=L.EPOQUES, rom=L.ROMANDS, txt=L.TEXTES, suj=M.SUJETS, phr=M.PHRASES,
            roles=dict(plan=M.ROLES_PLAN, intro=M.ROLES_INTRO, para=M.ROLES_PARA), check=M.CHECK, plan=PLAN)
data['not'] = L.NOTIONS
rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read() if p != 'src/app.js' else rd('./src/app.js').replace('/*PLAY*/', rd('src/play.js') + rd('src/extra.js'))
# Oberflächentexte t('fr', 'de') aus app.js einsammeln; jede Zeile braucht eine englische Fassung in content/en.py
UI = []
for m in re.finditer(r"\bt\(('(?:[^'\\]|\\.)*'), ('(?:[^'\\]|\\.)*')\)", rd('src/app.js')):
    x = eval(m.group(2))
    if x and x not in UI: UI.append(x)
UI += ['Speichern ist in diesem Browser nicht möglich.', 'Route', 'Sprache', 'Literatur', 'Schreiben', 'Ich']
import j12_wort as JW, j12_gram as JG, j12_texte as JT, j12_schreiben as JS, ui2
import j34_wort, j34_gram, j34_texte, j34_schreiben, krimi  # Jahr 3 und 4: hängen an die Listen oben an
data['en'] = {**en.table(data), **ui2.UI1, **ui2.UI}
fehlt = [u for u in UI if u not in ui2.UI1 and u not in ui2.UI]
if fehlt: raise SystemExit('Englisch fehlt für: ' + ' | '.join(fehlt))
for de, x in JW.EN.items():
    if data['en'].get(de, x) != x: print('  zwei Übersetzungen:', de, '|', data['en'][de], '|', x)
    data['en'].setdefault(de, x)
# Ausbau Jahr 1 und 2: immer hinten anhängen, damit gespeicherte Lernstände gültig bleiben
for k, v in (('packs', JW.PACKS), ('gram', JG.TOPICS), ('not', JG.NOTIONS), ('fig', JG.FIGURES), ('txt', JT.TEXTES), ('suj', JS.SUJETS)): data[k] = data[k] + v
data['krimi'] = krimi.FOLGEN
data['forms'] = JS.FORMES; data['livres'] = JS.LIVRES
data['check'] = dict(data['check'], **{'f_' + f['id']: f['steps'] for f in JS.FORMES})
FONT = ''.join('@font-face{font-family:"Atkinson Hyperlegible";font-weight:%d;font-display:swap;src:url(fonts/atkinson-hyperlegible-latin-%d-normal.woff2) format("woff2")}' % (w, w) for w in (400, 700))
def page(pwa):
    d = dict(data, legal=1) if pwa else data
    js = json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return ('<!DOCTYPE html>\n<html lang="de"' + (' data-pwa="1"' if pwa else '') + '><head><meta charset="utf-8"><title>Sentier Romand</title>\n'
     '<meta name="claude:search" content="Sentier Romand is a French learning app for students at the Collège de Genève who did not grow up with French. It trains vocabulary, grammar, verbs, literary analysis and essay writing for four school years, with quizzes, spaced repetition and practice exams. Explanations in German, English or simple French.">\n'
     '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n<meta name="description" content="Französisch für das Collège de Genève: Wortschatz, Grammatik, Literatur und Dissertation für Schülerinnen und Schüler, die nicht mit Französisch aufgewachsen sind.">\n'
     + ('<link rel="manifest" href="manifest.json"><link rel="icon" href="icon.svg"><link rel="apple-touch-icon" href="icon-192.png"><meta name="theme-color" content="#0a5470">\n' if pwa else '')
     + '<style>' + FONT + rd('src/app.css') + '</style></head><body style="padding-top:env(safe-area-inset-top,0px)"><div id="app"></div>\n<script type="application/json" id="data">' + js + '</script>\n<script>' + rd('src/core.js') + '</script>\n<script>' + rd('src/app.js') + '</script></body></html>\n')
os.makedirs(os.path.join(R, 'dist'), exist_ok=True)
import shutil; shutil.copytree(os.path.join(R, 'fonts'), os.path.join(R, 'dist/fonts'), dirs_exist_ok=True)
for p, v in (('index.html', 1), ('dist/index.html', 0)):
    open(os.path.join(R, p), 'w', encoding='utf-8').write(page(v))
json.dump(data, open(os.path.join(R, 'dist/data.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print('OK', os.path.getsize(os.path.join(R, 'index.html')) // 1024, 'KB')
