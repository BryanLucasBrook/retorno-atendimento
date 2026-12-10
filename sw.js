// Guarda a página para funcionar sem internet.
// Com internet: sempre busca a versão nova no GitHub (e atualiza a cópia guardada).
// Sem internet: usa a última cópia guardada.
var CACHE = "whatssap-v1";
var ARQUIVOS = ["./", "./index.html", "./favicon.png?v=2", "./apple-touch-icon.png?v=2"];

self.addEventListener("install", function (e) {
  e.waitUntil(caches.open(CACHE).then(function (c) { return c.addAll(ARQUIVOS); }));
  self.skipWaiting();
});

self.addEventListener("activate", function (e) {
  e.waitUntil(caches.keys().then(function (nomes) {
    return Promise.all(nomes.filter(function (n) { return n !== CACHE; }).map(function (n) { return caches.delete(n); }));
  }).then(function () { return self.clients.claim(); }));
});

self.addEventListener("fetch", function (e) {
  var req = e.request;
  if (req.method !== "GET" || new URL(req.url).origin !== self.location.origin) return;
  e.respondWith(
    fetch(req).then(function (resp) {
      if (resp && resp.ok) {
        var copia = resp.clone();
        caches.open(CACHE).then(function (c) { c.put(req, copia); });
      }
      return resp;
    }).catch(function () {
      return caches.match(req, { ignoreSearch: req.mode === "navigate" }).then(function (r) {
        return r || caches.match("./index.html");
      });
    })
  );
});
