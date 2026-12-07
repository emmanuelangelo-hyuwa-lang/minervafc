/* Minerva FC brand pack · main.js (vanilla, zero dependencies) */
(() => {
  "use strict";

  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const $ = (sel) => document.querySelector(sel);
  const $$ = (sel) => [...document.querySelectorAll(sel)];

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

  const toTop = $("#to-top");
  const onScroll = () => {
    toTop?.classList.toggle("to-top--show", scrollY > innerHeight * 0.8);
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  toTop?.addEventListener("click", () => scrollTo({ top: 0, behavior: reduceMotion ? "auto" : "smooth" }));

  /* ============================================================
     DIRECTORY · scroll spy for in-page entries (the logo page)
     ============================================================ */
  const spyLinks = $$("[data-spy-link]");
  const spied = spyLinks.map((a) => document.getElementById(a.dataset.spyLink)).filter(Boolean);

  let spyTicking = false;
  function spy() {
    spyTicking = false;
    const line = innerHeight * 0.3;
    let active = spied[0]?.id;
    for (const el of spied) {
      if (el.getBoundingClientRect().top <= line) active = el.id;
    }
    spyLinks.forEach((a) => a.classList.toggle("is-active", a.dataset.spyLink === active));
  }
  if (spied.length) {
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
  }

  // on small screens the directory is collapsible; start it closed there
  const dir = $("#dir");
  const small = window.matchMedia("(max-width: 900px)");
  const syncDir = () => dir && (dir.open = !small.matches);
  syncDir();
  small.addEventListener("change", syncDir);
  dir?.addEventListener("click", (e) => {
    if (small.matches && e.target.closest(".dir__tree a")) dir.open = false;
  });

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
