/* Register Service Worker & PWA Metadata for Week 12 Zensical Portal */
(function () {
  "use strict";

  function computeRootUrl(relPath) {
    var path = window.location.pathname || "/";
    if (path.indexOf("/week12-text-studio/") !== -1) {
      return "/week12-text-studio/" + relPath;
    }
    return "/" + relPath;
  }

  function ensureMeta(name, content) {
    if (!document.querySelector('meta[name="' + name + '"]')) {
      var m = document.createElement("meta");
      m.name = name;
      m.content = content;
      document.head.appendChild(m);
    }
  }

  ensureMeta("theme-color", "#0f1012");
  ensureMeta("apple-mobile-web-app-capable", "yes");
  ensureMeta("apple-mobile-web-app-status-bar-style", "black-translucent");

  if (!document.querySelector('link[rel="manifest"]')) {
    var link = document.createElement("link");
    link.rel = "manifest";
    link.href = computeRootUrl("manifest.webmanifest");
    document.head.appendChild(link);
  }

  if (
    !window.__W12_SW_BOOTSTRAPPED__ &&
    "serviceWorker" in navigator &&
    (window.location.protocol === "https:" ||
      window.location.hostname === "127.0.0.1" ||
      window.location.hostname === "localhost")
  ) {
    window.__W12_SW_BOOTSTRAPPED__ = true;
    window.addEventListener("load", function () {
      var hadController = Boolean(navigator.serviceWorker.controller);
      var reloading = false;
      navigator.serviceWorker.addEventListener("controllerchange", function () {
        if (!hadController || reloading) return;
        reloading = true;
        window.location.reload();
      });
      navigator.serviceWorker
        .register(computeRootUrl("sw.js"), { updateViaCache: "none" })
        .then(function (reg) {
          if (!reg) return;
          if (reg.update) reg.update().catch(function () {});
          document.addEventListener("visibilitychange", function () {
            if (document.visibilityState === "visible" && reg.update) {
              reg.update().catch(function () {});
            }
          });
        })
        .catch(function () {});
    });
  }
})();
