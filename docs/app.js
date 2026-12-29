/* macscope product page — copy feedback, panel tabs, theme preview */
(() => {
  "use strict";

  const reduceQuery = window.matchMedia("(prefers-reduced-motion: reduce)");
  const EASE = "cubic-bezier(0.16, 1, 0.3, 1)";
  const status = document.getElementById("copy-status");
  const announcers = new WeakMap();

  /* ---------- Copy buttons ---------- */
  const legacyCopy = (text) => {
    const helper = document.createElement("textarea");
    helper.value = text;
    helper.setAttribute("readonly", "");
    helper.style.position = "fixed";
    helper.style.top = "0";
    helper.style.left = "0";
    helper.style.opacity = "0";
    document.body.appendChild(helper);
    helper.select();
    const ok = document.execCommand("copy");
    helper.remove();
    if (!ok) throw new Error("copy failed");
  };

  const announce = (message) => {
    if (!status) return;
    status.textContent = "";
    window.setTimeout(() => {
      status.textContent = message;
    }, 40);
  };

  const flashCopied = (button, label) => {
    const labelEl = button.querySelector(".copy-label");
    if (!labelEl) return;
    window.clearTimeout(announcers.get(button));
    button.dataset.state = "copied";
    labelEl.textContent = "Copied";
    const timer = window.setTimeout(() => {
      delete button.dataset.state;
      labelEl.textContent = "Copy";
    }, 1900);
    announcers.set(button, timer);
    announce(label + " copied to clipboard");
  };

  document.querySelectorAll("[data-copy]").forEach((button) => {
    button.addEventListener("click", async () => {
      const text = button.getAttribute("data-copy") || "";
      const label = button.getAttribute("aria-label") || "Command";
      try {
        await navigator.clipboard.writeText(text);
      } catch {
        try {
          legacyCopy(text);
        } catch {
          announce("Copy failed");
          return;
        }
      }
      flashCopied(button, label);
    });
  });

  /* ---------- Panel tabs ---------- */
  const panelTabs = Array.from(document.querySelectorAll(".panel-tab"));
  const panelList = document.querySelector(".panel-tabs");

  const preloadPanel = (tab) => {
    const panel = document.getElementById(tab.getAttribute("aria-controls"));
    const img = panel && panel.querySelector("img");
    if (img && img.loading !== "eager") img.loading = "eager";
  };

  const fadeIn = (img) => {
    if (reduceQuery.matches || !img || !img.animate) return;
    const run = () => {
      img.animate(
        [{ opacity: 0.35 }, { opacity: 1 }],
        { duration: 180, easing: EASE }
      );
    };
    if (img.complete && img.naturalWidth > 0) run();
    else img.addEventListener("load", run, { once: true });
  };

  const selectPanel = (tab) => {
    if (tab.getAttribute("aria-selected") === "true") return;
    panelTabs.forEach((item) => {
      const on = item === tab;
      item.setAttribute("aria-selected", on ? "true" : "false");
      item.tabIndex = on ? 0 : -1;
      const panel = document.getElementById(item.getAttribute("aria-controls"));
      if (panel) panel.hidden = !on;
    });
    const panel = document.getElementById(tab.getAttribute("aria-controls"));
    const img = panel && panel.querySelector("img");
    if (img) {
      img.loading = "eager";
      fadeIn(img);
    }
    if (panelList && panelList.scrollWidth > panelList.clientWidth + 1) {
      const left = tab.offsetLeft - 16;
      if (typeof panelList.scrollTo === "function") {
        panelList.scrollTo({ left, behavior: reduceQuery.matches ? "auto" : "smooth" });
      } else {
        panelList.scrollLeft = left;
      }
    }
  };

  panelTabs.forEach((tab, index) => {
    tab.addEventListener("click", () => selectPanel(tab));
    tab.addEventListener("pointerenter", () => preloadPanel(tab));
    tab.addEventListener("focus", () => preloadPanel(tab));
    tab.addEventListener("keydown", (event) => {
      let nextIndex = -1;
      if (event.key === "ArrowRight") nextIndex = (index + 1) % panelTabs.length;
      else if (event.key === "ArrowLeft") nextIndex = (index - 1 + panelTabs.length) % panelTabs.length;
      else if (event.key === "Home") nextIndex = 0;
      else if (event.key === "End") nextIndex = panelTabs.length - 1;
      if (nextIndex < 0) return;
      event.preventDefault();
      const next = panelTabs[nextIndex];
      next.focus();
      selectPanel(next);
    });
  });

  /* ---------- Theme preview ---------- */
  const themeOptions = Array.from(document.querySelectorAll(".theme-option"));
  const themeImage = document.getElementById("theme-image");
  const themeName = document.getElementById("theme-name");
  const themeNote = document.getElementById("theme-note");
  const themeBase = "assets/themes/";

  const preloadTheme = (name) => {
    if (!name) return;
    const img = new Image();
    img.src = themeBase + name + ".webp";
  };

  const showTheme = (option, focus) => {
    const name = option.dataset.theme;
    if (!name) return;
    themeOptions.forEach((item) => {
      const on = item === option;
      item.setAttribute("aria-checked", on ? "true" : "false");
      item.tabIndex = on ? 0 : -1;
    });
    if (focus) option.focus();
    if (themeName) themeName.textContent = name;
    if (themeNote) themeNote.textContent = option.dataset.note ? " — " + option.dataset.note : "";
    if (!themeImage) return;
    const next = themeBase + name + ".webp";
    if (themeImage.getAttribute("src") === next) return;
    const alt = "macscope dashboard in the " + name + " theme";
    const animate = () => {
      if (reduceQuery.matches || !themeImage.animate) return;
      themeImage.animate(
        [{ opacity: 0.35 }, { opacity: 1 }],
        { duration: 180, easing: EASE }
      );
    };
    themeImage.addEventListener("load", animate, { once: true });
    themeImage.src = next;
    themeImage.alt = alt;
    if (themeImage.complete && themeImage.naturalWidth > 0) animate();
  };

  themeOptions.forEach((option, index) => {
    option.addEventListener("click", () => showTheme(option, false));
    option.addEventListener("pointerenter", () => preloadTheme(option.dataset.theme));
    option.addEventListener("focus", () => preloadTheme(option.dataset.theme));
    option.addEventListener("keydown", (event) => {
      let nextIndex = -1;
      if (event.key === "ArrowRight" || event.key === "ArrowDown") nextIndex = (index + 1) % themeOptions.length;
      else if (event.key === "ArrowLeft" || event.key === "ArrowUp") nextIndex = (index - 1 + themeOptions.length) % themeOptions.length;
      else if (event.key === "Home") nextIndex = 0;
      else if (event.key === "End") nextIndex = themeOptions.length - 1;
      if (nextIndex < 0) return;
      event.preventDefault();
      showTheme(themeOptions[nextIndex], true);
    });
  });
})();
