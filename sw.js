const CACHE_NAME = "week12-text-studio-v10";
const PRECACHE_URLS = [
  "./",
  "./index.html",
  "./week12-studio.html",
  "./MANIFEST.json",
  "./portal/",
  "./reader.html",
  "./homework.html",
  "./homework-app.js",
  "./studio.html",
  "./portable.html",
  "./downloads/week12-modern-llm-guide.epub",
  "./downloads/week12-modern-llm-handout.pdf",
  "./downloads/week12-modern-llm-cards.apkg",
  "./reader.css",
  "./reader-app.js",
  "./studio.css",
  "./studio-app.js",
  "./text-core.js",
  "./manifest.webmanifest",
  "./icons/icon.svg",
  "./icons/icon-192.png",
  "./icons/icon-512.png",
  "./icons/apple-touch-icon.png",
  "./diagrams/week12-big-idea.svg",
  "./diagrams/week12-homework-flow.svg",
  "./diagrams/reading-manifest-map.svg",
  "./diagrams/scramble-to-attention.svg",
  "./diagrams/clever-hans-vs-understanding.svg",
  "./diagrams/p5-async-and-ml5-pipeline.svg",
  "./diagrams/llm-foundation-pipeline.svg",
  "./diagrams/encoder-vs-decoder.svg",
  "./diagrams/sec1-glue-leap-chart.svg",
  "./diagrams/sec2-word-order-syntax.svg",
  "./diagrams/sec3-bert-treelike-mask.svg",
  "./diagrams/sec4-recipe-vs-science.svg",
  "./diagrams/llm-tokenization-geometry.svg",
  "./diagrams/llm-training-alignment.svg",
  "./corpora/turkey.txt",
  "./corpora/america.txt",
  "./corpora/virgeon.txt",
  "./corpora/bang.txt",
  "./vendor/p5.min.js",
  "./vendor/ml5.min.js"
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches
      .open(CACHE_NAME)
      .then((cache) =>
        Promise.all(
          PRECACHE_URLS.map((url) =>
            fetch(new Request(url, { cache: "no-store" }))
              .then((res) => (res && res.ok ? cache.put(url, res) : undefined))
              .catch(() => undefined)
          )
        )
      )
      .catch(() => undefined)
  );
  self.skipWaiting();
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    Promise.all([
      caches.keys().then((keys) =>
        Promise.all(
          keys.filter((key) => key !== CACHE_NAME).map((key) => caches.delete(key))
        )
      ),
      self.clients.claim(),
    ])
  );
});

self.addEventListener("fetch", (event) => {
  if (event.request.method !== "GET") return;
  const url = new URL(event.request.url);
  if (url.origin !== self.location.origin) return;

  const isHtmlOrManifest =
    event.request.mode === "navigate" ||
    url.pathname.endsWith("/") ||
    url.pathname.endsWith(".html") ||
    url.pathname.endsWith("/MANIFEST.json");
  const networkReq = isHtmlOrManifest
    ? new Request(event.request.url, { cache: "no-store" })
    : event.request;

  event.respondWith(
    fetch(networkReq)
      .then((response) => {
        if (response && response.ok && response.type === "basic") {
          const copy = response.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(event.request, copy)).catch(() => undefined);
        }
        return response;
      })
      .catch(() =>
        caches.match(event.request).then((cached) => {
          if (cached) return cached;
          if (event.request.mode === "navigate") {
            return caches
              .match("./index.html")
              .then((hit) => hit || caches.match("./week12-studio.html") || caches.match("./homework.html"));
          }
          return undefined;
        })
      )
  );
});
