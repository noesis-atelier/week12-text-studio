const CACHE_NAME = "week12-text-studio-v12";
const BASE_PATH = new URL("./", self.location).pathname;
const PORTAL_PREFIX = BASE_PATH + "portal";

function isPortalPathname(pathname) {
  return pathname === PORTAL_PREFIX || pathname.startsWith(PORTAL_PREFIX + "/");
}

const PRECACHE_URLS = [
  "./",
  "./index.html",
  "./week12-studio.html",
  "./MANIFEST.json",
  "./portal/",
  "./portal/index.html",
  "./portal/reading/index.html",
  "./portal/reading/sec1-glue-leap/index.html",
  "./portal/reading/sec2-word-order/index.html",
  "./portal/reading/sec3-bert-recipe/index.html",
  "./portal/reading/sec4-recipe-vs-science/index.html",
  "./portal/reading/sec5-clever-hans/index.html",
  "./portal/llm-foundations/index.html",
  "./portal/llm-foundations/tokenization-and-embeddings/index.html",
  "./portal/llm-foundations/attention-and-architectures/index.html",
  "./portal/llm-foundations/training-scaling-and-hallucinations/index.html",
  "./portal/homework/index.html",
  "./portal/homework/step1-scramble-and-code/index.html",
  "./portal/homework/step2-worksheet-and-submit/index.html",
  "./portal/tools/index.html",
  "./portal/tools/glossary-and-facts/index.html",
  "./portal/tools/sota-stack/index.html",
  "./portal/stylesheets/editorial-dark.css",
  "./portal/javascripts/pwa-register.js",
  "./portal/assets/stylesheets/modern/main.5cb9f1ba.min.css",
  "./portal/assets/stylesheets/modern/palette.b60ce83d.min.css",
  "./portal/assets/javascripts/bundle.ef37db6d.min.js",
  "./portal/assets/javascripts/workers/search.719e0d91.min.js",
  "./portal/assets/images/favicon.png",
  "./portal/search.json",
  "./portal/sitemap.xml",
  "./portal/assets/diagrams/week12-big-idea.svg",
  "./portal/assets/diagrams/week12-homework-flow.svg",
  "./portal/assets/diagrams/reading-manifest-map.svg",
  "./portal/assets/diagrams/scramble-to-attention.svg",
  "./portal/assets/diagrams/clever-hans-vs-understanding.svg",
  "./portal/assets/diagrams/p5-async-and-ml5-pipeline.svg",
  "./portal/assets/diagrams/llm-foundation-pipeline.svg",
  "./portal/assets/diagrams/encoder-vs-decoder.svg",
  "./portal/assets/diagrams/sec1-glue-leap-chart.svg",
  "./portal/assets/diagrams/sec2-word-order-syntax.svg",
  "./portal/assets/diagrams/sec3-bert-treelike-mask.svg",
  "./portal/assets/diagrams/sec4-recipe-vs-science.svg",
  "./portal/assets/diagrams/llm-tokenization-geometry.svg",
  "./portal/assets/diagrams/llm-training-alignment.svg",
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
        if (event.request.mode === "navigate" && response && response.redirected) {
          return Response.redirect(response.url, 302);
        }
        if (response && response.ok && response.type === "basic" && !response.redirected) {
          const copy = response.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(event.request, copy)).catch(() => undefined);
        }
        return response;
      })
      .catch(() =>
        caches.match(event.request).then((cached) => {
          if (cached) return cached;
          if (
            event.request.mode === "navigate" &&
            isPortalPathname(url.pathname) &&
            !url.pathname.endsWith("/") &&
            !/\.[^/]+$/.test(url.pathname)
          ) {
            return Promise.all([
              caches.match(url.pathname + "/index.html", { ignoreSearch: true }),
              caches.match(url.pathname + "/", { ignoreSearch: true }),
            ]).then(([indexHit, dirHit]) => {
              if (indexHit || dirHit) {
                return Response.redirect(url.origin + url.pathname + "/" + url.search, 302);
              }
              return caches
                .match("./portal/index.html")
                .then((hit) => hit || caches.match("./portal/"))
                .then((hit) =>
                  hit ? Response.redirect(new URL("./portal/", self.location).href, 302) : Response.error()
                );
            });
          }
          const candidates = [];
          if (url.search) {
            candidates.push(url.pathname);
          }
          if (url.pathname.endsWith("/")) {
            candidates.push(url.pathname + "index.html");
          } else if (url.pathname.endsWith("/index.html")) {
            candidates.push(url.pathname.slice(0, -"index.html".length));
          } else if (!/\.[^/]+$/.test(url.pathname)) {
            candidates.push(url.pathname + "/index.html", url.pathname + "/");
          }
          let chain = Promise.resolve(undefined);
          for (const candidate of candidates) {
            chain = chain.then((hit) => hit || caches.match(candidate, { ignoreSearch: true }));
          }
          return chain.then((hit) => {
            if (hit) return hit;
            if (event.request.mode === "navigate") {
              if (isPortalPathname(url.pathname)) {
                return caches
                  .match("./portal/index.html")
                  .then((hit) => hit || caches.match("./portal/"))
                  .then((hit) => {
                    if (!hit) return Response.error();
                    if (url.pathname !== PORTAL_PREFIX + "/") {
                      return Response.redirect(new URL("./portal/", self.location).href, 302);
                    }
                    return hit;
                  });
              }
              return caches
                .match("./index.html")
                .then((hit) => hit || caches.match("./week12-studio.html"))
                .then((hit) => hit || caches.match("./homework.html"))
                .then((hit) => hit || Response.error());
            }
            return Response.error();
          });
        })
      )
  );
});
