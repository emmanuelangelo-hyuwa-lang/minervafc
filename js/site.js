(() => {
  "use strict";
  const all = (selector, root = document) => [...root.querySelectorAll(selector)];

  all("[data-open]").forEach(button => button.addEventListener("click", () => {
    document.getElementById(button.dataset.open).showModal();
  }));
  all("dialog").forEach(dialog => {
    dialog.querySelector("[data-close]")?.addEventListener("click", () => dialog.close());
    if (dialog.classList.contains("panel")) {
      dialog.addEventListener("click", event => {
        if (event.target !== dialog) return;
        const rect = dialog.getBoundingClientRect();
        if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
      });
    }
  });
  window.addEventListener("pageshow", () => document.querySelector("#menu-panel[open]")?.close());
  matchMedia("(min-width: 851px)").addEventListener("change", event => {
    if (event.matches) document.querySelector("#menu-panel[open]")?.close();
  });

  const search = document.querySelector("#search-panel");
  if (search) {
    const input = search.querySelector("input");
    const list = search.querySelector("ul");
    const status = search.querySelector("[data-search-status]");
    const base = search.dataset.base;
    let entries;
    const render = () => {
      if (!entries) return;
      const words = input.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
      const matches = entries.filter(entry => {
        const searchable = [entry.title, entry.type, entry.terms].join(" ").toLowerCase();
        return words.every(word => searchable.includes(word));
      });
      list.replaceChildren();
      status.textContent = words.length ? (matches.length ? matches.length + (matches.length === 1 ? " result" : " results") : "No results. Try a place, team or match.") : "Explore the club";
      (words.length ? matches : matches.slice(0, 7)).forEach(entry => {
        const item = document.createElement("li");
        const a = document.createElement("a");
        const tag = document.createElement("small");
        a.href = base + entry.url;
        a.textContent = entry.title;
        tag.textContent = entry.type;
        a.append(tag);
        item.append(a);
        list.append(item);
      });
    };
    input.addEventListener("input", render);
    document.querySelector('[data-open="search-panel"]').addEventListener("click", async () => {
      input.focus();
      if (!entries) {
        status.textContent = "Loading the club index…";
        try {
          const response = await fetch(base + "js/search-index.json");
          if (!response.ok) throw new Error("Index unavailable");
          entries = await response.json();
        } catch {
          status.textContent = "Search could not load. Close and reopen it to retry.";
          return;
        }
      }
      render();
    });
    list.addEventListener("click", event => {
      if (event.target.closest("a")) search.close();
    });
  }

  const filters = all("[data-news-filter]");
  filters.forEach(button => button.addEventListener("click", () => {
    filters.forEach(item => item.setAttribute("aria-pressed", String(item === button)));
    all("[data-category]").forEach(card => {
      card.hidden = button.dataset.newsFilter !== "All stories" && card.dataset.category !== button.dataset.newsFilter;
    });
  }));

  all(".film-grid").forEach(room => {
    const video = room.querySelector("video");
    const choices = all("[data-film]", room);
    const select = link => {
      const label = link.querySelector("span").textContent;
      choices.forEach(item => item.setAttribute("aria-current", String(item === link)));
      if (video.src !== link.href) {
        video.poster = link.querySelector("img").src;
        video.src = link.href;
      }
      room.querySelector("[data-film-label]").textContent = label;
      video.setAttribute("aria-label", label);
      video.play().catch(() => {});
    };
    choices.forEach(link => link.addEventListener("click", event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      select(link);
    }));
    document.querySelector('a.watch[href="#films"]')?.addEventListener("click", () => select(choices[0]));
  });

  const albums = all("[data-album]");
  if (albums.length) {
    const sync = () => {
      const selected = albums.find(link => link.dataset.album === location.hash.slice(1)) || albums[0];
      albums.forEach(link => link.setAttribute("aria-current", String(link === selected)));
      all("[data-group]").forEach(group => {
        group.hidden = selected.dataset.album !== "all" && group.dataset.group !== selected.dataset.album;
        if (group.hidden) all("video", group).forEach(video => video.pause());
      });
    };
    albums.forEach(link => link.addEventListener("click", event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      if (location.href !== link.href) history.pushState(null, "", link.href);
      sync();
    }));
    window.addEventListener("hashchange", sync);
    window.addEventListener("popstate", sync);
    window.addEventListener("pageshow", sync);
    sync();
  }

  const viewer = document.querySelector("#photo-panel");
  if (viewer) {
    const image = viewer.querySelector("img");
    let photos = [];
    let index = 0;
    let startX;
    const show = step => {
      index = (index + step + photos.length) % photos.length;
      const link = photos[index];
      image.src = link.href;
      image.alt = link.querySelector("img").alt;
      viewer.querySelector("[data-caption]").textContent = link.dataset.caption;
      viewer.querySelector("[data-count]").textContent = "Photo " + (index + 1) + " / " + photos.length;
    };
    all("[data-photo]").forEach(link => link.addEventListener("click", event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      photos = all("[data-photo]", link.closest("[data-group]") || document);
      index = photos.indexOf(link);
      show(0);
      viewer.showModal();
    }));
    all("[data-step]", viewer).forEach(button => button.addEventListener("click", () => show(Number(button.dataset.step))));
    viewer.addEventListener("keydown", event => {
      if (event.key === "ArrowLeft") show(-1);
      if (event.key === "ArrowRight") show(1);
    });
    viewer.addEventListener("touchstart", event => {startX = event.touches[0].clientX;}, {passive:true});
    viewer.addEventListener("touchend", event => {
      const distance = event.changedTouches[0].clientX - startX;
      if (Math.abs(distance) > 60) show(distance < 0 ? 1 : -1);
    }, {passive:true});
    viewer.addEventListener("close", () => image.removeAttribute("src"));
  }
})();
