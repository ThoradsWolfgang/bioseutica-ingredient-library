// Cookieless analytics: page views, referring sites, clicks out, form funnel.
// No cookies or local storage. Events go to a first-party endpoint (see /privacy/).
(function () {
  "use strict";
  var URL_ = "https://efzmijaeopaxkpjlknqf.supabase.co/functions/v1/ews-track";
  var h = location.hostname;
  var off = h === "localhost" || h === "127.0.0.1" || location.protocol === "file:" || navigator.webdriver;
  var params = new URLSearchParams(location.search);
  var utm = {};
  ["utm_source", "utm_medium", "utm_campaign"].forEach(function (k) { if (params.get(k)) utm[k] = params.get(k).slice(0, 120); });
  var tz = ""; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (e) {}

  function track(e, extra) {
    if (off) return;
    var d = { e: e, p: location.pathname, t: document.title, r: document.referrer, u: utm, w: window.innerWidth, tz: tz, lang: navigator.language || "" };
    if (extra) for (var k in extra) d[k] = extra[k];
    var body = JSON.stringify(d);
    try {
      if (navigator.sendBeacon && navigator.sendBeacon(URL_, new Blob([body], { type: "text/plain" }))) return;
    } catch (err) {}
    try { fetch(URL_, { method: "POST", body: body, keepalive: true, mode: "cors", headers: { "Content-Type": "text/plain" } }); } catch (err) {}
  }
  window.ewsTrack = track;
  track("pageview");

  // Engaged time (only while the tab is visible) and how far down the page people read.
  var engaged = 0, since = document.visibilityState === "visible" ? Date.now() : 0, maxScroll = 0, sent = false;
  function scrolled() {
    var doc = document.documentElement;
    var pct = Math.round(((window.scrollY + window.innerHeight) / Math.max(doc.scrollHeight, 1)) * 100);
    if (pct > maxScroll) maxScroll = Math.min(100, pct);
  }
  window.addEventListener("scroll", scrolled, { passive: true }); scrolled();
  function leave() {
    if (since) { engaged += Date.now() - since; since = 0; }
    if (sent || engaged < 1000) return;
    sent = true;
    track("leave", { ms: engaged, sc: maxScroll });
  }
  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState === "hidden") leave(); else if (!sent) since = Date.now();
  });
  window.addEventListener("pagehide", leave);

  // Clicks: links to other sites (bioseutica.com, sources) and calls to action.
  document.addEventListener("click", function (ev) {
    var a = ev.target.closest && ev.target.closest("a[href]");
    if (!a) return;
    var url; try { url = new URL(a.href, location.href); } catch (e) { return; }
    if (url.protocol === "mailto:") { track("outbound", { to: "mailto://" + url.pathname.split("@")[1], l: "email" }); return; }
    if (url.hostname && url.hostname !== location.hostname) {
      track("outbound", { to: url.origin + url.pathname, l: (a.textContent || "").trim().slice(0, 80) });
    } else if (a.classList.contains("btn") || a.classList.contains("site-cta") || url.pathname === "/ask/") {
      track("cta", { l: (url.pathname + " " + (a.textContent || "").trim()).slice(0, 120) });
    }
  }, true);

  // Form funnel: seen, started. Sent and errors are reported by the form handler.
  var form = document.getElementById("request-form");
  if (form) {
    if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (entries) {
        if (entries.some(function (x) { return x.isIntersecting; })) { track("form_view"); io.disconnect(); }
      }, { threshold: 0.4 });
      io.observe(form);
    }
    var started = false;
    form.addEventListener("focusin", function () { if (!started) { started = true; track("form_start"); } });
  }
})();

(function () {
  "use strict";
  var ENDPOINT = "https://efzmijaeopaxkpjlknqf.supabase.co/functions/v1/ingredient-hub-request";

  // Mobile menu
  var toggle = document.querySelector(".menu-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  // Catalog finder
  var finder = document.getElementById("finder");
  var table = document.getElementById("catalog");
  if (finder && table) {
    var rows = Array.prototype.slice.call(table.querySelectorAll("tbody tr[data-text]"));
    var groups = Array.prototype.slice.call(table.querySelectorAll("tbody tr.group"));
    var empty = document.getElementById("finder-empty");
    var count = document.getElementById("finder-count");
    finder.addEventListener("input", function () {
      var q = finder.value.trim().toLowerCase();
      var shown = 0;
      rows.forEach(function (r) {
        var hit = !q || r.getAttribute("data-text").indexOf(q) !== -1;
        r.hidden = !hit;
        if (hit) shown++;
      });
      groups.forEach(function (g) {
        var fam = g.getAttribute("data-family");
        g.hidden = !rows.some(function (r) { return !r.hidden && r.getAttribute("data-family") === fam; });
      });
      if (empty) empty.hidden = shown !== 0;
      if (count) count.textContent = q ? shown + (shown === 1 ? " ingredient matches" : " ingredients match") : "";
    });
  }

  // Composition strip: highlight a segment when its legend entry is hovered or focused
  document.querySelectorAll("[data-strip]").forEach(function (wrap) {
    var strip = wrap.querySelector(".strip");
    wrap.querySelectorAll("[data-seg]").forEach(function (item) {
      var key = item.getAttribute("data-seg");
      function on() {
        strip.classList.add("focus");
        strip.querySelectorAll("a").forEach(function (a) { a.classList.toggle("is-focus", a.getAttribute("data-seg") === key); });
      }
      function off() { strip.classList.remove("focus"); }
      item.addEventListener("mouseenter", on);
      item.addEventListener("mouseleave", off);
      item.addEventListener("focusin", on);
      item.addEventListener("focusout", off);
    });
  });

  // Request form
  var form = document.getElementById("request-form");
  if (!form) return;
  var opened = Date.now();
  var status = form.querySelector(".form-status");
  var button = form.querySelector("button[type=submit]");
  var params = new URLSearchParams(location.search);
  var preset = params.get("type");
  if (preset) {
    var radio = form.querySelector('input[name="request_type"][value="' + preset + '"]');
    if (radio) radio.checked = true;
  }
  document.querySelectorAll("[data-request-type]").forEach(function (link) {
    link.addEventListener("click", function () {
      var r = form.querySelector('input[name="request_type"][value="' + link.getAttribute("data-request-type") + '"]');
      if (r) r.checked = true;
    });
  });

  function setError(name, msg) {
    var field = form.elements[name];
    var holder = document.getElementById("err-" + name);
    if (field && field.setAttribute) field.setAttribute("aria-invalid", msg ? "true" : "false");
    if (holder) holder.textContent = msg || "";
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var f = form.elements;
    var ok = true;
    var email = (f.email.value || "").trim();
    setError("email", ""); setError("company", ""); setError("first_name", "");
    if (!f.first_name.value.trim()) { setError("first_name", "Enter your first name."); ok = false; }
    if (!/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(email)) { setError("email", "Enter a work email address, like name@company.com."); ok = false; }
    if (!f.company.value.trim()) { setError("company", "Enter your company name."); ok = false; }
    if (!ok) { status.className = "form-status err"; status.textContent = "Check the highlighted fields."; return; }

    var utm = {};
    ["utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content"].forEach(function (k) { if (params.get(k)) utm[k] = params.get(k); });
    var typeInput = form.querySelector('input[name="request_type"]:checked');
    var payload = {
      request_type: typeInput ? typeInput.value : "technical_question",
      product_slug: f.product_slug.value || null,
      product_name: f.product_name.value || null,
      product_line: f.product_line.value || null,
      first_name: f.first_name.value.trim(),
      last_name: f.last_name.value.trim(),
      email: email,
      company: f.company.value.trim(),
      company_website: f.company_website.value.trim(),
      job_title: f.job_title.value.trim(),
      country: f.country.value.trim(),
      application: f.application.value.trim(),
      message: f.message.value.trim(),
      page_url: location.href,
      referrer: document.referrer || null,
      utm: utm,
      website_url: f.website_url.value,
      elapsed_ms: Date.now() - opened
    };
    button.disabled = true;
    button.textContent = "Sending…";
    status.className = "form-status";
    status.textContent = "";
    fetch(ENDPOINT, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload) })
      .then(function (res) { return res.json().then(function (j) { return { status: res.status, body: j }; }); })
      .then(function (r) {
        if (r.status === 200 && r.body.ok) {
          if (window.ewsTrack) window.ewsTrack("form_submit", { l: payload.request_type + (payload.product_slug ? ":" + payload.product_slug : "") });
          form.reset();
          status.className = "form-status ok";
          status.textContent = "Question sent. Bioseutica's team will reply to " + email + ".";
          button.textContent = "Question sent";
          return;
        }
        var msg = r.status === 429
          ? "Too many requests from this connection. Try again in an hour, or email contact@bioseutica.com."
          : r.body && r.body.error === "invalid_email" ? "That email address wasn't accepted. Check it and try again."
          : "Your question wasn't sent. Try again, or email contact@bioseutica.com.";
        if (window.ewsTrack) window.ewsTrack("form_error", { l: String(r.status) + (r.body && r.body.error ? ":" + r.body.error : "") });
        status.className = "form-status err";
        status.textContent = msg;
        button.disabled = false;
        button.textContent = "Send question";
      })
      .catch(function () {
        status.className = "form-status err";
        status.textContent = "Your question wasn't sent because the connection failed. Try again, or email contact@bioseutica.com.";
        button.disabled = false;
        button.textContent = "Send question";
      });
  });
})();

// General request form: copy the chosen product's name and line into hidden fields
(function () {
  var sel = document.getElementById("product-select");
  if (!sel) return;
  var form = sel.form;
  function sync() {
    var o = sel.options[sel.selectedIndex];
    form.elements.product_name.value = o && o.value ? o.getAttribute("data-name") : "";
    form.elements.product_line.value = o && o.value ? o.getAttribute("data-line") : "";
  }
  sel.addEventListener("change", sync);
  var pre = new URLSearchParams(location.search).get("product");
  if (pre) { sel.value = pre; }
  sync();
})();

// Egg explorer: pick a protein from the chart or the buttons to see what it does
(function () {
  var wrap = document.querySelector("[data-egg]");
  if (!wrap) return;
  var data = JSON.parse(document.getElementById("egg-data").textContent);
  var chart = wrap.querySelector(".eggchart");
  var card = document.getElementById("egg-detail");
  var buttons = wrap.querySelectorAll(".egg-pick button");
  function pick(key) {
    var d = data[key]; if (!d) return;
    buttons.forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-seg") === key ? "true" : "false"); });
    chart.classList.add("picked");
    chart.querySelectorAll(".seg").forEach(function (s) { s.classList.toggle("on", s.getAttribute("data-seg") === key); });
    card.querySelector(".ed-name").innerHTML = '<span class="key seg-' + key + '"></span><b>' + d.name + '</b> <span class="pct">' + d.pct + ' of egg-white protein</span>';
    card.querySelector(".ed-role").textContent = d.role;
    var link = card.querySelector(".ed-link");
    if (d.href) { link.hidden = false; link.href = d.href; link.textContent = d.cta; } else { link.hidden = true; }
  }
  function tracked(key) { pick(key); if (window.ewsTrack) window.ewsTrack("egg", { l: key }); }
  buttons.forEach(function (b) { b.addEventListener("click", function () { tracked(b.getAttribute("data-seg")); }); });
  chart.querySelectorAll(".seg").forEach(function (s) {
    s.addEventListener("click", function () { tracked(s.getAttribute("data-seg")); });
    s.addEventListener("mouseenter", function () { pick(s.getAttribute("data-seg")); });
  });

})();

// Problem finder
(function () {
  var root = document.querySelector("[data-finder]");
  if (!root) return;
  var data = JSON.parse(document.getElementById("finder-data").textContent);
  var ans = root.querySelector(".finder-answer");
  var chips = root.querySelectorAll("[data-problem]");
  chips.forEach(function (c) {
    c.addEventListener("click", function () {
      var d = data[c.getAttribute("data-problem")]; if (!d) return;
      if (window.ewsTrack) window.ewsTrack("finder", { l: c.getAttribute("data-problem") });
      chips.forEach(function (x) { x.setAttribute("aria-pressed", x === c ? "true" : "false"); });
      ans.classList.remove("swap"); void ans.offsetWidth; ans.classList.add("swap");
      ans.querySelector(".fa-photo").innerHTML = d.photo;
      ans.querySelector(".fa-title").textContent = d.h1;
      ans.querySelector(".fa-brand").innerHTML = "Bioseutica product: <b></b>";
      ans.querySelector(".fa-brand b").textContent = d.name;
      ans.querySelector(".fa-why").textContent = d.why;
      var links = ans.querySelectorAll(".fa-ctas a");
      links[0].href = d.href; links[1].href = "/ask/?product=" + encodeURIComponent(d.slug);
      if (window.matchMedia("(max-width: 860px)").matches) ans.scrollIntoView({ behavior: "smooth", block: "nearest" });
    });
  });
})();

// Lysozyme mechanism: play the reaction step by step
(function () {
  document.querySelectorAll(".diagram.mech").forEach(function (fig) {
    var controls = fig.querySelector(".mech-controls");
    if (!controls) return;
    controls.hidden = false;
    var steps = fig.querySelectorAll("[data-go]");
    var play = fig.querySelector("[data-play]");
    var timer = null;
    function go(n) {
      fig.setAttribute("data-step", String(n));
      steps.forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-go") === String(n) ? "true" : "false"); });
    }
    steps.forEach(function (b) { b.addEventListener("click", function () { clearInterval(timer); timer = null; play.textContent = "Play the reaction"; go(+b.getAttribute("data-go")); }); });
    play.addEventListener("click", function () {
      if (timer) { clearInterval(timer); timer = null; go(0); play.textContent = "Play the reaction"; return; }
      var n = 1; go(n); play.textContent = "Stop";
      if (window.ewsTrack) window.ewsTrack("mech", { l: location.pathname });
      timer = setInterval(function () {
        n += 1;
        if (n > 3) { clearInterval(timer); timer = null; play.textContent = "Play again"; setTimeout(function () { if (!timer) go(0); }, 2200); return; }
        go(n);
      }, 2200);
    });
  });
})();
