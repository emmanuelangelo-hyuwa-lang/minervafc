/* Minerva FC brand pack · main.js (vanilla, zero dependencies) */
(() => {
  "use strict";

  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const $ = (sel) => document.querySelector(sel);
  const $$ = (sel) => [...document.querySelectorAll(sel)];

  requestAnimationFrame(() => document.body.classList.add("loaded"));
  $$("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));

  /* ============================================================
     TOAST
     ============================================================ */
  const toast = $("#toast");
  let toastTimer;
  function say(msg) {
    if (!toast) return;
    toast.textContent = msg;
    toast.classList.add("toast--on");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toast.classList.remove("toast--on"), 2200);
  }

  /* ============================================================
     NAV · scrolled state, mobile menu, sliding pill
     ============================================================ */
  const nav = $("#nav");
  const burger = $("#nav-burger");
  const navLinks = $("#nav-links");

  const closeMenu = () => {
    nav?.classList.remove("nav--open");
    burger?.setAttribute("aria-expanded", "false");
  };

  burger?.addEventListener("click", (e) => {
    e.stopPropagation();
    const open = nav.classList.toggle("nav--open");
    burger.setAttribute("aria-expanded", String(open));
  });

  document.addEventListener("click", (e) => {
    if (nav?.classList.contains("nav--open") && !nav.contains(e.target)) closeMenu();
  });

  navLinks?.addEventListener("click", (e) => {
    if (e.target.closest("a")) closeMenu();
  });

  let moveIndicator = () => {};
  if (navLinks) {
    const indicator = document.createElement("span");
    indicator.className = "nav__indicator";
    indicator.setAttribute("aria-hidden", "true");
    navLinks.prepend(indicator);

    const wide = () => window.matchMedia("(min-width: 761px)").matches;
    const current = () => navLinks.querySelector('a[aria-current="true"]');

    moveIndicator = (link = current()) => {
      if (!wide()) return;
      if (!link) return indicator.classList.remove("nav__indicator--on");
      indicator.style.width = `${link.offsetWidth}px`;
      indicator.style.transform = `translateX(${link.offsetLeft}px)`;
      indicator.classList.add("nav__indicator--on");
    };

    navLinks.querySelectorAll("a").forEach((a) => {
      a.addEventListener("pointerenter", () => moveIndicator(a));
      a.addEventListener("focus", () => moveIndicator(a));
    });
    navLinks.addEventListener("pointerleave", () => moveIndicator());
    navLinks.addEventListener("pointerdown", () => navLinks.classList.add("nav__links--pressed"));
    ["pointerup", "pointercancel", "pointerleave"].forEach((ev) =>
      navLinks.addEventListener(ev, () => navLinks.classList.remove("nav__links--pressed"))
    );
    window.addEventListener("resize", () => moveIndicator());
  }

  /* ============================================================
     SCROLL · nav state + back to top
     ============================================================ */
  const toTop = $("#to-top");
  const onScroll = () => {
    nav?.classList.toggle("nav--scrolled", scrollY > 40);
    toTop?.classList.toggle("to-top--show", scrollY > innerHeight * 0.8);
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  toTop?.addEventListener("click", () => scrollTo({ top: 0, behavior: reduceMotion ? "auto" : "smooth" }));

  /* ============================================================
     DIRECTORY · scroll spy for the tree and the top nav
     ============================================================ */
  const dirLinks = $$("[data-dir]");
  const spied = $$("[data-spy]");
  // top-nav item that owns each directory entry
  const navFor = { logo: "logo", mark: "logo", horizontal: "logo", stacked: "logo", icons: "icons", print: "print", colour: "colour", type: "type", usage: "type" };

  function setActive(id) {
    dirLinks.forEach((a) => {
      const on = a.dataset.dir === id || (id === "logo" && a.dataset.dir === "mark");
      a.classList.toggle("is-active", on);
    });
    const owner = navFor[id];
    navLinks?.querySelectorAll("a").forEach((a) => {
      if (owner && a.getAttribute("href") === `#${owner}`) a.setAttribute("aria-current", "true");
      else a.removeAttribute("aria-current");
    });
    moveIndicator();
  }

  let spyTicking = false;
  function spy() {
    spyTicking = false;
    const line = innerHeight * 0.3;
    let active = null;
    for (const el of spied) {
      if (el.getBoundingClientRect().top <= line) active = el.id;
    }
    // hero is on screen: nothing is current
    setActive(active);
  }
  window.addEventListener(
    "scroll",
    () => {
      if (!spyTicking) {
        spyTicking = true;
        requestAnimationFrame(spy);
      }
    },
    { passive: true }
  );
  spy();

  // on small screens the directory is collapsible; start it closed there
  const dir = $("#dir");
  const small = window.matchMedia("(max-width: 900px)");
  const syncDir = () => dir && (dir.open = !small.matches);
  syncDir();
  small.addEventListener("change", syncDir);
  dir?.addEventListener("click", (e) => {
    if (small.matches && e.target.closest("a[data-dir]")) dir.open = false;
  });

  /* ============================================================
     MARQUEE · duplicate track for a seamless loop
     ============================================================ */
  $$("[data-marquee]").forEach((t) => (t.innerHTML += t.innerHTML));

  /* ============================================================
     REVEALS
     ============================================================ */
  const revealObserver = new IntersectionObserver(
    (entries) => {
      let i = 0;
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        const el = entry.target;
        el.style.transitionDelay = `${Math.min(i++ * 45, 180)}ms`;
        el.classList.add("in");
        el.addEventListener("transitionend", () => (el.style.transitionDelay = ""), { once: true });
        revealObserver.unobserve(el);
      });
    },
    { threshold: 0.12, rootMargin: "0px 0px -8% 0px" }
  );
  $$(".reveal").forEach((el) => revealObserver.observe(el));

  /* ============================================================
     CARD SPOTLIGHT + CREST TILT
     ============================================================ */
  $$(".card-spot").forEach((card) => {
    card.addEventListener("pointermove", (e) => {
      const r = card.getBoundingClientRect();
      card.style.setProperty("--mx", `${e.clientX - r.left}px`);
      card.style.setProperty("--my", `${e.clientY - r.top}px`);
    });
  });

  if (!reduceMotion && window.matchMedia("(pointer: fine)").matches) {
    $$("[data-tilt]").forEach((el) => {
      el.addEventListener("pointermove", (e) => {
        const r = el.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width - 0.5;
        const y = (e.clientY - r.top) / r.height - 0.5;
        el.style.transform = `perspective(800px) rotateY(${x * 8}deg) rotateX(${-y * 8}deg)`;
      });
      el.addEventListener("pointerleave", () => (el.style.transform = ""));
    });
  }

  /* ============================================================
     COPY · colour values
     ============================================================ */
  async function copy(text) {
    try {
      await navigator.clipboard.writeText(text);
      return true;
    } catch {
      const ta = Object.assign(document.createElement("textarea"), { value: text });
      ta.style.cssText = "position:fixed;opacity:0";
      document.body.append(ta);
      ta.select();
      const ok = document.execCommand("copy");
      ta.remove();
      return ok;
    }
  }

  $$("[data-copy]").forEach((el) => {
    el.addEventListener("click", async () => {
      const v = el.dataset.copy;
      if (await copy(v)) {
        say(`Copied ${v}`);
        el.classList.add("is-copied");
        setTimeout(() => el.classList.remove("is-copied"), 1200);
      }
    });
  });

  /* ============================================================
     DOWNLOADS · confirm with a toast
     ============================================================ */
  document.addEventListener("click", (e) => {
    const a = e.target.closest("a[download]");
    if (!a) return;
    const file = decodeURIComponent(a.getAttribute("href").split("/").pop());
    say(`Downloading ${file}`);
  });

  /* ============================================================
     VIEWER · big preview with a switchable ground
     ============================================================ */
  const viewer = $("#viewer");
  const stage = $("#viewer-stage");
  const vImg = $("#viewer-img");
  const vName = $("#viewer-name");
  const vDl = $("#viewer-dl");
  const grounds = $$("[data-ground]");

  function setGround(g) {
    stage.dataset.ground = g;
    grounds.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.ground === g)));
  }

  $$("[data-view]").forEach((tile) => {
    tile.addEventListener("click", () => {
      if (!viewer?.showModal) return window.open(tile.dataset.view, "_blank");
      vImg.src = tile.dataset.view;
      vImg.alt = tile.dataset.name;
      vName.textContent = tile.dataset.name;
      const t = tile.dataset.tile;
      setGround(t === "light" ? "light" : "dark");
      // bring the card's own download chips along
      const links = tile.closest("article")?.querySelector(".asset__dl, .icon__body");
      vDl.innerHTML = "";
      links?.querySelectorAll("a").forEach((a) => vDl.append(a.cloneNode(true)));
      viewer.showModal();
    });
  });

  grounds.forEach((b) => b.addEventListener("click", () => setGround(b.dataset.ground)));
  $("#viewer-close")?.addEventListener("click", () => viewer.close());
  viewer?.addEventListener("click", (e) => {
    if (e.target === viewer) viewer.close();
  });
})();
