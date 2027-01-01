/* ---------- Gegeneinander spielen (Version 0.4) ----------
   Wird von build.py in src/app.js an der Stelle PLAY eingesetzt und nutzt dessen Funktionen.
   Linien von Genf: Idee „Linien verbinden“ aus BIOGLOW „Grüne Wege“. Live-Duell: Technik aus English Trail (Supabase Realtime, nichts wird gespeichert). */
function yOf(r) { var p = r.split(':'); return p[0] === 'g' ? gram[p[1]].y : p[0] === 'w' ? byId[p[1]].y : +(p[0] === 'f' ? D.fig[+p[1]][2] : p[0] === 'n' ? D.not[+p[1]][2] : D.epo[+p[1]][3]); }
function pool(k, y) {
  var o = [], up = function (n) { return +n <= y; };
  if (k === 'w') D.packs.forEach(function (x) { if (up(x.y)) x.words.forEach(function (_, i) { o.push('w:' + x.id + ':' + i); }); });
  if (k === 'g') D.gram.forEach(function (x) { if (up(x.y)) x.items.forEach(function (_, i) { o.push('g:' + x.id + ':' + i); }); });
  if (k === 'f') D.fig.forEach(function (x, i) { if (up(x[2])) o.push('f:' + i); });
  if (k === 'n') D.not.forEach(function (x, i) { if (up(x[2])) o.push('n:' + i); });
  if (k === 'e') D.epo.forEach(function (x, i) { if (up(x[3])) o.push('e:' + i); });
  return o;
}
/* Erst Neues, dann das, was am längsten her ist (wie im BIOGLOW-Quiz) */
function pickNew(a, n) { return C.shuffle(a).map(function (r) { return [r, S.rec.lastIndexOf(r)]; }).sort(function (x, y) { return x[1] - y[1]; }).slice(0, n).map(function (x) { return x[0]; }); }
function mix(k, y, n, f) { f = f || pickNew; var a = pool(k, y), now = f(a.filter(function (r) { return yOf(r) === y; }), Math.ceil(n * .7)); return now.concat(f(a.filter(function (r) { return now.indexOf(r) < 0; }), n - now.length)); }
var RANKS = [[0, 'Passager', 'Fahrgast'], [300, 'Habitué', 'Stammgast'], [1000, 'Contrôleur', 'Kontrolleur'], [2500, 'Conducteur', 'Lokführer'], [5000, 'Chef de ligne', 'Linienchef'], [10000, 'Légende du réseau', 'Legende des Netzes']];
function rank() { var i = 0; RANKS.forEach(function (r, j) { if (S.xp >= r[0]) i = j; }); return i; }
function rankBar() { var i = rank(), a = RANKS[i], n = RANKS[i + 1]; return '<div class="box"><p><b lang="fr">' + a[1] + '</b>' + (H() ? ' <span class="mut">' + E(a[2]) + '</span>' : '') + '</p><div class="bar"><b style="width:' + (n ? Math.round(100 * (S.xp - a[0]) / (n[0] - a[0])) : 100) + '%"></b></div><p class="sm mut">' + (n ? (n[0] - S.xp) + ' ' + t('points jusqu’au rang suivant', 'Punkte bis zum nächsten Rang') + K() + '<span lang="fr">' + n[1] + '</span>' : t('Rang le plus haut atteint.', 'Höchster Rang erreicht.')) + '</p></div>'; }
function nameOk() { var e = document.getElementById('nm'); if (e) { S.name = C.nick(e.value); save(); } return S.name || t('Moi', 'Ich'); }
function nameBox() { return '<div><label for="nm"><b>' + t('Votre surnom', 'Dein Spitzname') + '</b></label><input type="text" id="nm" maxlength="16" autocomplete="off" value="' + esc(S.name) + '"></div>'; }
function share(x) { var c = function () { (navigator.clipboard ? navigator.clipboard.writeText(x) : Promise.reject()).then(function () { toast(t('Copié', 'Kopiert')); }, function () { toast(x); }); }; if (navigator.share) navigator.share({ text: x }).catch(function (e) { if (e && e.name !== 'AbortError') c(); }); else c(); }
V.jouer = function () {
  cur = 'jouer';
  var n = Object.keys(S.net).length, dn = S.dn && S.dn.d === today();
  page(head(t('Jouer ensemble', 'Gegeneinander spielen'), home) + gain() + rankBar() + '<div>' + li('rew', t('Récompenses', 'Belohnungen'), REW.filter(has).length + '/' + REW.length + ' ' + t('débloquées', 'freigeschaltet')) + '</div><section><h2>' + t('Les lignes de Genève', 'Linien von Genf') + '</h2><p>' + t('Reliez les stations. Chaque bonne réponse agrandit votre ligne.', 'Verbinde Stationen. Jede richtige Antwort verlängert deine Linie.') + '</p><div>' + li('net:day', t('La carte du jour', 'Karte des Tages'), dn ? t('Fait aujourd’hui', 'Heute gespielt') + K() + S.dn.p + ' ' + t('points', 'Punkte') : t('Le même plan pour tout le monde', 'Für alle der gleiche Plan')) + li('net:cpu', t('Contre l’ordinateur', 'Gegen den Computer'), S.netBest ? t('Record', 'Rekord') + K() + S.netBest + ' ' + t('points', 'Punkte') : t('Trois niveaux', 'Drei Stufen')) + li('net:two', t('À deux sur un téléphone', 'Zu zweit an einem Handy'), t('Chacun son tour', 'Immer abwechselnd')) + li('coll', t('Ma collection de stations', 'Meine gesammelten Stationen'), n + '/' + NODES.length) + '</div></section><section><h2>' + t('Duels', 'Duelle') + '</h2><div>' + li('live', t('Duel en direct', 'Live-Duell'), t('Deux téléphones : le plus rapide marque le point', 'Zwei Handys: Wer schneller richtig antwortet, bekommt den Punkt')) + li('code', t('Duel par code', 'Duell mit Code'), t('Les mêmes 10 questions, chacun quand il veut', 'Gleiche 10 Fragen, jeder wann er will')) + li('week', t('Défi de la semaine', 'Wochen-Challenge'), t('Pour toute la classe, du lundi au dimanche', 'Für die ganze Klasse, Montag bis Sonntag')) + li('match', t('Classe contre classe', 'Klasse gegen Klasse'), t('Deux équipes gagnent des stations pendant une semaine', 'Zwei Teams sammeln eine Woche lang Stationen')) + '</div></section>');
  bindHead(); on('#rw', rewards); goes(function (x) { if (x === 'rew') return rewards(); if (x === 'match') return match(); if (x === 'live') return live(); if (x === 'code') return codeHub(); if (x === 'week') return board(C.weekCode(today(), year())); if (x === 'coll') return coll(); netSetup(x.slice(4)); });
};
/* ---------- Linien von Genf ---------- */
var NODES = [['CERN', 46, 50], ['Nations', 160, 42], ['Jardin botanique', 285, 52], ['Les Grottes', 92, 122], ['Cornavin', 185, 122], ['Pâquis', 268, 128], ['Jonction', 44, 200], ['Île Rousseau', 200, 196], ['Jet d’eau', 300, 206], ['Uni Dufour', 122, 224], ['Molard', 226, 262], ['Cologny', 356, 150], ['Parc La Grange', 344, 268], ['Plainpalais', 88, 290], ['Bastions', 158, 298], ['Cathédrale', 236, 326], ['Eaux-Vives', 318, 330], ['Les Bains', 36, 352], ['Musée d’art', 300, 398], ['Carouge', 104, 408], ['Bourg-de-Four', 206, 394]];
var EDGES = [[0, 1], [0, 3], [1, 2], [1, 4], [2, 5], [2, 11], [3, 4], [3, 6], [4, 5], [4, 7], [5, 7], [5, 8], [6, 9], [6, 17], [7, 9], [7, 10], [8, 10], [8, 11], [8, 12], [11, 12], [9, 13], [9, 14], [10, 14], [10, 15], [10, 16], [12, 16], [13, 14], [13, 17], [13, 19], [17, 19], [14, 15], [15, 18], [15, 20], [16, 18], [18, 20], [19, 20]];
var KIND = { w: ['M', 'Mots', 'Wörter'], g: ['G', 'Grammaire', 'Grammatik'], l: ['L', 'Littérature', 'Literatur'] }, N = null, ROUNDS = 8;
function netSvg(own, lines, o) {
  o = o || {}; var st = function (i) { return own[i]; };
  return '<svg class="net m-' + S.look.m + '" viewBox="0 0 390 440" role="group" aria-label="' + t('Plan des lignes', 'Linienplan') + '"><path class="lk" d="M390 0H330C300 60 330 100 300 150Q270 190 214 186L206 208Q262 214 290 236Q330 240 390 210z"/><path class="rv" d="M206 197Q150 200 122 190Q90 178 0 218"/>' +
    EDGES.map(function (e) { var a = NODES[e[0]], b = NODES[e[1]]; return '<path class="eg" d="M' + a[1] + ' ' + a[2] + 'L' + b[1] + ' ' + b[2] + '"/>'; }).join('') +
    lines.map(function (l) { var a = NODES[l[0]], b = NODES[l[1]]; return '<path class="ln p' + l[2] + '" d="M' + a[1] + ' ' + a[2] + 'L' + b[1] + ' ' + b[2] + '"/>'; }).join('') +
    NODES.map(function (n, i) { var w = st(i), go = o.free && o.free.indexOf(i) >= 0, star = o.star && o.star.indexOf(i) >= 0, k = o.kind && KIND[o.kind[i]], lb = n[0] + (k && w == null ? ', ' + t(k[1], k[2]) : '') + (star && w == null ? ', ' + t('3 points', '3 Punkte') : '');
      return '<g class="nd' + (w != null ? ' o' + w : '') + (go ? ' go' : '') + '"' + (go ? ' role="button" tabindex="0" data-s="' + i + '" aria-label="' + esc(lb) + '"' : '') + ' transform="translate(' + n[1] + ' ' + n[2] + ')"><circle class="hit" r="25"/>' + (star && w == null ? '<path class="star" d="M0-24L6-13 18-17 15-5 25 3 13 8 12 20 0 14-12 20-13 8-25 3-15-5-18-17-6-13z"/>' : '') + '<circle class="c" r="13"/><text class="k" y="5">' + (w != null ? (w === 0 ? S.look.k : w === 1 ? '■' : '✓') : k ? k[0] : '') + '</text><text class="nm" y="' + (star && w == null ? 34 : 28) + '" lang="fr">' + esc(n[0]) + '</text></g>'; }).join('') + '</svg>';
}
function coll() {
  var own = {}; Object.keys(S.net).forEach(function (i) { own[i] = 2; }); var n = Object.keys(own).length;
  page(head(t('Ma collection de stations', 'Meine gesammelten Stationen'), V.jouer) + '<p>' + t('Une station gagnée reste dans votre collection.', 'Eine gewonnene Station bleibt für immer in deiner Sammlung.') + ' <b>' + n + '/' + NODES.length + '</b></p>' + netSvg(own, []) + (n === NODES.length ? '<div class="fb ok"><b>' + t('Tout le réseau est à vous !', 'Das ganze Netz gehört dir!') + '</b></div>' : '') + '<button class="btn p" id="pl">' + t('Jouer', 'Spielen') + '</button>'); bindHead(); on('#pl', function () { netSetup('cpu'); });
}
function netSetup(m) {
  if (m === 'day') return netStart('day', 'JOUR-' + today() + '-' + year(), .7);
  if (m === 'cpu') { page(head(t('Contre l’ordinateur', 'Gegen den Computer'), V.jouer) + '<div>' + li('.5', t('Facile', 'Leicht'), t('Il se trompe souvent', 'Er macht oft Fehler')) + li('.7', t('Moyen', 'Mittel'), t('Un adversaire solide', 'Ein guter Gegner')) + li('.87', t('Difficile', 'Schwer'), t('Il ne se trompe presque jamais', 'Er macht kaum Fehler')) + '</div>'); bindHead(); return goes(function (x) { netStart('cpu', String(Math.random()), +x); }); }
  page(head(t('À deux sur un téléphone', 'Zu zweit an einem Handy'), V.jouer) + nameBox() + '<div><label for="n2"><b>' + t('Deuxième personne', 'Zweite Person') + '</b></label><input type="text" id="n2" maxlength="16" autocomplete="off"></div><button class="btn p" id="go">' + t('Commencer', 'Starten') + '</button>'); bindHead();
  on('#go', function () { var a = nameOk(), b = C.nick(document.getElementById('n2').value) || t('Joueur 2', 'Spieler 2'); netStart('two', String(Math.random()), 0, a, b); });
}
function netStart(mode, seed, lvl, a, b) {
  var r = C.rng(seed), ks = C.shuffle(NODES.map(function (_, i) { return 'wgl'[i % 3]; }), r), free = NODES.map(function (_, i) { return i; }).filter(function (i) { return i !== 4 && i !== 19; });
  N = { mode: mode, seed: seed, lvl: lvl, names: [a || S.name || t('Moi', 'Ich'), b || t('Ordinateur', 'Computer')], kind: ks, star: C.shuffle(free, r).slice(0, 5), own: { 4: 0, 19: 1 }, lines: [], pts: [0, 0], run: [0, 0], turn: 0, n: 0, right: 0, q: {}, msg: '' };
  netDraw();
}
function netFree(p) { return C.netFree(EDGES, N.own, p, NODES.length); }
function netDraw() {
  if (N.n >= ROUNDS * 2 || !netFree(N.turn).length) return netEnd();
  var g = N, cpu = N.mode !== 'two' && N.turn === 1, f = netFree(N.turn);
  page(head(t('Les lignes de Genève', 'Linien von Genf'), function () { N = null; V.jouer(); }) + '<div class="sb">' + [0, 1].map(function (i) { return '<div class="s' + i + (N.turn === i ? ' on' : '') + '"><b>' + (i ? '■ ' : '● ') + esc(N.names[i]) + '</b><span class="pct">' + N.pts[i] + '</span></div>'; }).join('') + '</div><p class="msg" aria-live="polite">' + (N.msg ? esc(N.msg) + ' ' : '') + '<b>' + (cpu ? t('L’ordinateur réfléchit…', 'Der Computer überlegt …') : esc(N.names[N.turn]) + K() + t('touchez une station qui brille.', 'Tippe eine leuchtende Station an.')) + '</b></p>' + netSvg(N.own, N.lines, { free: cpu ? [] : f, star: N.star, kind: N.kind }) + '<p class="sm mut">' + ['w', 'g', 'l'].map(function (k) { return '<b>' + KIND[k][0] + '</b> ' + t(KIND[k][1], KIND[k][2]); }).join(' · ') + ' · ★ ' + t('3 points', '3 Punkte') + ' · ' + t('3 bonnes réponses de suite : +2', '3 richtige hintereinander: +2') + '</p><p class="sm mut">' + t('Tour', 'Runde') + ' ' + (Math.floor(N.n / 2) + 1) + '/' + ROUNDS + '</p>', 1);
  bindHead();
  if (cpu) return setTimeout(function () { if (N !== g) return; var best = C.shuffle(f).sort(function (a, b) { return (N.star.indexOf(b) >= 0) - (N.star.indexOf(a) >= 0); })[0]; netMove(best, Math.random() < N.lvl); }, 900);
  all('[data-s]', function (e) { var go = function () { netAsk(+e.dataset.s); }; e.onclick = go; e.onkeydown = function (v) { if (v.key === 'Enter' || v.key === ' ') { v.preventDefault(); go(); } }; });
}
function netAsk(i) {
  var k = N.kind[i], g = N, key = N.turn + k, q = N.q[key];   /* gleiche Frage bleibt, bis sie beantwortet ist: kein Neuwürfeln durch Abbrechen */
  if (!q) { var kk = k === 'l' ? pick(['f', 'n', 'e'], 1)[0] : k; q = N.q[key] = mk(mix(kk, year(), 1)[0], k === 'w' ? pick(['fr', 'to'], 1)[0] : null); }
  game(NODES[i][0] + (N.mode === 'two' ? ' · ' + N.names[N.turn] : ''), [q], { noRep: 1, guest: N.turn === 1, back: function () { N = g; netDraw(); }, done: function (r) { delete N.q[key]; if (r && N.turn === 0) N.right++; netMove(i, r === 1); } });
}
function netMove(i, ok) {
  var p = N.turn, from = C.netFrom(EDGES, N.own, p, i), w = 0;
  if (ok) { w = N.star.indexOf(i) >= 0 ? 3 : 1; N.run[p]++; if (N.run[p] === 3) { w += 2; N.run[p] = 0; } N.own[i] = p; if (from != null) N.lines.push([from, i, p]); N.pts[p] += w; if (p === 0) { S.net[i] = (S.net[i] || 0) + 1; station(); save(); } } else N.run[p] = 0;
  N.msg = N.names[p] + K() + NODES[i][0] + (ok ? ', +' + w : ', ' + t('pas de point', 'kein Punkt')) + '.'; N.n++; N.turn = 1 - p; if (!netFree(N.turn).length) N.turn = p; netDraw();
}
function netEnd() {
  var a = N.pts[0], b = N.pts[1], g = N, rec = g.mode !== 'two' && a > S.netBest; if (rec) S.netBest = a; if (g.mode === 'day' && !(S.dn && S.dn.d === today())) S.dn = { d: today(), p: a };
  if (g.n >= 6) S.active[today()] = (S.active[today()] || 0) + 1; if (a > b) { S.xp += 20; if (g.mode !== 'two') { S.won.a = 1; if (g.lvl > .8) S.won.h = 1; } } save(); teamSend().catch(function () {});
  page(head(t('Fin de la partie', 'Spiel beendet'), V.jouer) + '<section><p class="big">' + a + ' : ' + b + '</p><h2>' + (a === b ? t('Égalité', 'Unentschieden') : esc(g.names[a > b ? 0 : 1]) + ' ' + t('gagne !', 'gewinnt!')) + '</h2>' + (rec && a > b ? '<p><b>' + t('Nouveau record !', 'Neuer Rekord!') + '</b></p>' : '') + '</section>' + gain() + netSvg(g.own, g.lines) + rankBar() + '<div class="row"><button class="btn p" id="ag">' + t('Revanche', 'Revanche') + '</button>' + (g.mode === 'day' ? '<button class="btn" id="sh">' + t('Partager', 'Teilen') + '</button>' : '') + '</div>');
  bindHead(); on('#rw', rewards); on('#ag', function () { netStart(g.mode === 'day' ? 'cpu' : g.mode, String(Math.random()), g.lvl, g.names[0], g.names[1]); });
  on('#sh', function () { share('Sentier Romand · ' + t('La carte du jour', 'Karte des Tages') + ' ' + today() + ' · ' + a + ':' + b + (D.legal ? ' · ' + location.origin : '')); });
}
/* ---------- Duell mit Code und Wochen-Challenge: gleiche Fragen auf allen Geräten, ohne Server ---------- */
function plan(code) {
  var c = C.codeParse(code); if (!c) return null; var oy = S.y, qs = [], refs = [];
  C.setRnd(C.rng(c.code)); S.y = c.y;
  try { refs = mix('w', c.y, 4, pick).concat(mix('g', c.y, 4, pick), mix('f', c.y, 1, pick), mix('n', c.y, 1, pick)); qs = C.shuffle(refs).map(function (r, i) { return mk(r, r[0] === 'w' ? (i % 2 ? 'fr' : 'to') : null); }); } finally { C.setRnd(null); S.y = oy; }
  return { code: c.code, y: c.y, qs: qs, check: C.hash(refs.join()).toString(36).slice(-4) };
}
function codeHub() {
  page(head(t('Duel par code', 'Duell mit Code'), V.jouer) + '<p>' + t('Tout le monde avec le même code reçoit les mêmes 10 questions. Le plus de bonnes réponses gagne, puis le meilleur temps.', 'Alle mit demselben Code bekommen die gleichen 10 Fragen. Es gewinnt, wer mehr richtig hat, bei Gleichstand die bessere Zeit.') + '</p>' + nameBox() + '<button class="btn p" id="nw">' + t('Créer un code', 'Neuen Code erstellen') + '</button><form id="cf" class="opts"><label for="cd"><b>' + t('Entrer un code', 'Code eingeben') + '</b></label><input type="text" id="cd" autocomplete="off" autocapitalize="characters" spellcheck="false" placeholder="LAC-472-1"><button class="btn">' + t('Ouvrir', 'Öffnen') + '</button></form>' + (Object.keys(S.duels).length ? '<section><h2>' + t('Derniers duels', 'Letzte Duelle') + '</h2><div>' + Object.keys(S.duels).reverse().map(function (k) { return li(k, k, S.duels[k].length + ' ' + t('résultat(s)', 'Ergebnisse')); }).join('') + '</div></section>' : ''));
  bindHead(); on('#nw', function () { nameOk(); board(C.codeNew(year())); }); goes(board);
  document.getElementById('cf').onsubmit = function (e) { e.preventDefault(); nameOk(); var c = C.codeParse(document.getElementById('cd').value); if (!c) return toast(t('Ce code n’existe pas.', 'Diesen Code gibt es nicht.')); board(c.code); };
}
function addRes(r) { var a = S.duels[r.code] = S.duels[r.code] || [], old = a.filter(function (x) { return x.n === r.n; })[0]; if (old) return false; a.push({ n: r.n, g: r.g, s: r.s }); a.sort(function (x, y) { return y.g - x.g || x.s - y.s; }); var ks = Object.keys(S.duels); if (ks.length > 20) delete S.duels[ks[0]]; save(); return true; }
function board(code) {
  var a = S.duels[code] || [], w = code.indexOf('SEMAINE') === 0, me = a.filter(function (x) { return x.n === S.name && S.name; })[0];
  page(head(w ? t('Défi de la semaine', 'Wochen-Challenge') : t('Duel par code', 'Duell mit Code'), w ? V.jouer : codeHub, yn(+code.slice(-1))) + '<div class="box"><p class="q" id="code">' + code + '</p><p class="sm mut">' + (w ? t('Toute la classe a ce code jusqu’à dimanche.', 'Diesen Code hat die ganze Klasse bis Sonntag.') : t('Donnez ce code à vos amis.', 'Gib diesen Code deinen Freunden.')) + '</p></div>' + (S.name ? '' : nameBox()) + '<div class="row"><button class="btn p" id="pl">' + (me ? t('Rejouer pour s’exercer', 'Noch einmal üben') : t('Répondre aux 10 questions', '10 Fragen beantworten')) + '</button><button class="btn" id="sh">' + (me ? t('Envoyer mon résultat', 'Mein Ergebnis senden') : t('Envoyer le code', 'Code senden')) + '</button></div><section><h2>' + t('Classement', 'Rangliste') + '</h2>' + (a.length ? '<ol class="rk">' + a.map(function (x) { return '<li' + (x === me ? ' class="me"' : '') + '><span class="grow">' + esc(x.n) + '</span><span class="pct">' + x.g + '/10 · ' + x.s + ' s</span></li>'; }).join('') + '</ol>' : '<p class="mut">' + t('Encore aucun résultat.', 'Noch kein Ergebnis.') + '</p>') + '<form id="rf" class="opts"><label for="rs2"><b>' + t('Ajouter le résultat d’un ami', 'Ergebnis von anderen einfügen') + '</b></label><input type="text" id="rs2" autocomplete="off" placeholder="' + code + ' · Lea · 8/10 · 64 s · …"><button class="btn">' + t('Ajouter', 'Hinzufügen') + '</button></form></section>');
  bindHead(); on('#sh', function () { share(me ? C.resText(code, me) : 'Sentier Romand · ' + t('Duel', 'Duell') + ' ' + code + (D.legal ? ' · ' + location.origin + '/#c=' + code : '')); });
  on('#pl', function () { nameOk(); if (!S.name) S.name = t('Moi', 'Ich'); save(); var p = plan(code); game(code, p.qs, { noRep: 1, back: function () { board(code); }, done: function (r) { var res = { code: code, n: S.name, g: Math.round(r * 10), s: Math.max(1, Math.round(G.ms / 1000)) }, neu = addRes(res); if (!neu) toast(t('Seul le premier essai compte.', 'Für die Rangliste zählt nur der erste Versuch.') + ' ' + res.g + '/10'); board(code); } }); });
  document.getElementById('rf').onsubmit = function (e) { e.preventDefault(); var r = C.resParse(document.getElementById('rs2').value); if (!r) return toast(t('Ce résultat n’est pas complet.', 'Dieses Ergebnis ist nicht vollständig.')); if (r.code !== code) toast(t('Ajouté à un autre duel', 'Gehört zu einem anderen Duell') + K() + r.code); addRes(r); board(r.code); };
}
/* ---------- Live-Duell: zwei Handys. Über die Leitung gehen nur Spitzname, „bereit“ und Antwortzeiten. ---------- */
var SB = 'wss://supabase.arndt-software.de/realtime/v1/websocket', SK = 'eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJzdXBhYmFzZSIsImlhdCI6MTc4NDgxMTAwMCwiZXhwIjo0OTQwNDg0NjAwLCJyb2xlIjoiYW5vbiJ9.kMAlX4dS_sXjH6dsLoICMKnwyHFLAAuEwum7zuJh2DQ';   /* öffentlicher anon-Schlüssel, derselbe wie in English Trail */
var L = null, LQ = 20000;
function rt(code, onMsg, onSt) {
  var topic = 'realtime:sr_live_' + code, ref = 0, hb, ok = false, ws = new WebSocket(SB + '?apikey=' + SK + '&vsn=1.0.0');
  ws.onopen = function () { ws.send(JSON.stringify({ topic: topic, event: 'phx_join', payload: { config: { broadcast: { self: false, ack: false }, presence: { key: '' }, postgres_changes: [], private: false }, access_token: SK }, ref: String(++ref), join_ref: '1' })); hb = setInterval(function () { if (ws.readyState === 1) ws.send(JSON.stringify({ topic: 'phoenix', event: 'heartbeat', payload: {}, ref: String(++ref) })); }, 25000); };
  ws.onmessage = function (e) { var m; try { m = JSON.parse(e.data); } catch (x) { return; } if (m.event === 'phx_reply' && m.topic === topic && !ok) { ok = !!(m.payload && m.payload.status === 'ok'); return onSt(ok ? 'joined' : 'error'); } if (m.event === 'broadcast' && m.payload) onMsg(m.payload.event, m.payload.payload || {}); };
  ws.onerror = function () { onSt('error'); }; ws.onclose = function () { clearInterval(hb); onSt('closed'); };
  return { send: function (ev, p) { if (ws.readyState === 1 && ok) ws.send(JSON.stringify({ topic: topic, event: 'broadcast', payload: { type: 'broadcast', event: ev, payload: p }, ref: String(++ref), join_ref: '1' })); }, close: function () { clearInterval(hb); try { ws.close(1000, 'bye'); } catch (e) {} } };
}
function leave() { if (!L) return; var x = L; L = null; clearTimeout(x.t1); clearTimeout(x.t2); clearInterval(x.tc); if (x.rt) { x.rt.send('bye', { id: x.id }); x.rt.close(); } }
function live(code) {
  leave();
  if (!D.legal) { page(head(t('Duel en direct', 'Live-Duell'), V.jouer) + '<p>' + t('Le duel en direct fonctionne seulement sur le site web de l’application. Ici, vous pouvez jouer avec un code.', 'Das Live-Duell geht nur auf der Webseite der App. Hier kannst du mit Code spielen.') + '</p><button class="btn p" id="cc">' + t('Duel par code', 'Duell mit Code') + '</button>'); bindHead(); return on('#cc', codeHub); }
  page(head(t('Duel en direct', 'Live-Duell'), V.jouer) + '<p>' + t('Deux téléphones, les mêmes questions. Le premier qui répond juste marque le point.', 'Zwei Handys, gleiche Fragen. Wer zuerst richtig antwortet, bekommt den Punkt.') + '</p>' + nameBox() + '<button class="btn p" id="nw">' + t('Créer un duel', 'Neues Duell') + '</button><form id="cf" class="opts"><label for="cd"><b>' + t('Rejoindre avec un code', 'Mit Code mitspielen') + '</b></label><input type="text" id="cd" autocomplete="off" autocapitalize="characters" spellcheck="false" placeholder="LAC-472-1" value="' + esc(code || '') + '"><button class="btn">' + t('Rejoindre', 'Mitspielen') + '</button></form><p class="sm mut">' + t('L’autre téléphone reçoit seulement votre surnom et vos réponses. Rien n’est enregistré. N’utilisez pas votre nom complet.', 'Das andere Handy bekommt nur deinen Spitznamen und deine Antworten. Nichts wird gespeichert. Nimm nicht deinen vollen Namen.') + '</p>');
  bindHead(); on('#nw', function () { nameOk(); lStart(C.codeNew(year())); });
  document.getElementById('cf').onsubmit = function (e) { e.preventDefault(); nameOk(); var c = C.codeParse(document.getElementById('cd').value); if (!c) return toast(t('Ce code n’existe pas.', 'Diesen Code gibt es nicht.')); lStart(c.code); };
}
function lStart(code) {
  if (navigator.onLine === false) return toast(t('Pas de connexion internet.', 'Kein Internet.'));
  leave(); var p = plan(code), me = L = { code: code, qs: p.qs, check: p.check, id: Math.random().toString(36).slice(2, 10), name: S.name || t('Moi', 'Ich'), opp: null, ph: 'conn', i: -1, ans: {}, sc: [0, 0], right: 0 };
  var hi = function () { L.rt.send('hi', { id: L.id, name: L.name, check: L.check }); };
  L.rt = rt(code, function (ev, m) { if (L === me) lMsg(ev, m, hi); }, function (st) { if (L !== me) return; if (st === 'joined') { L.ph = 'wait'; hi(); } else if (L.ph !== 'done') L.ph = 'err'; lDraw(); });
  lDraw();
}
function lMsg(ev, m, hi) {
  if (!m || m.id === L.id || typeof m.id !== 'string') return;
  if (ev === 'hi') { if (L.opp && L.opp.id !== m.id) return L.rt.send('full', { id: L.id, to: m.id }); var first = !L.opp; if (first) { L.opp = { id: m.id, name: C.nick(m.name) || '?', bad: m.check !== L.check }; hi(); if (L.ph === 'wait') L.ph = 'lobby'; } return lDraw(); }
  if (ev === 'full' && m.to === L.id && !L.opp) { L.ph = 'full'; return lDraw(); }
  if (!L.opp || m.id !== L.opp.id) return;
  if (ev === 'ready') { L.opp.ready = true; return lReady(); }
  if (ev === 'go' && L.ph === 'lobby') return lCount();
  if (ev === 'ans' && L.qs[m.i]) { (L.ans[m.i] = L.ans[m.i] || {}).opp = { ok: m.ok === true, ms: Math.max(0, +m.ms || LQ) }; return lSolve(m.i); }
  if (ev === 'bye' && L.ph !== 'done') { L.left = true; if (L.ph === 'play') return lEnd(); L.ph = 'wait'; L.opp = null; lDraw(); }
}
function lReady() { if (L.ready && L.opp.ready && L.ph === 'lobby' && L.id < L.opp.id) { L.rt.send('go', { id: L.id }); lCount(); } else lDraw(); }
function lCount() { var me = L; L.ph = 'count'; L.c = 3; lDraw(); L.tc = setInterval(function () { if (L !== me) return; if (--L.c <= 0) { clearInterval(L.tc); L.ph = 'play'; lShow(0); } else lDraw(); }, 800); }
function lShow(i) {
  if (i >= L.qs.length) return lEnd(); var me = L; L.i = i; L.lock = false; L.pick = null; L.rev = null; L.t0 = Date.now(); L.sh = C.shuffle(L.qs[i].opts); lDraw(); clearTimeout(L.t1); clearTimeout(L.t2);
  L.t1 = setTimeout(function () { if (L === me && L.i === i && !L.lock) lAns(null); }, LQ);
  L.t2 = setTimeout(function () { if (L === me && L.i === i) { var a = L.ans[i] = L.ans[i] || {}; if (!a.opp) a.opp = { ok: false, ms: LQ }; lSolve(i); } }, LQ + 5000);
}
function lAns(v) { if (!L || L.lock || L.ph !== 'play') return; var i = L.i, q = L.qs[i], ok = v != null && v === q.a, ms = v == null ? LQ : Date.now() - L.t0; L.lock = true; L.pick = v; (L.ans[i] = L.ans[i] || {}).me = { ok: ok, ms: ms }; if (ok) { L.right++; S.xp += 10; } S.cards[q.ref] = C.srs(S.cards[q.ref], ok, today()); save(); L.rt.send('ans', { id: L.id, i: i, ok: ok, ms: ms }); lDraw(); lSolve(i); }
function lSolve(i) { var a = L.ans[i], me = L; if (!a || !a.me || !a.opp || i !== L.i || L.rev) return; var w = C.liveWinner(a.me, a.opp, L.id, L.opp.id); if (w > 0) L.sc[0]++; if (w < 0) L.sc[1]++; L.rev = { w: w }; clearTimeout(L.t1); clearTimeout(L.t2); lDraw(); setTimeout(function () { if (L === me && L.i === i && L.ph === 'play') lShow(i + 1); }, 2200); }
function lEnd() { L.ph = 'done'; clearTimeout(L.t1); clearTimeout(L.t2); if (L.i >= 2) S.active[today()] = (S.active[today()] || 0) + 1; if (L.sc[0] > L.sc[1]) S.xp += 20; save(); lDraw(); }
function lDraw() {
  if (!L) return; var b = function () { leave(); V.jouer(); }, o = L.opp ? esc(L.opp.name) : '…', h = head(t('Duel en direct', 'Live-Duell'), b), q = L.qs[L.i];
  if (L.ph !== 'conn' && L.ph !== 'err' && L.ph !== 'full') h += '<div class="sb"><div class="s0"><b>● ' + esc(L.name) + '</b><span class="pct">' + L.sc[0] + '</span></div><div class="s1"><b>■ ' + o + '</b><span class="pct">' + L.sc[1] + '</span></div></div>';
  if (L.ph === 'conn') h += '<p>' + t('Connexion…', 'Verbinde …') + '</p>';
  if (L.ph === 'full') h += '<div class="fb no"><p>' + t('Deux personnes jouent déjà avec ce code.', 'Mit diesem Code spielen schon zwei.') + '</p></div>';
  if (L.ph === 'err') h += '<div class="fb no"><p>' + t('La connexion a été coupée. Vérifiez internet et réessayez.', 'Die Verbindung ist abgebrochen. Prüfe dein Internet und versuche es noch einmal.') + '</p></div><button class="btn p" id="re">' + t('Réessayer', 'Noch einmal') + '</button>';
  if (L.ph === 'wait') h += '<div class="box"><p>' + t('Votre code', 'Dein Code') + '</p><p class="q" id="code">' + L.code + '</p></div><button class="btn p" id="sh">' + t('Envoyer le code', 'Code senden') + '</button><p class="mut">' + t('En attente de l’autre personne…', 'Warte auf die andere Person …') + '</p>';
  if (L.ph === 'lobby') h += L.opp.bad ? '<div class="fb no"><p>' + t('Vos deux applications n’ont pas la même version. Fermez-les et ouvrez-les à nouveau.', 'Eure Apps haben verschiedene Versionen. Schließt beide und öffnet sie neu.') + '</p></div>' : '<p><b>' + o + '</b> ' + t('est là.', 'ist da.') + '</p>' + (L.ready ? '<p class="mut">' + t('En attente de l’autre personne…', 'Warte auf die andere Person …') + '</p>' : '<button class="btn p" id="rd">' + t('Je suis prêt', 'Ich bin bereit') + '</button>');
  if (L.ph === 'count') h += '<p class="big" aria-live="assertive">' + L.c + '</p>';
  if (L.ph === 'play') h += '<p class="mut">' + (L.i + 1) + '/' + L.qs.length + ' · ' + esc(q.ask) + '</p><p class="q"' + (q.fr || q.say ? ' lang="fr"' : '') + '>' + esc(q.big).replace(/___/g, '_____') + '</p><div class="opts">' + L.sh.map(function (x, i) { return '<button class="opt' + (L.rev && x === q.a ? ' ok' : L.rev && x === L.pick ? ' no' : L.pick === x ? ' pk' : '') + '" data-o="' + i + '"' + (L.lock ? ' disabled' : '') + '>' + esc(x) + '</button>'; }).join('') + '</div><p aria-live="polite"><b>' + (L.rev ? (L.rev.w > 0 ? t('Le point est pour vous !', 'Punkt für dich!') : L.rev.w < 0 ? t('Le point est pour', 'Punkt für') + ' ' + o + '.' : t('Pas de point.', 'Kein Punkt.')) : L.lock ? t('En attente de la réponse de', 'Warte auf') + ' ' + o + ' …' : '') + '</b></p>';
  if (L.ph === 'done') h += '<section><p class="big">' + L.sc[0] + ' : ' + L.sc[1] + '</p><h2>' + (L.sc[0] === L.sc[1] ? t('Égalité', 'Unentschieden') : (L.sc[0] > L.sc[1] ? esc(L.name) : o) + ' ' + t('gagne !', 'gewinnt!')) + '</h2>' + (L.left ? '<p>' + o + ' ' + t('a quitté le duel.', 'hat das Duell verlassen.') + '</p>' : '') + '<p>' + L.right + '/' + L.qs.length + ' ' + t('bonnes réponses', 'richtige Antworten') + '</p></section>' + (L.left ? '' : '<button class="btn p" id="rv">' + t('Revanche', 'Revanche') + '</button>');
  page(h, 1); bindHead(); on('#re', function () { lStart(L.code); }); on('#rv', function () { lStart(C.codeNext(L.code)); }); on('#rd', function () { L.ready = true; L.rt.send('ready', { id: L.id }); lReady(); });
  on('#sh', function () { share('Sentier Romand · ' + t('Duel en direct', 'Live-Duell') + ' ' + L.code + ' · ' + location.origin + '/#d=' + L.code); });
  all('[data-o]', function (e) { e.onclick = function () { lAns(L.sh[+e.dataset.o]); }; });
}
