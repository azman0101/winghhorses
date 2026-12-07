/* Wingh Horses — small progressive enhancements (the site works without JS). */
(function () {
  "use strict";
  var WHATSAPP = "212785644200";
  var doc = document.documentElement;

  // Header: solid background once scrolled past the hero.
  var header = document.querySelector(".site-header");
  function onScroll() {
    if (header) header.classList.toggle("is-solid", window.scrollY > 40);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // Mobile navigation.
  var toggle = document.querySelector(".nav-toggle");
  if (toggle) {
    toggle.addEventListener("click", function () {
      var open = doc.classList.toggle("nav-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    document.querySelectorAll(".main-nav a").forEach(function (a) {
      a.addEventListener("click", function () {
        doc.classList.remove("nav-open");
        toggle.setAttribute("aria-expanded", "false");
      });
    });
  }

  // Copy GPS coordinates.
  document.querySelectorAll(".copy-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var text = btn.getAttribute("data-copy");
      var label = btn.querySelector("span");
      function done() {
        btn.classList.add("is-done");
        if (label) label.textContent = "Copied";
        setTimeout(function () {
          btn.classList.remove("is-done");
          if (label) label.textContent = "Copy";
        }, 1800);
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(done, function () { window.prompt("GPS coordinates", text); });
      } else {
        window.prompt("GPS coordinates", text);
      }
    });
  });

  // Trek calendar: hide departures that are already over.
  var today = new Date();
  today.setHours(0, 0, 0, 0);
  document.querySelectorAll(".timeline").forEach(function (tl) {
    var items = tl.querySelectorAll(".tl-item");
    var visible = 0;
    items.forEach(function (li) {
      var end = new Date(li.getAttribute("data-end") + "T23:59:59");
      if (end < today) li.hidden = true; else visible++;
    });
    // Hide month labels with no remaining departure.
    tl.querySelectorAll(".tl-month").forEach(function (m) {
      var next = m.nextElementSibling, any = false;
      while (next && !next.classList.contains("tl-month")) {
        if (!next.hidden) any = true;
        next = next.nextElementSibling;
      }
      if (!any) m.hidden = true;
    });
    // Re-alternate left/right after hiding.
    var n = 0;
    items.forEach(function (li) {
      if (li.hidden) return;
      var left = n++ % 2 === 0;
      li.classList.toggle("tl-left", left);
      li.classList.toggle("tl-right", !left);
    });
    var empty = tl.parentElement.querySelector(".tl-empty");
    if (empty && !visible) empty.hidden = false;
  });

  // Booking form -> WhatsApp message.
  var form = document.getElementById("book-form");
  if (form) {
    var params = new URLSearchParams(window.location.search);
    var exp = params.get("experience");
    if (exp && form.experience.querySelector('option[value="' + exp.replace(/"/g, "") + '"]')) {
      form.experience.value = exp;
    }
    var dates = params.get("dates");
    if (dates) form.message.value = "I'm interested in the departure of " + dates + ".";

    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var err = form.querySelector(".form-error");
      var ok = true;
      ["first", "last"].forEach(function (name) {
        var f = form[name];
        var bad = !f.value.trim();
        f.classList.toggle("is-invalid", bad);
        if (bad) ok = false;
      });
      err.hidden = ok;
      if (!ok) return;
      var sel = form.experience;
      var lines = [
        "Hello Wingh Horses!",
        "",
        "Name: " + form.first.value.trim() + " " + form.last.value.trim(),
      ];
      if (sel.value) lines.push("Experience: " + sel.options[sel.selectedIndex].text);
      if (form.date.value) lines.push("Preferred date: " + form.date.value);
      if (form.riders.value) lines.push("Riders: " + form.riders.value);
      lines.push("Riding level: " + form.level.value);
      if (form.message.value.trim()) lines.push("", form.message.value.trim());
      var url = "https://wa.me/" + WHATSAPP + "?text=" + encodeURIComponent(lines.join("\n"));
      window.open(url, "_blank", "noopener");
    });
  }

  // Respect reduced motion for the hero video.
  var vid = document.querySelector("video.hero-media");
  if (vid && window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    vid.removeAttribute("autoplay");
    vid.pause();
  }

  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
