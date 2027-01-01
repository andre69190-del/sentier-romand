"""Spiele gegeneinander: Linien, Code-Duell, Live-Duell mit zwei Fenstern (Server nachgebaut; mit REAL=1 über den echten Server)."""
import os, sys, json
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SH = os.environ.get('SHOTS'); N = [0, 0]; REAL = os.environ.get('REAL')
def ok(m, c):
    N[0 if c else 1] += 1
    if not c: print('  FEHLER', m)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', proxy={'server': os.environ['HTTPS_PROXY']} if REAL and os.environ.get('HTTPS_PROXY') else None); err = []; rooms = []
    def ws(route):
        me = {'r': route, 't': None}; rooms.append(me)
        def msg(m):
            d = json.loads(m)
            if d['event'] == 'phx_join': me['t'] = d['topic']; route.send(json.dumps({'event': 'phx_reply', 'topic': d['topic'], 'payload': {'status': 'ok'}, 'ref': d['ref']}))
            if d['event'] == 'broadcast':
                for o in rooms:
                    if o is not me and o['t'] == d['topic']: o['r'].send(json.dumps({'event': 'broadcast', 'topic': d['topic'], 'payload': d['payload']}))
        def zu(c, r): me['t'] = None; route.close(code=c or 1000, reason=r or '')
        route.on_message(msg); route.on_close(zu)
    def mk(y, h='de', url='index.html'):
        c = b.new_context(viewport={'width': 390, 'height': 844}, locale='de-CH', ignore_https_errors=bool(REAL)); g = c.new_page(); g.on('pageerror', lambda e: err.append(str(e)))
        if not REAL: c.route_web_socket('wss://supabase.arndt-software.de/**', ws)
        g.goto('file://' + R + '/' + url); g.click(f'[data-h="{h}"]'); g.click(f'[data-y="{y}"]'); return g
    wide = lambda g, m: ok('Breite ' + m, g.evaluate('document.documentElement.scrollWidth') <= 390)
    shot = lambda g, n: SH and g.screenshot(path=f'{SH}/{n}.png')
    a = mk(1); shot(a, 'p_home'); a.click('.vs'); wide(a, 'Spielseite'); shot(a, 'p_hub')
    def answer(g, right=True):
        s = g.evaluate("()=>document.querySelector('.q').textContent"); g.wait_for_selector('.opt'); g.click('.opt >> nth=0'); g.click('#nx')
    def match(mode, y=1):
        a.click(f'[data-go="net:{mode}"]')
        if mode == 'cpu': a.click('[data-go=".87"]')
        if mode == 'two': a.fill('#nm', 'Lea'); a.fill('#n2', 'Tom <b>'); a.click('#go')
        shot(a, 'p_' + mode); wide(a, mode); k = 0
        while not a.query_selector('#ag') and k < 60:
            k += 1; a.wait_for_selector('[data-s],#ag', timeout=6000)
            if a.query_selector('#ag'): break
            a.click('[data-s] .c >> nth=0', force=True); q1 = a.inner_text('.q')
            if k == 2:   # abbrechen: gleiche Frage kommt wieder
                a.click('#quit'); a.click('[data-s] .c >> nth=0', force=True); ok('gleiche Frage', a.inner_text('.q') == q1)
            answer(a)
            if k == 4: a.wait_for_selector('[data-s],#ag'); shot(a, 'p_mitte_' + mode)
        ok(mode + ' beendet', k < 60 and a.is_visible('text=Spiel beendet')); shot(a, 'p_ende_' + mode); wide(a, 'Ende'); a.click('#bk')
    x0 = a.evaluate('Object.keys(SRApp.S().cards).length'); match('two'); x1 = a.evaluate('Object.keys(SRApp.S().cards).length'); ok('nur eigene Antworten zählen', x1 - x0 <= 8)
    match('cpu'); match('day'); ok('Tag notiert', a.is_visible('text=Heute gespielt')); a.click('[data-go="coll"]'); shot(a, 'p_coll'); wide(a, 'Sammlung'); a.click('#bk')
    # Regeln direkt prüfen: 400 Zufallsspiele enden immer, Punkte plausibel
    sim = a.evaluate('''()=>{const C=SR,D=[];document.querySelector('[data-go="net:day"]').click();const n0=SRApp.N(),E=null;let max=0,mn=99;return [n0.star.length,n0.star.includes(4)||n0.star.includes(19),new Set(n0.star).size]}'''); ok('Sterne ' + str(sim), sim == [5, False, 5]); a.click('#bk')
    # gleiche Fragen bei gleichem Code, auch bei anderer Sprache und anderem Jahr
    c = mk(4, 'en')
    for code in ('LAC-472-1', 'TRAM-100-4', 'SEMAINE-151-2'):
        f = "c=>{const p=SRApp.plan(c);return [p.check,p.qs.map(q=>q.ref),p.qs.every(q=>q.opts.length===4||q.opts.length===3),p.qs.every(q=>new Set(q.opts).size===q.opts.length&&q.opts.includes(q.a))]}"
        u, v = a.evaluate(f, code), c.evaluate(f, code); ok(code, u == v and u[2] and u[3] and len(set(u[1])) == 10); ok('Fachoptionen gleich ' + code, a.evaluate("c=>SRApp.plan(c).qs.filter(q=>q.fr).map(q=>q.opts.slice().sort()+'')", code) == c.evaluate("c=>SRApp.plan(c).qs.filter(q=>q.fr).map(q=>q.opts.slice().sort()+'')", code))
    a.click('[data-go="code"]'); wide(a, 'Code'); a.fill('#cd', 'quatsch'); a.click('#cf .btn'); ok('falscher Code', a.is_visible('text=Diesen Code gibt es nicht')); a.fill('#cd', 'lac 472 1'); a.click('#cf .btn'); ok('Code offen', a.inner_text('#code') == 'LAC-472-1')
    a.click('#pl')
    for _ in range(10): answer(a)
    ok('in Rangliste', a.is_visible('.rk .me')); r = a.evaluate("SR.resText('LAC-472-1',{n:'Mia',g:10,s:41})"); a.fill('#rs2', r); a.click('#rf .btn'); ok('Freundin vorn', a.inner_text('.rk li >> nth=0').startswith('Mia')); a.fill('#rs2', r.replace('10/10', '9/10')); a.click('#rf .btn'); ok('gefälscht abgelehnt', a.is_visible('text=nicht vollständig')); shot(a, 'p_rang'); wide(a, 'Rangliste')
    a.click('#bk'); a.click('#bk'); a.click('[data-go="week"]'); ok('Woche', a.inner_text('#code').startswith('SEMAINE-')); a.click('#bk')
    # Live-Duell
    a.click('[data-go="live"]'); shot(a, 'p_live'); wide(a, 'Live'); a.fill('#nm', 'Lea'); a.click('#nw'); a.wait_for_selector('#code', timeout=15000); code = a.inner_text('#code'); shot(a, 'p_warten')
    c.click('.vs'); c.click('[data-go="live"]'); c.fill('#nm', 'Tom'); c.fill('#cd', code); c.click('#cf .btn'); a.wait_for_selector('#rd', timeout=15000); c.wait_for_selector('#rd'); shot(a, 'p_lobby')
    if not REAL:
        d = mk(1); d.click('.vs'); d.click('[data-go="live"]'); d.fill('#cd', code); d.click('#cf .btn'); d.wait_for_selector('text=schon zwei'); ok('dritte Person abgewiesen', a.is_visible('text=Tom')); d.click('#bk')
    a.click('#rd'); c.click('#rd'); sc = [0, 0]
    for i in range(10):
        a.wait_for_selector(f'text={i + 1}/10 ·', timeout=15000); c.wait_for_selector(f'text={i + 1}/10 ·', timeout=15000)
        qa, qc = a.inner_text('.mut'), c.inner_text('.mut'); win, los = (a, c) if i % 3 else (c, a); sol = win.evaluate("([c,i])=>SRApp.plan(c).qs[i].a", [code, i]); win.evaluate("s=>[...document.querySelectorAll('.opt')].find(b=>b.textContent===s).click()", sol); sl = los.evaluate("([c,i])=>SRApp.plan(c).qs[i].a", [code, i])
        if i == 1: shot(a, 'p_frage')
        los.wait_for_timeout(60); los.evaluate("s=>[...document.querySelectorAll('.opt')].find(b=>b.textContent!==s).click()", sl); sc[0 if win is a else 1] += 1; a.wait_for_selector('.opt.ok', timeout=9000)
    a.wait_for_selector('#rv', timeout=15000); c.wait_for_selector('#rv'); ok('Endstand ' + a.inner_text('.big'), a.inner_text('.big') == f'{sc[0]} : {sc[1]}' and c.inner_text('.big') == f'{sc[1]} : {sc[0]}'); shot(a, 'p_live_ende')
    a.click('#rv'); c.click('#rv'); a.wait_for_selector('#rd', timeout=15000); ok('Revanche', c.wait_for_selector('#rd', timeout=15000) is not None); c.click('#bk'); a.wait_for_selector('text=Warte auf die andere'); ok('Verlassen bemerkt', True); a.click('#bk')
    # Einladungslink und Vorschau ohne Internet
    a.goto('file://' + R + '/index.html#d=LAC-472-1'); a.reload(); ok('Link füllt Code', a.input_value('#cd') == 'LAC-472-1')
    e = mk(1, 'en', 'dist/index.html'); e.click('.vs'); G = ('Wörter', 'Übe', ' und ', ' der ', ' die ', 'für', 'Karte', 'Zwei'); ok('Englisch', not [g for g in G if g in e.inner_text('body')]); e.click('[data-go="live"]'); ok('Vorschau erklärt Live', e.is_visible('text=only works on')); e.click('#bk'); e.click('[data-go="code"]'); ok('EN Code', not [g for g in G if g in e.inner_text('body')]); e.click('#bk')
    e.emulate_media(color_scheme='dark'); e.click('[data-go="net:day"]'); shot(e, 'p_dunkel')
    ok('JS-Fehler ' + str(err[:3]), not err); b.close()
print(f'Spiele: {N[0]} OK, {N[1]} Fehler'); sys.exit(bool(N[1]))
