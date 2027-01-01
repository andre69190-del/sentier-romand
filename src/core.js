/* Sentier Romand – Kernlogik ohne DOM (getestet in tests/core.test.js). SRS-Prinzip aus English Trail. */
(function (G) {
  'use strict';
  var INT = [0, 1, 2, 4, 8, 16, 32];
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function day(d) { d = d || new Date(); return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
  function addDays(k, n) { var p = k.split('-'), d = new Date(+p[0], p[1] - 1, +p[2], 12); d.setDate(d.getDate() + n); return day(d); }
  function monday(k) { var p = k.split('-'), d = new Date(+p[0], p[1] - 1, +p[2], 12); return addDays(k, -((d.getDay() + 6) % 7)); }
  function weekDays(active, k) { var m = monday(k), n = 0; for (var i = 0; i < 7; i++) if (active[addDays(m, i)]) n++; return n; }
  function srs(c, ok, today) {
    c = c ? { b: c.b | 0, due: c.due, n: c.n | 0, w: c.w | 0 } : { b: 0, due: today, n: 0, w: 0 };
    c.n++;
    if (ok && c.due > today) return c;               /* noch nicht fällig: kein neuer Schritt */
    if (ok) c.b = Math.min(c.b + 1, 6); else { c.b = c.b > 2 ? 2 : 0; c.w++; }
    c.due = addDays(today, ok ? INT[c.b] : 0);
    return c;
  }
  var RND = null; function setRnd(f) { RND = f; }
  function hash(s) { var h = 2166136261; s = String(s); for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; }
  function rng(seed) { var a = hash(seed); return function () { a = a + 0x6D2B79F5 | 0; var x = Math.imul(a ^ a >>> 15, 1 | a); x = x + Math.imul(x ^ x >>> 7, 61 | x) ^ x; return ((x ^ x >>> 14) >>> 0) / 4294967296; }; }
  /* Codes für Duelle: WORT-123-Jahr. Wörter nie umsortieren oder löschen. */
  var CW = ['LAC', 'JET', 'PONT', 'CYGNE', 'RHONE', 'ARVE', 'SALEVE', 'TRAM', 'MOLARD', 'BAINS'];
  function codeNew(y, r) { r = r || Math.random; return CW[Math.floor(r() * CW.length)] + '-' + (100 + Math.floor(r() * 900)) + '-' + y; }
  function codeParse(s) { var m = String(s || '').toUpperCase().replace(/[\s–—]+/g, '-').match(/^-*([A-Z]+)-(\d{3})-([1-4])-*$/); return m && (CW.indexOf(m[1]) >= 0 || m[1] === 'SEMAINE') ? { code: m[1] + '-' + m[2] + '-' + m[3], y: +m[3] } : null; }
  function codeNext(c) { var p = c.split('-'); return p[0] + '-' + (100 + (+p[1] - 99) % 900) + '-' + p[2]; }
  function weekCode(k, y) { var p = monday(k).split('-'), i = Math.round((Date.UTC(+p[0], p[1] - 1, +p[2]) - Date.UTC(2026, 0, 5)) / 6048e5); return 'SEMAINE-' + (100 + ((i % 900) + 900) % 900) + '-' + y; }
  function nick(s) { return String(s || '').replace(/[^0-9A-Za-zÀ-ÖØ-öø-ÿ '\-]/g, '').replace(/\s+/g, ' ').trim().slice(0, 16); }
  function resSum(c, n, g, s) { return (hash([c, n, g, s].join('|')) % 46656).toString(36); }
  function resText(c, r) { return c + ' · ' + r.n + ' · ' + r.g + '/10 · ' + r.s + ' s · ' + resSum(c, r.n, r.g, r.s); }
  function resParse(x) { var m = String(x || '').match(/([A-Z]+-\d{3}-[1-4]) · ([^·]{1,16}) · (\d{1,2})\/10 · (\d{1,4}) s · ([0-9a-z]{1,3})/), c = m && codeParse(m[1]); if (!c || +m[3] > 10 || nick(m[2]) !== m[2] || resSum(c.code, m[2], +m[3], +m[4]) !== m[5]) return null; return { code: c.code, n: m[2], g: +m[3], s: +m[4] }; }
  function liveWinner(a, b, x, y) { if (!a.ok && !b.ok) return 0; if (a.ok !== b.ok) return a.ok ? 1 : -1; if (a.ms !== b.ms) return a.ms < b.ms ? 1 : -1; return x < y ? 1 : -1; }
  function uuid() { var b = new Uint8Array(16); if (typeof crypto !== 'undefined' && crypto.getRandomValues) crypto.getRandomValues(b); else for (var i = 0; i < 16; i++) b[i] = Math.random() * 256; b[6] = b[6] & 15 | 64; b[8] = b[8] & 63 | 128; var h = Array.prototype.map.call(b, function (x) { return (x + 256).toString(16).slice(1); }).join(''); return [h.slice(0, 8), h.slice(8, 12), h.slice(12, 16), h.slice(16, 20), h.slice(20)].join('-'); }
  var MC = 'BCDFGHJKLMNPQRSTVWXZ23456789';
  function matchCode(r) { r = r || Math.random; var o = ''; for (var i = 0; i < 6; i++) o += MC[Math.floor(r() * MC.length)]; return o; }
  function matchParse(s) { var c = String(s || '').toUpperCase().replace(/[\s-]/g, ''); return /^[B-DF-HJ-NP-TV-Z2-9]{6}$/.test(c) ? c : null; }
  /* Krimi: pro neuem Montag eine Folge mehr, dazu einmal pro Woche eine beim erreichten Wochenziel */
  function krStep(k, mon, goal) { var o = { w: k.w || mon, b: k.b || '', open: k.open || 1, done: k.done || {} }, p = function (x) { x = x.split('-'); return Date.UTC(+x[0], x[1] - 1, +x[2]); }, n = Math.round((p(mon) - p(o.w)) / 6048e5); if (n > 0) { o.open += n; o.w = mon; } if (goal && o.b !== mon) { o.open++; o.b = mon; } o.open = Math.min(o.open, 99); return o; }
  function parseList(x) { var o = { ok: [], rest: [] }; String(x || '').split(/\r?\n/).forEach(function (l) { if (!l.trim()) return; var m = l.trim().match(/^\s*(.+?)\s*(?:\t|=|;|\s[–-]\s)\s*(.+?)\s*$/); if (m) o.ok.push([m[1].slice(0, 80), m[2].slice(0, 120)]); else o.rest.push(l); }); return o; }
  /* Texterkennung: Wörter nach Höhe zu Zeilen ordnen (gleicht leichte Schräglage aus), große Lücke = zweite Spalte */
  function ocrRows(ws) {
    ws = (ws || []).filter(function (w) { return w && String(w.t || '').trim(); }); var best = 0, bs = -1;
    for (var k = -12; k <= 12; k++) { var s = k / 100, b = {}, sc = 0; ws.forEach(function (w) { var h = Math.max(4, w.y1 - w.y0), y = Math.round(((w.y0 + w.y1) / 2 - s * (w.x0 + w.x1) / 2) / (h * .5)); b[y] = (b[y] || 0) + 1; }); for (var q in b) sc += b[q] * b[q]; sc -= Math.abs(k) * .01; if (sc > bs) { bs = sc; best = s; } }
    var a = ws.map(function (w) { return { t: w.t, x0: w.x0, x1: w.x1, h: Math.max(1, w.y1 - w.y0), c: (w.y0 + w.y1) / 2 - best * (w.x0 + w.x1) / 2 }; }).sort(function (x, y) { return x.c - y.c; }), rows = [];
    a.forEach(function (w) { var r = rows[rows.length - 1]; if (r && Math.abs(w.c - r.c) <= .55 * Math.max(w.h, r.h)) { r.w.push(w); r.c = (r.c * (r.w.length - 1) + w.c) / r.w.length; r.h = Math.max(r.h, w.h); } else rows.push({ c: w.c, h: w.h, w: [w] }); });
    return rows.map(function (r) { return r.w.sort(function (x, y) { return x.x0 - y.x0; }); });
  }
  var LET = /[A-Za-zÀ-ÖØ-öø-ÿŒœ]/;
  function ocrPairs(rows) {
    var o = [], seen = {}; (rows || []).forEach(function (r) {
      var hs = r.map(function (w) { return w.h || 10; }).sort(function (a, b) { return a - b; }), h = hs[hs.length >> 1], g = [[r[0]]]; for (var i = 1; i < r.length; i++) { if (r[i].x0 - r[i - 1].x1 > Math.max(1.6 * h, 14)) g.push([]); g[g.length - 1].push(r[i]); }
      var tx = g.map(function (x) { return x.map(function (w) { return w.t; }).join(' ').replace(/^[^A-Za-zÀ-ÖØ-öø-ÿŒœ(]+|[\s|_=:;,·–-]+$/g, ''); }).filter(function (x) { return LET.test(x) && x.length > 1; }), p = tx.length >= 2 ? [tx[0], tx[tx.length - 1]] : null;
      if (!p && tx[0]) { var m = tx[0].match(/^(.+?)\s*(?:=|\s[–-])\s*(.+)$/); if (m) p = [m[1], m[2]]; }
      if (p && p[0].length <= 60 && p[1].length <= 100 && !seen[p[0]]) { seen[p[0]] = 1; o.push(p); }
    }); return o;
  }
  function ocrWords(rows) { var o = [], s = {}; (rows || []).forEach(function (r) { r.forEach(function (w) { String(w.t).replace(/^(?:[ldjmnstc]|qu)['’]/i, '').split(/[^A-Za-zÀ-ÖØ-öø-ÿŒœ'’-]+/).forEach(function (x) { x = x.replace(/^[-'’]+|[-'’]+$/g, '').toLowerCase(); if (x.length >= 5 && !s[x]) { s[x] = 1; o.push(x); } }); }); }); return o.slice(0, 80); }
  /* Linienspiel: freie Nachbarn der eigenen Stationen; ist alles zugebaut, darf man überall weitermachen */
  function netFree(ed, own, p, n) { var o = [], all = []; for (var i = 0; i < n; i++) if (own[i] == null) all.push(i); all.forEach(function (i) { if (netFrom(ed, own, p, i) != null) o.push(i); }); return o.length ? o : all; }
  function netFrom(ed, own, p, i) { for (var k = 0; k < ed.length; k++) { if (ed[k][0] === i && own[ed[k][1]] === p) return ed[k][1]; if (ed[k][1] === i && own[ed[k][0]] === p) return ed[k][0]; } return null; }
  function shuffle(a, r) { a = a.slice(); r = r || RND || Math.random; for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function clean(s) { return String(s).replace(/\([^)]*\)/g, ' ').replace(/\s+/g, ' ').trim(); }
  function norm(s) { return clean(s).toLowerCase().replace(/[’‘`´]/g, "'").replace(/[.,!?;:«»"“”…\-–—]/g, ' ').replace(/\s*'\s*/g, "'").replace(/\s+/g, ' ').trim(); }
  function bare(s) { return norm(s).replace(/œ/g, 'oe').replace(/æ/g, 'ae').normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
  function noArt(s) { return s.replace(/^(les |le |la |l'|un |une |des )/, ''); }
  function lev(a, b) { var p = [], i, j; for (j = 0; j <= b.length; j++) p[j] = j; for (i = 1; i <= a.length; i++) { var c = [i]; for (j = 1; j <= b.length; j++) c[j] = Math.min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); p = c; } return p[b.length]; }
  /* exact | accent | article | typo | wrong | empty */
  function check(input, target) {
    var a = norm(input), t = norm(target);
    if (!a) return { ok: false, k: 'empty' };
    if (a === t || a.replace(/œ/g, 'oe') === t.replace(/œ/g, 'oe')) return { ok: true, k: 'exact' };
    var ab = bare(input), tb = bare(target);
    if (ab === tb) return { ok: true, k: 'accent' };
    if (noArt(ab) === noArt(tb)) return { ok: ab === noArt(ab), k: 'article' };  /* Artikel fehlt: ok mit Hinweis, falscher Artikel: falsch */
    if (tb.length >= 6 && lev(ab, tb) === 1) return { ok: true, k: 'typo' };
    return { ok: false, k: 'wrong' };
  }
  function wordDiff(target, heard) {
    var h = norm(heard).split(' '), used = {};
    return clean(target).split(' ').map(function (w) { var n = norm(w); if (!n) return { w: w, ok: true }; for (var i = 0; i < h.length; i++) if (!used[i] && h[i] === n) { used[i] = 1; return { w: w, ok: true }; } return { w: w, ok: false }; });
  }
  /* Schweizer Notenskala 1–6: nur eine Orientierung */
  function note(r) { return Math.round((1 + 5 * Math.max(0, Math.min(1, r))) * 10) / 10; }
  var CONN = ['tout d\'abord', 'd\'abord', 'premièrement', 'ensuite', 'de plus', 'en outre', 'par ailleurs', 'enfin', 'en effet', 'car', 'puisque', 'parce que', 'donc', 'ainsi', 'par conséquent', 'c\'est pourquoi', 'cependant', 'toutefois', 'pourtant', 'néanmoins', 'en revanche', 'mais', 'certes', 'bien que', 'malgré', 'par exemple', 'notamment', 'd\'une part', 'd\'autre part', 'en définitive', 'en somme', 'en conclusion', 'à l\'inverse', 'or'];
  var FAM = { 'ça': 'cela', 'y a': 'il y a', 'truc': 'élément', 'trucs': 'éléments', 'du coup': 'par conséquent', 'plein de': 'de nombreux', 'super': 'très', 'vachement': 'très', 'bouquin': 'livre', 'boulot': 'travail', 'mec': 'homme', 'gosse': 'enfant', 'marrant': 'amusant' };
  function has(t, w) { return new RegExp('(^|[^a-zà-ÿœ\'])' + w.replace(/'/g, "\\'") + '(?![a-zà-ÿœ])', 'i').test(t); }
  function analyse(txt) {
    var t = String(txt || '').replace(/[’‘]/g, "'"), w = t.match(/[A-Za-zÀ-ÿŒœ]+(?:['-][A-Za-zÀ-ÿŒœ]+)*/g) || [];
    var fam = []; Object.keys(FAM).forEach(function (f) { if (f === 'y a' ? /(^|[^a-zà-ÿœ'])(?<!il )(?<!n')y a(?![a-zà-ÿœ])/i.test(t) : has(t, f)) fam.push([f, FAM[f]]); });
    return { words: w.length, paras: t.split(/\n+/).filter(function (p) { return p.trim(); }).length,
      conn: CONN.filter(function (c) { return has(c === 'd\'abord' ? t.replace(/tout d'abord/gi, '') : t, c); }), fam: fam,
      long: t.split(/[.!?]+/).filter(function (s) { return (s.match(/[A-Za-zÀ-ÿŒœ']+/g) || []).length > 40; }).length,
      quotes: (t.match(/«[^»]+»|"[^"]+"|“[^”]+”/g) || []).length };
  }
  function clock(ms) { var s = Math.max(0, Math.ceil(ms / 1000)), h = Math.floor(s / 3600); return (h ? h + ':' + pad(Math.floor(s % 3600 / 60)) : Math.floor(s / 60)) + ':' + pad(s % 60); }
  /* Sicherung einspielen: Fortschritt nie verkleinern */
  function merge(a, b) {
    var o = JSON.parse(JSON.stringify(a)); b = b || {};
    Object.keys(b.cards || {}).forEach(function (k) { var c = b.cards[k]; if (c && typeof c.b === 'number' && /^\d{4}-\d\d-\d\d$/.test(c.due) && (!o.cards[k] || c.n > o.cards[k].n)) o.cards[k] = { b: c.b | 0, due: c.due, n: c.n | 0, w: c.w | 0 }; });
    o.won = Object.assign({}, b.won, o.won); o.kr = o.kr || { done: {} }; if (b.kr && typeof b.kr === 'object') { for (var kx = 0; kx < 20; kx++) if (b.kr.done && b.kr.done[kx]) o.kr.done[kx] = 1; if (+b.kr.open > (o.kr.open || 1)) o.kr.open = Math.min(99, b.kr.open | 0); }
    if (!o.team && b.team && matchParse(b.team.code) && (b.team.side === 0 || b.team.side === 1) && /^[0-9a-f-]{36}$/.test(b.dev || '')) { o.team = { code: matchParse(b.team.code), side: b.team.side }; o.dev = b.dev; }
    o.net = o.net || {}; o.netBest = Math.max(o.netBest || 0, +b.netBest || 0); if (!o.name && b.name) o.name = nick(b.name);
    ['best', 'active', 'net'].forEach(function (f) { Object.keys(b[f] || {}).forEach(function (k) { var v = +b[f][k]; if (v === v) o[f][k] = Math.max(o[f][k] || 0, v); }); });
    Object.keys(b.drafts || {}).forEach(function (k) { if (!o.drafts[k]) o.drafts[k] = String(b.drafts[k]); });
    (Array.isArray(b.mine) ? b.mine : []).forEach(function (m) { if (Array.isArray(m) && m.length > 1 && !o.mine.some(function (x) { return x[0] === m[0]; })) o.mine.push([String(m[0]), String(m[1])]); });
    o.lect = o.lect || []; (Array.isArray(b.lect) ? b.lect : []).forEach(function (l) { if (l && typeof l === 'object' && l.t && !o.lect.some(function (x) { return x.t === l.t; })) { var n = { y: l.y | 0 }; 'tagprhcom'.split('').forEach(function (f) { if (l[f]) n[f] = String(l[f]); }); o.lect.push(n); } });
    o.xp = Math.max(o.xp || 0, +b.xp || 0);
    return o;
  }
  G.SR = { day: day, addDays: addDays, monday: monday, weekDays: weekDays, srs: srs, shuffle: shuffle, clean: clean, norm: norm, check: check, wordDiff: wordDiff, note: note, analyse: analyse, clock: clock, merge: merge, lev: lev, setRnd: setRnd, hash: hash, rng: rng, codeNew: codeNew, codeParse: codeParse, codeNext: codeNext, weekCode: weekCode, nick: nick, resText: resText, resParse: resParse, liveWinner: liveWinner, uuid: uuid, matchCode: matchCode, matchParse: matchParse, krStep: krStep, parseList: parseList, ocrRows: ocrRows, ocrPairs: ocrPairs, ocrWords: ocrWords, netFree: netFree, netFrom: netFrom };
})(typeof globalThis !== 'undefined' ? globalThis : this);
