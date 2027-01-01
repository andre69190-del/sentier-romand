/* Sentier Romand – Service Worker: Seite zuerst aus dem Netz, offline aus dem Cache. Version bei jedem Release erhöhen. */
var N = 'sentier-romand-v0-5', A = ['./', './index.html', './manifest.json', './icon.svg', './icon-192.png', './icon-512.png', './impressum.html', './datenschutz.html', './fonts/atkinson-hyperlegible-latin-400-normal.woff2', './fonts/atkinson-hyperlegible-latin-700-normal.woff2'];
self.addEventListener('install', function (e) { e.waitUntil(caches.open(N).then(function (c) { return c.addAll(A); }).then(function () { return self.skipWaiting(); })); });
self.addEventListener('activate', function (e) { e.waitUntil(caches.keys().then(function (k) { return Promise.all(k.filter(function (x) { return x !== N && x !== 'sr-ocr'; }).map(function (x) { return caches.delete(x); })); }).then(function () { return self.clients.claim(); })); });
self.addEventListener('fetch', function (e) {
  if (e.request.method !== 'GET' || e.request.url.indexOf(self.location.origin) !== 0) return;
  if (e.request.mode === 'navigate') return e.respondWith(fetch(e.request).then(function (r) { if (r.ok) { var c = r.clone(); caches.open(N).then(function (x) { x.put(e.request, c); }); } return r; }).catch(function () { return caches.match(e.request).then(function (r) { return r || caches.match('./index.html'); }); }));
  e.respondWith(caches.match(e.request).then(function (r) { return r || fetch(e.request).then(function (n) { if (n.ok && e.request.url.indexOf('/ocr/') > 0) { var c = n.clone(); caches.open('sr-ocr').then(function (x) { x.put(e.request, c); }); } return n; }); }));
});
