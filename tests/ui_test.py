import os, sys, json
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SH = os.environ.get('SHOTS'); N = [0, 0]
def ok(m, c):
    N[0 if c else 1] += 1
    if not c: print('  FEHLER', m)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); c = b.new_context(viewport={'width': 390, 'height': 844}, locale='de-CH'); pg = c.new_page(); err = []
    pg.on('pageerror', lambda e: err.append(str(e))); pg.goto('file://' + R + '/dist/index.html'); shot = lambda n: SH and pg.screenshot(path=f'{SH}/{n}.png')
    wide = lambda m: ok('Breite ' + m, pg.evaluate('document.documentElement.scrollWidth') <= 390)
    def play(right=True, lim=60):
        while pg.query_selector('#quit') and lim:
            lim -= 1
            q = pg.query_selector('#ok')
            if q: q.click(); continue
            if pg.query_selector('.opt'):
                pg.click('.opt >> nth=0')
            elif pg.query_selector('#in'): pg.fill('#in', 'xyz'); pg.click('#f .btn.p')
            elif pg.query_selector('#pool'):
                while pg.query_selector('#pool button'): pg.click('#pool button >> nth=0')
                pg.click('#chk')
            if pg.query_selector('#nx'): pg.click('#nx')
        return lim
    shot('0_intro'); pg.click('[data-y="1"]'); ok('Startseite', pg.is_visible('text=Route durch Genf')); wide('home'); shot('1_home')
    pg.click('text=Startcheck machen'); ok('Check', play() > 0); ok('Ergebnis', pg.is_visible('text=Zur Route')); pg.click('#end')
    ids = pg.evaluate('SRApp.D.packs.map(p=>[p.id,p.y])')
    for i, y in ids:
        pg.click(f'[data-y="{y}"]'); pg.click(f'[data-go="p:{i}"]'); wide(i)
        for m in ('learn', 'quiz', 'ear', 'type', 'build', 'dict'):
            pg.click(f'[data-go="{m}"]')
            if i == 'g1a': shot('2_' + m); wide(m)
            ok(i + m, play() > 0); pg.click('#end')
        if i == 'g1a': shot('2_pack')
        pg.click('#bk')
    ALL = '''()=>{const D=SRApp.D,r=[],B=[];D.packs.forEach(p=>p.words.forEach((_,i)=>['fr','to','ear','type'].forEach(k=>r.push(['w:'+p.id+':'+i,k]))));D.gram.forEach(g=>g.items.forEach((_,i)=>r.push(['g:'+g.id+':'+i])));D.fig.forEach((_,i)=>r.push(['f:'+i]));D.not.forEach((_,i)=>r.push(['n:'+i]));D.epo.forEach((_,i)=>{r.push(['e:'+i]);r.push(['e:'+i,'id'])});D.verb.forEach((_,i)=>[2,3,4,5,6,7,8,9].forEach(c=>r.push(['v:'+i+':'+c])));r.forEach(x=>{const q=SRApp.mk(x[0],x[1]);if(!q||!q.a||(q.k==='mc'&&(q.opts.length<3||new Set(q.opts).size!==q.opts.length||!q.opts.includes(q.a)))||(q.k==='type'&&!SR.check(q.a,q.a).ok))B.push(x)});return [r.length,B]}'''
    for h in ('de', 'en', 'fr'):
        pg.evaluate('h=>{SRApp.S().help=h}', h); bad = pg.evaluate(ALL); ok(h + ' alle Fragen ' + str(bad[1][:4]), not bad[1])
    print('  geprüfte Fragen je Sprache:', bad[0]); pg.evaluate("SRApp.S().help='de'")
    for y in (1, 2, 3, 4):
        pg.click('[data-n="langue"]'); pg.click(f'[data-y="{y}"]'); wide('langue')
        for i in range(len(pg.query_selector_all('section >> nth=0 >> [data-go]:visible'))):
            pg.click(f'section >> nth=0 >> [data-go] >> nth={i}'); pg.click('#st'); ok('Thema', play() > 0); pg.click('#end'); pg.click('#bk')
        pg.click('[data-n="litt"]'); wide('litt')
        for t in pg.evaluate('SRApp.D.txt.filter(t=>t.y===%d).map(t=>t.id)' % y):
            pg.click(f'[data-go="t:{t}"]'); wide(t); shot('4_' + t) if t in ('demain', 'candide') else None
            for m in 'qa': pg.click(f'[data-go="{m}"]'); ok(t + m, play() > 0); pg.click('#end')
            for m in 'mo': pg.click(f'[data-go="{m}"]'); wide(m); pg.click('#bk')
            pg.click('#bk')
        for m in ('f', 'n', 'e'): pg.click(f'[data-go="{m}"]'); ok('litt ' + m, play() > 0); pg.click('#end')
        for m in ('nl', 'el', 'r'): pg.click(f'[data-go="{m}"]'); wide(m); pg.click('#bk')
        pg.click('[data-n="ecrire"]'); wide('ecrire')
        for s in pg.evaluate('SRApp.D.suj.filter(t=>t.y===%d)' % y):
            pg.click(f'[data-go="s:{s["id"]}"]'); wide(s['id']); shot('5_sujet') if s['id'] == 'progres' else None
            pg.click('[data-go="prob"]'); play(); pg.click('#end')
            for m in ('plan', 'intro', 'para'):
                pg.click(f'[data-go="{m}"]')
                if s['id'] == 'tel' and m == 'intro': shot('5_order')
                for x in s[m]: pg.evaluate('(x)=>[...document.querySelectorAll("[data-p]")].find(b=>b.textContent===x).click()', x)
                ok('ordnen', pg.is_visible('text=Ohne Fehler')); pg.click('#end')
            pg.click('[data-go="concl"]'); pg.click('#bk'); pg.click('#bk')
    for y in (1, 3, 4, 2):
        pg.click('[data-n="ecrire"]'); pg.click(f'[data-y="{y}"]')
        for f in pg.evaluate('SRApp.D.forms.filter(t=>t.y===%d)' % y):
            pg.click(f'[data-go="f:{f["id"]}"]'); wide(f['id']); pg.click('summary'); wide(f['id'] + ' Modell')
            if f['id'] == 'resume': shot('6_forme')
            if f['oral']: pg.click('#tm'); ok('5 Minuten', pg.inner_text('#clk') in ('5:00', '4:59', '0:05:00', '0:04:59', '20:00', '19:59', '0:20:00', '0:19:59'))
            pg.click('#w'); wide('schreiben ' + f['id']); pg.fill('#ed', 'mot ' * 45); pg.click('#an'); shot('6_write') if f['id'] == 'resume' else None
            pg.click('#bk'); pg.click('#bk'); ok('Haken ' + f['id'], '✓' in pg.inner_text(f'[data-go="f:{f["id"]}"]'))
    pg.click('[data-n="langue"]'); pg.click('[data-go="mix"]'); ok('gemischt', play() > 0); pg.click('#end')
    pg.click('[data-n="litt"]'); pg.click('[data-go="lect"]'); wide('lect'); shot('6_lect'); pg.click('[data-go="v:Phèdre"]'); pg.fill('#lo', 'Fort <b>et</b> triste.'); wide('fiche'); shot('6_fiche'); pg.click('#bk'); pg.click('[data-go="v:Phèdre"]'); ok('Notiz bleibt', pg.input_value('#lo') == 'Fort <b>et</b> triste.'); pg.click('#bk')
    pg.click('[data-go="new"]'); pg.click('#bk'); ok('leeres Blatt weg', pg.evaluate('SRApp.S().lect.length') == 1)
    pg.click('[data-go="l:0"]'); pg.click('#dl'); pg.click('#dl'); ok('gelöscht', pg.evaluate('SRApp.S().lect.length') == 0); pg.click('#bk')
    pg.click('[data-n="home"]'); ok('Jahresleiste', len(pg.query_selector_all('.yb button')) == 4 and pg.inner_text('.yb').count('6/10') == 1 and '/128' in pg.inner_text('.yb')); shot('6_home2')
    pg.click('[data-n="ecrire"]'); pg.click('[data-go="free"]'); pg.fill('#ed', "Tout d'abord, ça montre que la liberté est importante. Cependant, <b>il</b> faut nuancer cette idée, car la société impose des règles à tous les citoyens."); pg.click('#an'); ok('Hinweise', pg.is_visible('text=Umgangssprachlich')); wide('Schreiben'); shot('6_write'); pg.click('#bk')
    pg.click('[data-go="mw"]'); pg.click('.opt >> nth=0'); pg.fill('#ed', 'Mein Entwurf bleibt.'); ok('Timer', pg.inner_text('#clk').startswith('3:59') or pg.inner_text('#clk') == '4:00:00'); pg.reload(); pg.click('[data-n="ecrire"]'); pg.click('[data-go="mat"]'); ok('Entwurf nach Neuladen', pg.input_value('#ed') == 'Mein Entwurf bleibt.'); pg.click('#fi'); ok('beendet', pg.evaluate('SRApp.S().mat') is None); pg.click('#bk')
    pg.click('[data-go="mo"]'); pg.click('#qs'); wide('oral'); pg.click('#bk')
    pg.click('[data-n="home"]'); pg.click('[data-go="exam"]'); shot('7_exam'); ok('Prüfung', play() > 0); ok('Lösungen', pg.is_visible('text=Lösungen')); shot('7_res'); pg.click('#end')
    pg.click('[data-n="moi"]'); wide('moi'); shot('8_moi'); pg.click('[data-go="mine"]'); pg.fill('#mw', 'le <i>test</i>'); pg.fill('#mm', 'der Test'); pg.click('#mf .btn'); ok('escape', pg.is_visible('text=le <i>test</i>')); pg.click('#mq'); play(); pg.click('#end'); pg.click('#bk')
    pg.click('#bx'); code = pg.input_value('#bak'); pg.fill('#bak', 'quatsch'); pg.click('#bi'); ok('schlechter Code', pg.is_visible('text=nicht gültig')); pg.fill('#bak', code); pg.click('#bi'); ok('Sicherung', pg.evaluate('SRApp.S().mine.length') == 1)
    pg.click('[data-h="en"]'); shot('8_en'); G = ('Wörter', 'Übe', 'Jahr', ' und ', ' der ', ' die ', 'für', 'Schreib')
    for n in ('home', 'langue', 'litt', 'ecrire', 'moi'):
        pg.click(f'[data-n="{n}"]'); wide('en ' + n); tx = pg.inner_text('body'); ok('Deutsch in EN-Ansicht: ' + n, not [g for g in G if g in tx]); shot('8_en_' + n)
        if n in ('langue', 'litt', 'ecrire'):
            for i in range(len(pg.query_selector_all('[data-go]:visible'))):
                pg.locator('[data-go]:visible').nth(i).click(); tx = pg.inner_text('body'); ok(f'EN {n} {i} ' + str([g for g in G if g in tx]), not [g for g in G if g in tx]); wide(f'en {n} {i}')
                pg.click('#quit' if pg.query_selector('#quit') else '#bk')
    pg.click('[data-n="moi"]'); pg.click('[data-h="fr"]'); pg.click('[data-n="home"]'); ok('Französisch', pg.is_visible('text=Parcours dans Genève')); wide('fr')
    for n in ('langue', 'litt', 'ecrire', 'moi'): pg.click(f'[data-n="{n}"]'); wide('fr ' + n)
    pg.emulate_media(color_scheme='dark'); pg.click('[data-n="home"]'); shot('9_dark'); pg.set_viewport_size({'width': 1200, 'height': 850}); shot('9_wide')
    for y in (3, 4):
        pg.set_viewport_size({'width': 390, 'height': 844}); pg.click('[data-n="moi"]'); pg.click('[data-h="de"]'); pg.click('[data-n="litt"]'); pg.click(f'[data-y="{y}"]'); pg.click('[data-go="lect"]'); ok('Westschweiz', pg.is_visible('text=Westschweiz')); wide('lect3')
        pg.click('[data-go^="v:"] >> nth=0'); pg.click('#lm'); pg.click('#bk'); ok('Maturaliste', pg.is_visible('text=Maturaliste')); pg.click('#bk'); pg.click('[data-n="ecrire"]'); pg.click('[data-go="gd"]'); wide('guide'); shot('6_guide')
        ok('Liste im Guide', pg.evaluate("document.querySelectorAll('ul.st')[2].children.length") == y - 2); pg.click('#bk'); shot(f'6_ecrire{y}')
        pg.click('[data-n="home"]'); ok('Jahr ' + str(y), pg.inner_text('.yb').count('/128') == 1); pg.locator('.yb').scroll_into_view_if_needed(); shot(f'6_home{y}')
    pg.click('[data-n="moi"]'); pg.click('#bx'); code = pg.input_value('#bak'); pg.evaluate('SRApp.S().lect.length=0'); pg.fill('#bak', code); pg.click('#bi'); ok('Liste gesichert', pg.evaluate("SRApp.S().lect.filter(l=>l.m==='1').length") == 2)
    # Stand aus 0.1 muss unverändert weiterlaufen
    pg.evaluate("localStorage.setItem('sentier_romand_v1', JSON.stringify({v:1,y:2,help:'de',theme:'',goal:3,xp:77,cards:{'w:g1a:3':{b:4,d:'2027-01-01',w:0},'n:12':{b:2,d:'2026-12-01',w:1}},best:{},active:{},drafts:{stel:'Mein Text'},mine:[['le mot','das Wort']],mat:null}))")
    pg.reload(); pg.click('[data-n="moi"]'); st = pg.evaluate('SRApp.S()'); ok('Stand 0.1', st['xp'] == 77 and len(st['cards']) == 2 and st['drafts']['stel'] == 'Mein Text' and st['lect'] == [] and pg.is_visible('text=Neu in Version 0.3'))
    ok('JS-Fehler ' + str(err[:3]), not err); b.close()
print(f'Browser: {N[0]} OK, {N[1]} Fehler'); sys.exit(bool(N[1]))
