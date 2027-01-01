"""Version 0.5: Belohnungen, Krimi, Klasse gegen Klasse, Prüfer, Wörter per Foto (mit echter Texterkennung über lokalen Server)."""
import os, sys, json, threading, functools, http.server, datetime
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SH = os.environ.get('SHOTS'); N = [0, 0]
def ok(m, c):
    N[0 if c else 1] += 1
    if not c: print('  FEHLER', m)
class Hd(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8790), functools.partial(Hd, directory=R)); threading.Thread(target=srv.serve_forever, daemon=True).start()
DE = (' der ', ' die ', ' und ', ' nicht ', 'für ', 'Wörter', 'Übe', 'Folge', 'Zeichen', 'Farbe')
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); err = []
    def mk(y=1, h='de', url='http://127.0.0.1:8790/index.html', clock=None):
        c = b.new_context(viewport={'width': 390, 'height': 844}, locale='de-CH', service_workers='block'); g = c.new_page(); g.on('pageerror', lambda e: err.append(str(e)))
        if clock: g.clock.install(time=clock)
        g.goto(url); g.click(f'[data-h="{h}"]'); g.click(f'[data-y="{y}"]'); return g
    wide = lambda g, m: ok('Breite ' + m, g.evaluate('document.documentElement.scrollWidth') <= 390)
    shot = lambda g, n: SH and g.screenshot(path=f'{SH}/{n}.png')
    eng = lambda g, m: ok('Englisch ' + m + str([d for d in DE if d in g.inner_text('main')]), not [d for d in DE if d in g.inner_text('main')])
    def solve(g, good=True):
        q = g.inner_text('.q'); sol = g.evaluate("q=>{for(const f of SRApp.D.krimi)for(const x of f.q)if(x.q.replace(/___/g,'_____')===q)return x.a}", q); g.evaluate("([s,y])=>[...document.querySelectorAll('.opt')].find(b=>(b.textContent===s)===y).click()", [sol, good]); g.click('#nx')
    for h in ('de', 'en'):
        t0 = datetime.datetime(2027, 1, 4, 10); g = mk(1, h, clock=t0); g.click('[data-go="kr"]'); ok('nur Folge 1', len(g.query_selector_all('.li:not([disabled])')) == 1); wide(g, 'krimi')
        if h == 'en': eng(g, 'Krimi')
        g.click('[data-go="0"]'); g.click('#go'); [solve(g, False) for _ in range(4)]; ok('schlecht gelöst zählt nicht', not g.evaluate('SRApp.S().kr.done[0]')); g.click('#nx')
        for i in range(8):
            if i: g.click('[data-go="%d"]' % i)
            wide(g, 'Folge'); eng(g, 'Folge') if h == 'en' and i == 0 else None
            g.click('#go'); [solve(g) for _ in range(4)]; ok('Hinweis', g.is_visible('.now')); wide(g, 'Hinweis'); g.click('#nx')
            if i < 7:
                ok('Folge %d gesperrt' % (i + 2), g.query_selector('[data-go="%d"][disabled]' % (i + 1)) is not None)
                if i == 0 and h == 'de': g.evaluate("for(let i=0;i<7;i++)SRApp.S().active[SR.addDays(SR.monday(SR.day()),i)]=1"); g.click('#bk'); g.click('[data-go="kr"]'); ok('Wochenziel öffnet Folge 2', g.query_selector('[data-go="1"]:not([disabled])') is not None); ok('nur eine', g.query_selector('[data-go="2"]:not([disabled])') is None)
                else: g.clock.set_fixed_time(t0 + datetime.timedelta(days=7 * (i + (h == 'en')))); g.click('#bk'); g.click('[data-go="kr"]')
        ok('8 Hinweise', len(g.query_selector_all('ol.st li')) == 8); shot(g, 'k_ende'); g.click('#bk'); ok('gelöst', g.is_visible('text=Fall gelöst') or g.is_visible('text=Case solved')); g.click('[data-go="vs"]'); g.click('[data-go="rew"]'); ok('Krimi-Karte frei', g.query_selector('.rw button:last-child:not([disabled])') is not None)
        g.click('.rw >> nth=2 >> button >> nth=4'); shot(g, 'k_karte'); wide(g, 'Belohnungen'); eng(g, 'Belohnungen') if h == 'en' else None; g.context.close()
    # Belohnungen: jede Farbe, jedes Zeichen, jede Karte
    g = mk(2); g.evaluate("()=>{const s=SRApp.S();s.xp=6000;for(let i=0;i<21;i++)s.net[i]=1;s.won={a:1,h:1};for(let i=0;i<12;i++)s.active['2026-11-'+(10+i)]=1;for(let i=0;i<8;i++)s.kr.done[i]=1}"); g.click('[data-go="vs"]'); ok('16/16', g.is_visible('text=16/16')); g.click('#rw')
    for i in range(16): g.click('[data-r="%d"]' % i); ok('gewählt %d' % i, g.get_attribute('[data-r="%d"]' % i, 'aria-pressed') == 'true')
    for i in (12, 13, 14, 15): g.click('[data-r="%d"]' % i); g.evaluate('scrollTo(0,0)'); shot(g, 'k_m%d' % i)
    g.reload(); ok('bleibt gespeichert', g.evaluate("document.documentElement.dataset.c") == 'd'); g.evaluate("SRApp.go('jouer')"); ok('nur einmal gemeldet', not g.is_visible('text=Neu freigeschaltet')); g.context.close()
    # Klasse gegen Klasse: nachgebauter Server mit denselben Regeln
    db = {}; state = {'s': 200}
    def api(r):
        if r.request.method == 'OPTIONS': return r.fulfill(status=200, headers={'access-control-allow-origin': '*', 'access-control-allow-headers': '*'})
        H = {'access-control-allow-origin': '*'}; d = json.loads(r.request.post_data or '{}')
        if state['s'] != 200: return r.abort() if state['s'] == 0 else r.fulfill(status=state['s'], headers=H, json={'message': state.get('m', 'x')})
        if 'sr_match_add' in r.request.url: k = (d['p_code'], d['p_dev']); db.setdefault(k, [d['p_side'], 0]); db[k][1] = max(db[k][1], min(30, d['p_n']))
        z = [[sum(v[1] for k, v in db.items() if k[0] == d['p_code'] and v[0] == s), sum(1 for k, v in db.items() if k[0] == d['p_code'] and v[0] == s)] for s in (0, 1)]
        r.fulfill(status=200, headers=H, json={'side': db.get((d['p_code'], d.get('p_dev')), [None])[0], 'now': z, 'last': [[4, 2], [6, 2]]})
    def team(h, side, code=None):
        g = mk(1, h); g.context.route('https://supabase.arndt-software.de/**', api); g.click('[data-go="vs"]'); g.click('[data-go="match"]'); g.click(f'[data-t="{side}"]'); ok('ohne Code geht nichts', g.evaluate('SRApp.S().team') is None)
        if code: g.fill('#cd', code.lower())
        else: g.click('#nw')
        g.click(f'[data-t="{side}"]'); g.wait_for_selector('.duo'); return g
    a = team('de', 0); code = a.inner_text('#code'); c = team('en', 1, code); eng(c, 'Team'); ok('gleicher Code', c.inner_text('#code') == code)
    a.click('#pl'); a.click('[data-go=".5"]'); k = 0
    while not a.query_selector('#ag') and k < 20:
        a.wait_for_selector('[data-s],#ag', timeout=6000); k += 1
        if a.query_selector('#ag'): break
        a.click('[data-s] .c >> nth=0', force=True); sol = a.evaluate("()=>{const q=document.querySelector('.q').textContent;return null}"); a.click('.opt >> nth=0'); a.click('#nx')
    n = a.evaluate('SRApp.S().tc?SRApp.S().tc.n:0'); a.evaluate("()=>{const s=SRApp.S();s.tc={d:SR.day(),n:9}}"); a.click('#bk'); a.click('[data-go="match"]'); a.wait_for_selector('.duo'); ok('Stand 9', '9' in a.inner_text('.s0 .pct')); ok('letzte Woche', a.is_visible('text=4 : 6')); shot(a, 'k_team'); wide(a, 'Team')
    c.click('#bk'); c.click('[data-go="match"]'); c.wait_for_selector('.duo'); ok('Gegner sieht es', c.inner_text('.s0 .pct') == '9')
    for s, m, x in ((404, 'x', 'noch nicht eingerichtet'), (400, 'full', 'schon 80'), (0, '', 'Keine Verbindung')): state.update(s=s, m=m); a.click('#bk'); a.click('[data-go="match"]'); a.wait_for_selector('#ms .fb'); ok(x, x in a.inner_text('#ms'))
    a.click('#lv'); ok('verlassen', a.evaluate('SRApp.S().team') is None); state['s'] = 200; a.goto('http://127.0.0.1:8790/index.html#k=' + code); a.reload(); ok('Link', a.input_value('#cd') == code); a.context.close(); c.context.close()
    # Prüfer ohne KI (jeder Text) und mit KI, Ausfall und Limit
    g = mk(1)
    def talk(g, n=6):
        for i in range(n): g.wait_for_selector('#ja'); g.fill('#ja', 'Le poète <b>parle</b> de la mort.'); g.click('#jf .btn.p')
    first = True
    for y in (1, 2, 3, 4):
        g.click('[data-n="ecrire"]'); g.click(f'[data-y="{y}"]'); g.click('[data-go="jg"]')
        for i in range(len(g.query_selector_all('.li'))):
            g.click(f'.li >> nth={i}')
            if first: ok('fragt zuerst', g.is_visible('#n')); g.click('#n'); first = False
            talk(g); ok('Abschluss ohne KI', g.is_visible('text=Vergleiche mit dieser Analyse') and len(g.query_selector_all('.chat .ex')) == 6 and len(g.query_selector_all('.chat details')) == 2); wide(g, 'Prüfer'); g.click('#end')
    shot(g, 'k_pr'); g.click('[data-n="moi"]'); g.click('#aic'); ok('KI erlaubt', g.evaluate('SRApp.S().ai') == 'yes'); seen = []; mode = {'m': 'ok'}
    def ki(r):
        H = {'access-control-allow-origin': '*', 'access-control-allow-headers': '*'}
        if r.request.method == 'OPTIONS': return r.fulfill(status=200, headers=H)
        d = json.loads(r.request.post_data); seen.append(d)
        if mode['m'] == '429': return r.fulfill(status=429, headers=H, json={'error': 'limit'})
        if mode['m'] == 'aus' and len(seen) > 2: return r.fulfill(status=502, headers=H, json={'error': 'llm'})
        r.fulfill(status=200, headers=H, json={'good': 'Gut <i>x</i>', 'better': 'Mehr Zitate', 'phrase': 'Le poète suggère'} if d['finish'] else {'reply': f'Intéressant. Question {len(seen)} ?', 'fix': 'Le poète parle de la mort.', 'hint': 'Tipp'})
    g.context.route('https://supabase.arndt-software.de/functions/**', ki); g.click('[data-n="ecrire"]'); g.click('[data-go="jg"]'); g.click('.li >> nth=0'); talk(g); g.wait_for_selector('text=Das war gut'); shot(g, 'k_ki'); wide(g, 'KI')
    ok('6 Aufrufe, letzter Abschluss', len(seen) == 6 and seen[-1]['finish'] and not seen[0]['finish']); ok('kein HTML', g.query_selector('.chat b b, .chat i, #bil i') is None); ok('keine Namen übertragen', set(seen[0]) == {'dev', 'lang', 'work', 'text', 'messages', 'finish'}); ok('Text dabei', len(seen[0]['text']) > 50); g.click('#end')
    for m, x in (('429', 'Tageslimit'), ('aus', 'festen Fragen')): mode['m'] = m; seen.clear(); g.click('[data-n="ecrire"]'); g.click('[data-go="jg"]'); g.click('.li >> nth=0'); talk(g); g.wait_for_selector('text=Vergleiche mit'); ok(x, g.is_visible(f'text={x}')); g.click('#end')
    g.click('[data-n="litt"]'); g.click('[data-go^="t:"] >> nth=0'); g.click('[data-go="j"]'); ok('vom Text aus', g.is_visible('#ja')); g.click('#bk'); ok('zurück zum Text', g.is_visible('[data-go="j"]'))
    # Wörter per Foto
    F = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; L = [('le fleuve', 'der Fluss'), ('la rive', 'das Ufer'), ("l'étranger", 'der Fremde'), ('se souvenir', 'sich erinnern'), ('la forêt', 'der Wald')]
    im = Image.new('RGB', (1200, 800), 'white'); d = ImageDraw.Draw(im); f = ImageFont.truetype(F, 44)
    for i, (x, y) in enumerate(L): d.text((70, 80 + i * 110), x, font=f, fill='black'); d.text((680, 80 + i * 110), y, font=f, fill='black')
    im.rotate(1.2, fillcolor='white', resample=Image.BICUBIC).save('/tmp/liste.png')
    im = Image.new('RGB', (1300, 600), 'white'); d = ImageDraw.Draw(im)
    for i, x in enumerate(['Le narrateur marchait dans la forêt', 'sombre. Soudain, un étranger surgit', 'devant lui et murmura son prénom.']): d.text((60, 80 + i * 90), x, font=f, fill='black')
    im.save('/tmp/seite.png')
    g.click('[data-n="moi"]'); g.click('[data-go="mine"]'); g.click('#ml'); wide(g, 'Liste'); g.set_input_files('#ph', '/tmp/liste.png'); g.wait_for_function("document.getElementById('ls').value.includes('=')||/keine|Keine|nicht/.test(document.getElementById('ps').textContent)", timeout=120000)
    v = g.input_value('#ls'); hit = sum(f'{x} = {y}' in v.replace('’', "'") for x, y in L); print('  Foto-Liste:', v.replace('\n', ' | ')); ok('Foto-Liste %d/5' % hit, hit >= 4); shot(g, 'k_foto'); g.click('#ad'); ok('übernommen', g.evaluate('SRApp.S().mine.length') >= 4)
    g.click('#ml'); g.set_input_files('#ph', '/tmp/seite.png'); g.wait_for_selector('[data-w]', timeout=120000); w = [x.inner_text() for x in g.query_selector_all('[data-w]')]; print('  Foto-Seite:', w); ok('Wörter', {'narrateur', 'forêt', 'étranger', 'sombre'} <= set(w)); g.click('[data-w="narrateur"]'); g.click('[data-w="murmura"]'); v = g.input_value('#ls'); ok('bekanntes Wort mit Bedeutung ' + v, 'le narrateur = ' in v and len(v.split('\n')[0]) > 16 and v.split('\n')[1] == 'murmura = '); shot(g, 'k_seite'); wide(g, 'Seite')
    g.click('#ad'); ok('Rest bleibt stehen', g.input_value('#ls').strip() == 'murmura ='); g.context.close()
    # Vorschau ohne Webseite: erklärt, was nicht geht; alter Stand läuft weiter
    e = mk(1, 'en', 'file://' + R + '/dist/index.html'); e.click('[data-go="vs"]'); e.click('[data-go="match"]'); ok('Vorschau Team', e.is_visible('text=only works on')); e.click('[data-n="moi"]'); e.click('[data-go="mine"]'); e.click('#ml'); ok('Vorschau ohne Foto', not e.is_visible('#ph')); eng(e, 'Liste')
    e.evaluate("localStorage.setItem('sentier_romand_v1', JSON.stringify({v:1,y:1,help:'de',goal:3,xp:500,cards:{'w:g1a:3':{b:4,due:'2027-01-01',n:2,w:0}},best:{},active:{},drafts:{},mine:[],lect:[],mat:null,name:'Lea',rec:[],net:{3:1},netBest:9,duels:{},dn:null}))"); e.reload(); e.evaluate("SRApp.go('krimi')"); ok('Stand 0.4', e.evaluate("SRApp.S().xp===500&&SRApp.S().net[3]===1&&SRApp.S().kr.open===1&&SRApp.S().cards['w:g1a:3'].b===4"))
    ok('JS-Fehler ' + str(err[:3]), not err); b.close()
print(f'Version 0.5: {N[0]} OK, {N[1]} Fehler'); sys.exit(bool(N[1]))
