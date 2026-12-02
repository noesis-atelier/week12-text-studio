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

  ensureMeta("theme-color", "#111214");
  ensureMeta("apple-mobile-web-app-capable", "yes");
  ensureMeta("apple-mobile-web-app-status-bar-style", "black-translucent");

  if (!document.querySelector('link[rel="manifest"]')) {
    var link = document.createElement("link");
    link.rel = "manifest";
    link.href = computeRootUrl("manifest.webmanifest");
    document.head.appendChild(link);
  }

  if (
    "serviceWorker" in navigator &&
    (window.location.protocol === "https:" ||
      window.location.hostname === "127.0.0.1" ||
      window.location.hostname === "localhost")
  ) {
    window.addEventListener("load", function () {
      navigator.serviceWorker
        .register(computeRootUrl("sw.js"))
        .then(function (reg) {
          if (reg && reg.update) {
            reg.update();
          }
        })
        .catch(function () {});
    });
  }
})();
