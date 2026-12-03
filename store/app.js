(function () {
  "use strict";
  var S = window.STORE, T = window.I18N, LANGS = window.LANGS;
  var CURRENCIES = ["USD", "EUR", "GBP", "CAD", "AUD", "BRL", "MXN", "INR", "NGN", "ZAR", "JPY"];
  var $ = function (id) { return document.getElementById(id); };
  var state = { lang: "en", cur: "USD", filter: "all", q: "", rates: Object.assign({}, S.rates) };

  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  function t(k, vars) {
    var s = (T[state.lang] && T[state.lang][k]) || T.en[k] || k;
    if (vars) Object.keys(vars).forEach(function (n) { s = s.replace("{" + n + "}", vars[n]); });
    return s;
  }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }

  /* ---------- language and currency ---------- */
  function detectLang() {
    var saved = store("cc_lang");
    if (saved && LANGS[saved]) return saved;
    var list = navigator.languages || [navigator.language || "en"];
    for (var i = 0; i < list.length; i++) {
      var code = String(list[i]).slice(0, 2).toLowerCase();
      if (LANGS[code]) return code;
    }
    return "en";
  }
  function detectCur() {
    var saved = store("cc_cur");
    if (saved && CURRENCIES.indexOf(saved) > -1) return saved;
    var region = ((navigator.language || "en-US").split("-")[1] || "US").toUpperCase();
    var map = { US: "USD", GB: "GBP", CA: "CAD", AU: "AUD", BR: "BRL", MX: "MXN", IN: "INR", NG: "NGN", ZA: "ZAR", JP: "JPY",
      DE: "EUR", FR: "EUR", ES: "EUR", IT: "EUR", PT: "EUR", NL: "EUR", IE: "EUR" };
    return map[region] || "USD";
  }
  function loadRates() {
    var cached = store("cc_rates");
    try {
      var c = cached && JSON.parse(cached);
      if (c && Date.now() - c.t < 12 * 3600 * 1000) { Object.assign(state.rates, c.r); return; }
    } catch (e) {}
    if (!window.fetch || !/^https?:/.test(location.protocol)) return;
    fetch("https://api.frankfurter.app/latest?from=USD").then(function (r) { return r.json(); }).then(function (d) {
      if (d && d.rates) {
        Object.assign(state.rates, d.rates);
        store("cc_rates", JSON.stringify({ t: Date.now(), r: d.rates }));
        render();
      }
    }).catch(function () {});
  }
  function money(usd) {
    var v = usd * (state.rates[state.cur] || 1);
    try {
      return new Intl.NumberFormat(state.lang, { style: "currency", currency: state.cur, maximumFractionDigits: v >= 100 ? 0 : 2 }).format(v);
    } catch (e) { return state.cur + " " + v.toFixed(2); }
  }
  function priceText(it) {
    if (it.price == null) return t("tba");
    return (state.cur === "USD" ? "" : "≈ ") + money(it.price);
  }

  /* ---------- generated covers (used until you add real images) ---------- */
  function hash(s) { var h = 0; for (var i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) | 0; return Math.abs(h); }
  function wrap(text, max) {
    var words = text.split(/\s+/), lines = [], cur = "";
    words.forEach(function (w) {
      if ((cur + " " + w).trim().length > max && cur) { lines.push(cur); cur = w; } else { cur = (cur + " " + w).trim(); }
    });
    if (cur) lines.push(cur);
    return lines.slice(0, 5);
  }
  function coverSvg(it) {
    var h1 = hash(it.id) % 360, h2 = (h1 + 40) % 360;
    var w = 400, h = it.type === "book" ? 600 : 500;
    var lines = wrap(it.title, 13), size = lines.length > 3 ? 40 : 50;
    var y0 = h / 2 - ((lines.length - 1) * size * 1.1) / 2;
    var tspans = lines.map(function (l, i) { return '<text x="200" y="' + (y0 + i * size * 1.1) + '" text-anchor="middle" font-size="' + size + '" font-weight="800" fill="#fff" font-family="Georgia,serif">' + esc(l) + "</text>"; }).join("");
    var svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + w + " " + h + '"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="hsl(' + h1 + ',55%,22%)"/><stop offset="1" stop-color="hsl(' + h2 + ',60%,38%)"/></linearGradient></defs>' +
      '<rect width="' + w + '" height="' + h + '" fill="url(#g)"/><rect x="18" y="18" width="' + (w - 36) + '" height="' + (h - 36) + '" fill="none" stroke="#ffffff55" stroke-width="2"/>' +
      tspans + '<text x="200" y="' + (h - 44) + '" text-anchor="middle" font-size="20" fill="#ffffffcc" font-family="Georgia,serif">' + esc(S.author) + "</text></svg>";
    return "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg);
  }
  function coverImg(it) {
    var src = it.cover || coverSvg(it);
    var fb = coverSvg(it).replace(/'/g, "%27");
    return '<img class="cover" src="' + esc(src) + '" alt="' + esc(it.title) + '" loading="lazy" width="400" height="' + (it.type === "book" ? 600 : 500) + '" onerror="this.onerror=null;this.src=\'' + fb + "'\">";
  }

  /* ---------- rendering ---------- */
  function badges(it) {
    var b = [];
    var st = { available: "available", soon: "soon", preorder: "preorder" }[it.status] || "available";
    b.push('<span class="badge status">' + esc(t(st)) + "</span>");
    if (it.audience === "adult") b.push('<span class="badge">' + esc(t("adults")) + "</span>");
    if (it.audience === "kids" && it.ages) b.push('<span class="badge">' + esc(t("ages", { a: it.ages })) + "</span>");
    if (it.advisory) b.push('<span class="badge warn">' + esc(t("advisory")) + "</span>");
    if (it.sample) b.push('<span class="badge">' + esc(t("sample")) + "</span>");
    return b.join("");
  }
  function visible() {
    var q = state.q.trim().toLowerCase();
    return S.items.filter(function (it) {
      if (state.filter !== "all" && it.type !== state.filter) return false;
      if (!q) return true;
      return (it.title + " " + (it.subtitle || "") + " " + (it.genre || "")).toLowerCase().indexOf(q) > -1;
    });
  }
  function render() {
    document.documentElement.lang = state.lang;
    document.documentElement.dir = (window.RTL || []).indexOf(state.lang) > -1 ? "rtl" : "ltr";
    $("brandName").textContent = S.brand;
    $("heroTitle").textContent = S.brand;
    $("byline").textContent = S.author + " · " + S.location;
    $("tagline").textContent = t("tagline");
    $("tabAll").textContent = t("all"); $("tabBook").textContent = t("books"); $("tabArt").textContent = t("art");
    $("q").placeholder = t("search"); $("qLbl").textContent = t("search");
    $("langLbl").textContent = t("language"); $("curLbl").textContent = t("currency");
    $("installBtn").textContent = t("install");
    $("aboutTitle").textContent = t("about"); $("aboutText").textContent = t("aboutText");
    $("contactLbl").textContent = t("contact");
    $("contactLink").textContent = S.contactEmail; $("contactLink").href = "mailto:" + S.contactEmail;
    $("approx").textContent = t("approx");
    $("dClose").setAttribute("aria-label", t("close"));
    $("iosTip").textContent = t("iosTip");

    var items = visible();
    $("grid").innerHTML = items.map(function (it) {
      return '<article class="card">' +
        '<button class="open" type="button" data-id="' + esc(it.id) + '" aria-label="' + esc(t("details") + ": " + it.title) + '">' + coverImg(it) + "</button>" +
        '<div class="card-body"><div class="badges">' + badges(it) + "</div>" +
        "<h2>" + esc(it.title) + "</h2>" +
        (it.subtitle ? '<p class="sub">' + esc(it.subtitle) + "</p>" : "") +
        '<div class="card-foot"><p class="price">' + esc(priceText(it)) + "</p></div></div></article>";
    }).join("");
    $("empty").hidden = items.length > 0;
    $("empty").textContent = t("none");
    if ($("dlg").open && current) fillDetail(current);
  }

  /* ---------- detail dialog ---------- */
  var current = null;
  function actionsFor(it) {
    var out = [];
    (it.links || []).forEach(function (l) {
      out.push('<a class="btn" target="_blank" rel="noopener" href="' + esc(l.url) + '">' + esc(t("buy")) + " · " + esc(l.label) + "</a>");
    });
    if (!out.length && it.status !== "available") {
      var subj = encodeURIComponent(it.title + " - " + t("notify"));
      out.push('<a class="btn" href="mailto:' + esc(S.contactEmail) + "?subject=" + subj + '">' + esc(t("notify")) + "</a>");
    }
    out.push('<button class="btn ghost" type="button" id="shareBtn">' + esc(t("share")) + "</button>");
    return out.join("");
  }
  function fillDetail(it) {
    $("dCover").innerHTML = coverImg(it);
    $("dBadges").innerHTML = badges(it);
    $("dTitle").textContent = it.title;
    $("dSub").textContent = it.subtitle || "";
    $("dBy").textContent = t("by") + " " + S.author;
    $("dBlurb").textContent = it.blurb || "";
    $("dFormats").textContent = it.formats && it.formats.length ? t("formats") + ": " + it.formats.join(", ") : "";
    $("dPrice").textContent = priceText(it);
    $("dActions").innerHTML = actionsFor(it);
    $("shareBtn").addEventListener("click", function () { share(it); });
  }
  function openItem(id) {
    var it = S.items.filter(function (x) { return x.id === id; })[0];
    if (!it) return;
    current = it; fillDetail(it);
    if (!$("dlg").open) $("dlg").showModal();
    if (location.hash !== "#" + id) history.replaceState(null, "", "#" + id);
  }
  function closeItem() {
    if ($("dlg").open) $("dlg").close();
    current = null;
    history.replaceState(null, "", location.pathname + location.search);
  }
  function toast(msg) {
    var el = $("toast"); el.textContent = msg; el.hidden = false;
    clearTimeout(toast.t); toast.t = setTimeout(function () { el.hidden = true; }, 2200);
  }
  function share(it) {
    var url = location.href.split("#")[0] + "#" + it.id;
    var text = it.title + " - " + S.author;
    if (navigator.share) { navigator.share({ title: it.title, text: text, url: url }).catch(function () {}); return; }
    var done = function () { toast(t("copied")); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(done, done); else done();
  }

  /* ---------- search engines: structured data ---------- */
  function jsonLd() {
    var graph = S.items.filter(function (i) { return !i.sample; }).map(function (it) {
      var o = { "@type": it.type === "book" ? "Book" : "VisualArtwork", name: it.title, author: { "@type": "Person", name: S.author }, genre: it.genre };
      if (it.blurb) o.description = it.blurb;
      if (it.price != null) o.offers = { "@type": "Offer", price: it.price, priceCurrency: S.baseCurrency, availability: it.status === "available" ? "https://schema.org/InStock" : "https://schema.org/PreOrder" };
      return o;
    });
    var s = document.createElement("script");
    s.type = "application/ld+json";
    s.textContent = JSON.stringify({ "@context": "https://schema.org", "@graph": graph });
    document.head.appendChild(s);
  }

  /* ---------- install prompt ---------- */
  var deferred = null;
  window.addEventListener("beforeinstallprompt", function (e) {
    e.preventDefault(); deferred = e; $("installBtn").hidden = false;
  });
  window.addEventListener("appinstalled", function () { $("installBtn").hidden = true; deferred = null; });
  function iosHint() {
    var ios = /iphone|ipad|ipod/i.test(navigator.userAgent);
    var standalone = window.navigator.standalone || (window.matchMedia && matchMedia("(display-mode: standalone)").matches);
    if (ios && !standalone && !store("cc_ios_seen")) { $("iosTip").hidden = false; store("cc_ios_seen", "1"); }
  }

  /* ---------- start ---------- */
  function init() {
    state.lang = detectLang(); state.cur = detectCur();
    $("langSel").innerHTML = Object.keys(LANGS).map(function (c) { return '<option value="' + c + '">' + esc(LANGS[c]) + "</option>"; }).join("");
    $("curSel").innerHTML = CURRENCIES.map(function (c) { return '<option value="' + c + '">' + c + "</option>"; }).join("");
    $("langSel").value = state.lang; $("curSel").value = state.cur;
    $("langSel").addEventListener("change", function (e) { state.lang = e.target.value; store("cc_lang", state.lang); render(); });
    $("curSel").addEventListener("change", function (e) { state.cur = e.target.value; store("cc_cur", state.cur); render(); });
    $("tabs").addEventListener("click", function (e) {
      var b = e.target.closest(".tab"); if (!b) return;
      state.filter = b.getAttribute("data-f");
      Array.prototype.forEach.call(document.querySelectorAll(".tab"), function (x) { x.setAttribute("aria-selected", x === b ? "true" : "false"); });
      render();
    });
    $("q").addEventListener("input", function (e) { state.q = e.target.value; render(); });
    $("grid").addEventListener("click", function (e) { var b = e.target.closest(".open"); if (b) openItem(b.getAttribute("data-id")); });
    $("dClose").addEventListener("click", closeItem);
    $("dlg").addEventListener("click", function (e) { if (e.target === $("dlg")) closeItem(); });
    $("dlg").addEventListener("cancel", function () { current = null; });
    $("installBtn").addEventListener("click", function () {
      if (!deferred) return; deferred.prompt(); deferred.userChoice.finally(function () { deferred = null; $("installBtn").hidden = true; });
    });
    window.addEventListener("hashchange", function () { var id = location.hash.slice(1); if (id) openItem(id); });
    render(); jsonLd(); loadRates(); iosHint();
    if (location.hash.length > 1) openItem(location.hash.slice(1));
    if ("serviceWorker" in navigator && /^https?:/.test(location.protocol)) {
      navigator.serviceWorker.register("sw.js").catch(function () {});
    }
  }
  init();
})();
