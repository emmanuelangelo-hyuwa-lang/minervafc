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
    document.body.classList.toggle("menu-open", open);
    burger?.setAttribute("aria-expanded", String(open));
    document.documentElement.style.overflow = open ? "hidden" : "";
  };
  burger?.addEventListener("click", () => setMenu(!document.body.classList.contains("menu-open")));
  document.addEventListener("keydown", (e) => e.key === "Escape" && setMenu(false));
  $$(".drawer a").forEach((a) => a.addEventListener("click", () => setMenu(false)));

  /* ---------- hero video: play muted, offer the chant with sound ---------- */
  const heroVideo = $("#hero-video");
  const sound = $("#sound");
  if (heroVideo) {
    const saveData = navigator.connection?.saveData;
    if (reduceMotion || saveData) {
      heroVideo.removeAttribute("autoplay");
      heroVideo.pause();
    } else {
      heroVideo.play().catch(() => {});
    }
    sound?.addEventListener("click", () => {
      const on = sound.getAttribute("aria-pressed") !== "true";
      heroVideo.muted = !on;
      if (on) {
        heroVideo.currentTime = 0;
        heroVideo.play().catch(() => {});
      }
      sound.setAttribute("aria-pressed", String(on));
      sound.querySelector(".label").textContent = on ? "Sound on" : "Hear the huddle";
    });
  }

  // only one clip plays at a time
  $$("video[controls]").forEach((v) =>
    v.addEventListener("play", () => {
      $$("video[controls]").forEach((o) => o !== v && o.pause());
      if (heroVideo && !heroVideo.muted) {
        heroVideo.muted = true;
        sound?.setAttribute("aria-pressed", "false");
      }
    })
  );

  /* ---------- squad rail ---------- */
  $$("[data-rail]").forEach((rail) => {
    const track = $(".rail__track", rail);
    const step = () => track.clientWidth * 0.8;
    $("[data-prev]", rail)?.addEventListener("click", () => track.scrollBy({ left: -step(), behavior: "smooth" }));
    $("[data-next]", rail)?.addEventListener("click", () => track.scrollBy({ left: step(), behavior: "smooth" }));
  });

  /* ---------- gallery filter ---------- */
  const filters = $$("[data-filter]");
  filters.forEach((btn) =>
    btn.addEventListener("click", () => {
      const f = btn.dataset.filter;
      filters.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
      $$(".gallery-group").forEach((g) => (g.hidden = f !== "all" && g.dataset.group !== f));
      history.replaceState(null, "", f === "all" ? location.pathname : `#${f}`);
    })
  );
  if (filters.length && location.hash) {
    filters.find((b) => b.dataset.filter === location.hash.slice(1))?.click();
  }

  /* ---------- lightbox ---------- */
  const lb = $("#lightbox");
  if (lb) {
    const img = $("img", lb);
    const cap = $("[data-caption]", lb);
    const count = $("[data-count]", lb);
    let items = [];
    let i = 0;

    const show = () => {
      const it = items[i];
      img.src = it.dataset.full;
      img.alt = it.dataset.alt || "";
      cap.textContent = it.dataset.caption || "";
      count.textContent = `${i + 1} / ${items.length}`;
    };
    const open = (el) => {
      items = $$("[data-full]").filter((x) => !x.closest("[hidden]"));
      i = Math.max(0, items.indexOf(el));
      show();
      lb.classList.add("lightbox--open");
      lb.setAttribute("aria-hidden", "false");
      document.documentElement.style.overflow = "hidden";
      $(".lightbox__close", lb).focus();
    };
    const close = () => {
      lb.classList.remove("lightbox--open");
      lb.setAttribute("aria-hidden", "true");
      document.documentElement.style.overflow = "";
      img.removeAttribute("src");
    };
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
      if (!lb.classList.contains("lightbox--open")) return;
      if (e.key === "Escape") close();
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

  /* ---------- reveals ---------- */
  const io = new IntersectionObserver(
    (entries) =>
      entries.forEach((en) => {
        if (!en.isIntersecting) return;
        en.target.classList.add("in");
        io.unobserve(en.target);
      }),
    { rootMargin: "0px 0px -8% 0px", threshold: 0.08 }
  );
  $$(".reveal").forEach((el) => io.observe(el));
})();
