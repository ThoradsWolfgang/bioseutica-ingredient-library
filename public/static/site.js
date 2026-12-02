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
