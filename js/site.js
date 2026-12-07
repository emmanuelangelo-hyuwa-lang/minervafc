/* Minerva FC · club site (vanilla, no dependencies) */
(() => {
  "use strict";

  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)").matches;

  $$("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));

  /* ---------- menu (small screens) ---------- */
  const burger = $("#burger");
  const setMenu = (open) => {
    const wasOpen = document.body.classList.contains("menu-open");
    if (wasOpen === open) return;
    document.body.classList.toggle("menu-open", open);
    $("main").inert = open;
    $("footer").inert = open;
    $(".utility").inert = open;
    if (!open && wasOpen) burger.focus();
    burger?.setAttribute("aria-expanded", String(open));
    document.documentElement.style.overflow = open ? "hidden" : "";
  };
  burger?.addEventListener("click", () => setMenu(!document.body.classList.contains("menu-open")));
  document.addEventListener("keydown", (e) => e.key === "Escape" && setMenu(false));
  $$(".drawer a").forEach((a) => a.addEventListener("click", () => setMenu(false)));

  const desktopMenu = matchMedia("(min-width: 1081px)");
  desktopMenu.addEventListener("change", () => setMenu(false));

  /* The cover changes only when a reader chooses another story. */
  const stories = $$("[data-story]");
  const pager = $("[data-pager]");
  if (pager && stories.length > 1) {
    let current = 0;
    const changeStory = (step) => {
      stories[current].hidden = true;
      current = (current + step + stories.length) % stories.length;
      stories[current].hidden = false;
      $("[data-story-index]", pager).textContent = String(current + 1).padStart(2, "0");
    };
    pager.hidden = false;
    $("[data-story-prev]", pager).addEventListener("click", () => changeStory(-1));
    $("[data-story-next]", pager).addEventListener("click", () => changeStory(1));
  }

  const clips = $$("video[controls]");
  clips.forEach((clip) => clip.addEventListener("play", () => {
    clips.forEach((other) => { if (other !== clip) other.pause(); });
  }));

  /* ---------- squad rail ---------- */
  $$("[data-rail]").forEach((rail) => {
    const track = $(".rail__track", rail);
    const step = () => track.clientWidth * 0.8;
    $("[data-prev]", rail)?.addEventListener("click", () => track.scrollBy({ left: -step(), behavior: reduceMotion ? "auto" : "smooth" }));
    $("[data-next]", rail)?.addEventListener("click", () => track.scrollBy({ left: step(), behavior: reduceMotion ? "auto" : "smooth" }));
  });

  /* ---------- gallery filter ---------- */
  const filters = $$("[data-filter]");
  if (filters.length) {
    const groups = $$(".gallery-group");
    const syncAlbum = () => {
      const slug = location.hash.slice(1);
      const selected = filters.find((button) => button.dataset.filter === slug) || filters[0];
      filters.forEach((button) => button.setAttribute("aria-pressed", String(button === selected)));
      groups.forEach((group) => {
        group.hidden = selected.dataset.filter !== "all" && group.dataset.group !== selected.dataset.filter;
        if (group.hidden) $$("video", group).forEach((video) => video.pause());
      });
    };
    filters.forEach((button) => button.addEventListener("click", () => {
      const slug = button.dataset.filter;
      history.replaceState(null, "", location.pathname + location.search + (slug === "all" ? "" : "#" + slug));
      syncAlbum();
    }));
    window.addEventListener("hashchange", syncAlbum);
    window.addEventListener("pageshow", syncAlbum);
    document.addEventListener("prerenderingchange", syncAlbum);
    syncAlbum();
  }

  /* ---------- lightbox ---------- */
  const lb = $("#lightbox");
  if (lb) {
    const img = $("img", lb);
    const cap = $("[data-caption]", lb);
    const count = $("[data-count]", lb);
    let trigger;
    let items = [];
    let i = 0;

    const show = () => {
      const it = items[i];
      img.src = it.dataset.full;
      img.alt = it.dataset.alt || $("img", it)?.alt || "";
      cap.textContent = it.dataset.caption || "";
      count.textContent = `${i + 1} / ${items.length}`;
    };
    const open = (el) => {
      items = $$("[data-full]").filter((x) => !x.closest("[hidden]"));
      i = Math.max(0, items.indexOf(el));
      show();
      trigger = el;
      lb.showModal();
      document.documentElement.style.overflow = "hidden";
      $(".lightbox__close", lb).focus();
    };
    const close = () => lb.close();
    lb.addEventListener("close", () => {
      document.documentElement.style.overflow = "";
      img.removeAttribute("src");
      trigger?.focus({ preventScroll: true });
    });
    const go = (d) => {
      i = (i + d + items.length) % items.length;
      show();
    };

    document.addEventListener("click", (e) => {
      const t = e.target.closest("[data-full]");
      if (!t) return;
      e.preventDefault();
      open(t);
    });
    $("[data-prev]", lb).addEventListener("click", () => go(-1));
    $("[data-next]", lb).addEventListener("click", () => go(1));
    $(".lightbox__close", lb).addEventListener("click", close);
    lb.addEventListener("click", (e) => e.target.classList.contains("lightbox__stage") && close());
    document.addEventListener("keydown", (e) => {
      if (!lb.open) return;
      if (e.key === "ArrowLeft") go(-1);
      if (e.key === "ArrowRight") go(1);
    });
    // swipe on phones
    let x0 = null;
    lb.addEventListener("touchstart", (e) => (x0 = e.touches[0].clientX), { passive: true });
    lb.addEventListener("touchend", (e) => {
      if (x0 === null) return;
      const dx = e.changedTouches[0].clientX - x0;
      if (Math.abs(dx) > 50) go(dx < 0 ? 1 : -1);
      x0 = null;
    });
  }

})();
