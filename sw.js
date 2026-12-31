/* Limba — service worker (funziona offline dopo il primo caricamento).
   NB: i font di Google (esterni) non si cachano: offline si usano i font di sistema. */
const CACHE = "limba-libera-d3cd127097";
const ASSETS = ["./", "./index.html", "./content.js", "./icon.svg", "./manifest.webmanifest", "./privacy.html", "./fonts/fonts.css",
  "./fonts/inter-latin.woff2", "./fonts/montserrat-latin.woff2", "./fonts/playfair-display-latin.woff2", "./fonts/playfair-display-latin-italic.woff2", "./icons/icon-192.png", "./icons/icon-512.png",
  "./icons/avatar/muflone.webp", "./icons/avatar/ainu.webp", "./icons/avatar/cuaddu.webp", "./icons/avatar/mangone.webp",
  "./icons/avatar/falcu.webp", "./icons/avatar/tostoine.webp", "./icons/avatar/nuraghe.webp", "./icons/avatar/launeddas.webp"];

self.addEventListener("install", (e) => {
  // cache: "reload" scavalca la cache HTTP del browser (GitHub Pages la tiene
  // 10 minuti): senza, una versione nuova potrebbe salvare i file vecchi.
  e.waitUntil(caches.open(CACHE)
    .then((c) => c.addAll(ASSETS.map((u) => new Request(u, { cache: "reload" }))))
    .then(() => self.skipWaiting()));
});

self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return; // lascia passare font/API esterni
  e.respondWith(
    caches.match(req).then((cached) =>
      cached ||
      // al primo uso di un file (es. i dati) si chiede al server se è cambiato
      fetch(req.mode === "navigate" ? req : new Request(req, { cache: "no-cache" })).then((res) => {
        if (!res.ok) return res;
        const copy = res.clone();
        caches.open(CACHE).then((c) => c.put(req, copy)).catch(() => {});
        return res;
      }).catch(() => cached)
    )
  );
});
