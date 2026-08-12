/* ==========================================================================
   Cabinet Avocat Onea Bogdan Ionuț — interacțiuni
   Vanilla JS, fără dependențe externe.
   ========================================================================== */
(function () {
  "use strict";

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------------------------------------------------------------- Header */
  var header = document.querySelector(".site-header");
  var lastY = window.scrollY;

  function onScroll() {
    var y = window.scrollY;

    if (header) {
      header.classList.toggle("is-stuck", y > 40);
      // ascunde headerul la scroll în jos, îl aduce înapoi la scroll în sus
      var drawerOpen = document.body.classList.contains("is-locked");
      if (!drawerOpen && y > 400 && y > lastY + 6) {
        header.classList.add("is-hidden");
      } else if (y < lastY - 6 || y < 200) {
        header.classList.remove("is-hidden");
      }
    }

    var toTop = document.getElementById("toTop");
    if (toTop) toTop.classList.toggle("is-visible", y > 700);

    lastY = y;
  }

  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ------------------------------------------------------- Meniu mobil */
  var burger = document.querySelector(".burger");
  var drawer = document.getElementById("drawer");

  function setDrawer(open) {
    if (!burger || !drawer) return;
    burger.setAttribute("aria-expanded", String(open));
    drawer.classList.toggle("is-open", open);
    document.body.classList.toggle("is-locked", open);
    drawer.setAttribute("aria-hidden", String(!open));
  }

  if (burger && drawer) {
    burger.addEventListener("click", function () {
      setDrawer(burger.getAttribute("aria-expanded") !== "true");
    });

    drawer.addEventListener("click", function (e) {
      if (e.target.closest("a")) setDrawer(false);
    });

    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") setDrawer(false);
    });
  }

  /* ---------------------------------------------------- Reveal la scroll */
  var revealables = document.querySelectorAll("[data-reveal], [data-reveal-stagger]");

  if (reduceMotion || !("IntersectionObserver" in window)) {
    revealables.forEach(function (el) { el.classList.add("is-in"); });
  } else {
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          entry.target.classList.add("is-in");
          io.unobserve(entry.target);
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -8% 0px" }
    );
    revealables.forEach(function (el) { io.observe(el); });
  }

  /* ------------------------------------------------------------- Acordeon */
  document.querySelectorAll(".faq__q").forEach(function (btn) {
    var panel = document.getElementById(btn.getAttribute("aria-controls"));
    if (!panel) return;

    btn.addEventListener("click", function () {
      var open = btn.getAttribute("aria-expanded") === "true";

      // închide restul (comportament de acordeon)
      document.querySelectorAll('.faq__q[aria-expanded="true"]').forEach(function (other) {
        if (other === btn) return;
        var otherPanel = document.getElementById(other.getAttribute("aria-controls"));
        other.setAttribute("aria-expanded", "false");
        if (otherPanel) otherPanel.style.height = "0px";
      });

      btn.setAttribute("aria-expanded", String(!open));
      panel.style.height = open ? "0px" : panel.scrollHeight + "px";
    });
  });

  // recalculează înălțimea panourilor deschise la resize
  window.addEventListener("resize", function () {
    document.querySelectorAll('.faq__q[aria-expanded="true"]').forEach(function (btn) {
      var panel = document.getElementById(btn.getAttribute("aria-controls"));
      if (panel) panel.style.height = panel.scrollHeight + "px";
    });
  });

  /* ------------------------------------------ Nav activ la scroll (scrollspy) */
  var navLinks = Array.prototype.slice.call(
    document.querySelectorAll('.nav a[href^="#"]')
  );
  var sections = navLinks
    .map(function (a) { return document.querySelector(a.getAttribute("href")); })
    .filter(Boolean);

  if (sections.length && "IntersectionObserver" in window) {
    var spy = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          navLinks.forEach(function (a) {
            a.classList.toggle(
              "is-active",
              a.getAttribute("href") === "#" + entry.target.id
            );
          });
        });
      },
      { rootMargin: "-45% 0px -50% 0px" }
    );
    sections.forEach(function (s) { spy.observe(s); });
  }

  /* ---------------------------------------------- Hartă cu încărcare la cerere */
  var mapBtn = document.getElementById("loadMap");
  if (mapBtn) {
    mapBtn.addEventListener("click", function () {
      var holder = document.getElementById("mapEmbed");
      var src = holder.getAttribute("data-src");
      var iframe = document.createElement("iframe");
      iframe.src = src;
      iframe.loading = "lazy";
      iframe.title = "Harta către sediul cabinetului — str. George Coșbuc 25A, Baia Mare";
      iframe.referrerPolicy = "no-referrer-when-downgrade";
      iframe.setAttribute("allowfullscreen", "");
      holder.innerHTML = "";
      holder.appendChild(iframe);
    });
  }

  /* ------------------------------------------------------- Formular contact */
  var form = document.getElementById("contactForm");
  if (form) {
    var status = document.getElementById("formStatus");

    var showError = function (field, message) {
      field.classList.add("has-error");
      var slot = field.querySelector(".field__error");
      if (slot) slot.textContent = message;
    };

    var clearError = function (field) { field.classList.remove("has-error"); };

    form.addEventListener("input", function (e) {
      var field = e.target.closest(".field");
      if (field) clearError(field);
    });

    form.addEventListener("submit", function (e) {
      e.preventDefault();

      var valid = true;
      var data = {};

      form.querySelectorAll("[data-required]").forEach(function (input) {
        var field = input.closest(".field") || input.closest(".consent");
        var value = input.type === "checkbox" ? input.checked : input.value.trim();
        data[input.name] = value;

        if (!value) {
          valid = false;
          if (field && field.classList.contains("field")) {
            showError(field, input.dataset.msg || "Acest câmp este obligatoriu.");
          } else if (field) {
            field.style.color = "#e08b83";
          }
          return;
        }

        if (input.type === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(value)) {
          valid = false;
          if (field) showError(field, "Introduceți o adresă de e-mail validă.");
        }

        if (input.type === "tel" && value.replace(/[^\d]/g, "").length < 9) {
          valid = false;
          if (field) showError(field, "Introduceți un număr de telefon valid.");
        }
      });

      form.querySelectorAll("input, textarea, select").forEach(function (i) {
        if (i.type !== "checkbox") data[i.name] = i.value.trim();
      });

      if (!valid) {
        var firstError = form.querySelector(".has-error input, .has-error textarea");
        if (firstError) firstError.focus();
        return;
      }

      // Site static: deschidem clientul de e-mail cu mesajul pre-completat.
      // Pentru trimitere directă din pagină, vezi README.md (Formspree / endpoint propriu).
      var subject = "Solicitare consultanță — " + (data.arie || "cabinet avocat");
      var body = [
        "Nume: " + (data.nume || ""),
        "Telefon: " + (data.telefon || ""),
        "E-mail: " + (data.email || ""),
        "Aria de interes: " + (data.arie || ""),
        "",
        "Descrierea situației:",
        data.mesaj || ""
      ].join("\n");

      window.location.href =
        "mailto:bogdan.onea@advocatum.eu?subject=" +
        encodeURIComponent(subject) +
        "&body=" +
        encodeURIComponent(body);

      if (status) {
        status.textContent =
          "Se deschide aplicația dumneavoastră de e-mail cu mesajul pre-completat. Dacă nu se deschide automat, scrieți-ne direct la bogdan.onea@advocatum.eu sau sunați la 0748 091 492.";
        status.classList.add("is-visible");
      }
    });
  }

  /* -------------------------------------------------------------- To top */
  var toTopBtn = document.getElementById("toTop");
  if (toTopBtn) {
    toTopBtn.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: reduceMotion ? "auto" : "smooth" });
    });
  }

  /* ------------------------------------------------------------ An curent */
  var yearEl = document.getElementById("year");
  if (yearEl) yearEl.textContent = new Date().getFullYear();
})();
