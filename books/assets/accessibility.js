// Keep Material's toggle state and visual transitions in sync with keyboard focus.
function enhanceMaterialAccessibility() {
  const drawer = document.querySelector(".md-sidebar--primary");
  const navigation = drawer?.querySelector(".md-nav--primary");
  const drawerToggle = document.getElementById("__drawer");
  const drawerLabel = document.querySelector(".md-header__button[for=__drawer]");
  const drawerTitle = navigation?.querySelector(":scope > .md-nav__title");
  const search = document.querySelector(".md-search");
  const searchToggle = document.getElementById("__search");
  const searchLabel = document.querySelector(".md-header__button[for=__search]");
  const searchCloseLabel = search?.querySelector(".md-search__icon[for=__search]");
  const query = search?.querySelector(".md-search__input");
  const wideNav = matchMedia("(min-width: 76.25em)");
  const wideSearch = matchMedia("(min-width: 60em)");

  const activeScheme = document.body.dataset.mdColorScheme;
  for (const radio of document.querySelectorAll(
    'input[type="radio"][data-md-color-scheme="default"], input[type="radio"][data-md-color-scheme="slate"]',
  )) {
    const scheme = radio.dataset.mdColorScheme;
    radio.setAttribute("aria-label", scheme === "slate" ? "Dark mode" : "Light mode");
    radio.checked = scheme === activeScheme;
  }

  function replaceToggleLabel(label, name, controls) {
    const toggle = label.control;
    const button = document.createElement("button");
    button.type = "button";
    button.className = label.className;
    // Material's media queries and icon styling use this attribute selector.
    button.setAttribute("for", toggle.id);
    if (name) button.setAttribute("aria-label", name);
    if (controls) button.setAttribute("aria-controls", controls);
    button.append(...label.childNodes);
    button.addEventListener("click", () => toggle.click());
    label.replaceWith(button);
    return button;
  }

  function wrapTab(event, panel) {
    const stops = Array.from(
      panel.querySelectorAll("a[href], button, input, summary, [tabindex]"),
    ).filter(
      (node) =>
        node.tabIndex >= 0 &&
        !node.closest("[inert]") &&
        node.getClientRects().length &&
        getComputedStyle(node).visibility === "visible",
    );
    const first = stops[0];
    const last = stops.at(-1);
    if (event.shiftKey ? event.target === first : event.target === last) {
      event.preventDefault();
      (event.shiftKey ? last : first).focus();
    }
  }

  if (navigation && drawerTitle && drawerToggle && drawerLabel) {
    drawer.id = "bp-navigation";
    const drawerTrigger = replaceToggleLabel(drawerLabel, "Open navigation", drawer.id);
    drawerTrigger.setAttribute("aria-haspopup", "dialog");

    const title = document.createElement("span");
    title.textContent = drawerTitle.textContent.trim();
    const drawerHeading = document.createElement("div");
    drawerHeading.className = drawerTitle.className;
    drawerHeading.setAttribute("for", drawerToggle.id);
    const close = document.createElement("button");
    close.type = "button";
    close.className = "bp-drawer-close";
    close.textContent = "Close navigation";
    close.addEventListener("click", () => drawerToggle.click());
    drawerHeading.append(drawerTitle.querySelector(".md-logo"), close, title);
    drawerTitle.replaceWith(drawerHeading);

    const panels = Array.from(navigation.querySelectorAll(".md-nav__toggle ~ .md-nav"), (panel) => {
      const toggle = panel.parentElement.querySelector(":scope > .md-nav__toggle");
      const label = panel.parentElement.querySelector(`.md-nav__link[for="${toggle.id}"]`);
      const back = panel.querySelector(":scope > .md-nav__title");
      const name = back.textContent.trim();
      panel.id = `${toggle.id}_panel`;
      panel.removeAttribute("aria-labelledby");
      panel.removeAttribute("aria-expanded");
      panel.setAttribute("aria-label", name);
      const trigger = replaceToggleLabel(label, label.textContent.trim() ? "" : name, panel.id);
      replaceToggleLabel(back, `Back from ${name}`);
      return { panel, toggle, trigger };
    });
    const background = document.querySelectorAll(
      ".md-header, .md-content, .md-sidebar--secondary, .md-footer, .md-top, .md-skip",
    );
    let inactive = new Set();
    let visible = close;

    function syncDrawer() {
      const mobile = !wideNav.matches;
      const open = mobile && drawerToggle.checked;
      drawerTrigger.setAttribute("aria-expanded", String(open));
      drawer.inert = mobile && !open;
      close.hidden = !mobile;
      title.hidden = mobile;
      if (open) {
        drawer.setAttribute("role", "dialog");
        drawer.setAttribute("aria-label", "Book navigation");
        drawer.setAttribute("aria-modal", "true");
      } else {
        drawer.removeAttribute("role");
        drawer.removeAttribute("aria-label");
        drawer.removeAttribute("aria-modal");
      }
      for (const node of background) node.inert = open;

      const nextInactive = new Set();
      for (const { panel, toggle, trigger } of panels) {
        trigger.setAttribute("aria-expanded", String(toggle.checked));
        if (mobile && !toggle.checked) nextInactive.add(panel);
      }
      // Mobile submenus slide over their ancestors, including the parent menu's links.
      visible = close;
      let pane = navigation;
      while (open) {
        const child = pane.querySelector(":scope > ul > li > .md-nav__toggle:checked ~ .md-nav");
        if (!child) break;
        for (const node of pane.querySelectorAll(":scope > :first-child, :scope > ul > li")) {
          if (!node.contains(child)) nextInactive.add(node);
        }
        for (const node of child.parentElement.children) {
          if (node !== child) nextInactive.add(node);
        }
        visible = child.querySelector(":scope > .md-nav__title");
        pane = child;
      }
      for (const node of inactive) {
        if (!nextInactive.has(node)) node.inert = false;
      }
      for (const node of nextInactive) node.inert = true;
      inactive = nextInactive;
    }

    drawerToggle.addEventListener("change", () => {
      syncDrawer();
      if (!wideNav.matches) {
        (drawerToggle.checked ? visible : drawerTrigger).focus({ preventScroll: true });
      }
    });
    for (const { toggle, trigger } of panels) {
      toggle.addEventListener("change", () => {
        syncDrawer();
        if (!wideNav.matches && drawerToggle.checked) {
          (toggle.checked ? visible : trigger).focus({ preventScroll: true });
        }
      });
    }
    drawer.addEventListener("keydown", (event) => {
      if (wideNav.matches || !drawerToggle.checked) return;
      if (event.key === "Escape") {
        event.preventDefault();
        drawerToggle.click();
      } else if (event.key === "Tab") {
        wrapTab(event, drawer);
      }
    });
    wideNav.addEventListener("change", () => {
      if (wideNav.matches && drawerToggle.checked) drawerToggle.click();
      else syncDrawer();
    });
    syncDrawer();
  }

  if (search && searchToggle && searchLabel && searchCloseLabel && query) {
    search.id = "bp-search";
    const searchTrigger = replaceToggleLabel(searchLabel, "Open search", search.id);
    const searchClose = replaceToggleLabel(searchCloseLabel, "Close search");
    searchTrigger.setAttribute("aria-haspopup", "dialog");
    const results = search.querySelector(".md-search__scrollwrap");
    const header = search.closest(".md-header__inner");
    const background = [
      ...Array.from(header.children).filter((node) => node !== search),
      ...document.querySelectorAll(".md-container, .md-skip"),
    ];
    let wasOpen = false;
    let tabbingOut = false;

    function syncSearch() {
      const open = searchToggle.checked;
      search.inert = !wideSearch.matches && !open;
      searchTrigger.setAttribute("aria-expanded", String(open));
      searchClose.tabIndex = open && !wideSearch.matches ? 0 : -1;
      searchClose.toggleAttribute("inert", wideSearch.matches);
      results.inert = !open;
      for (const node of background) node.inert = open;
      if (open) {
        search.setAttribute("role", "dialog");
        search.setAttribute("aria-label", "Site search");
        search.setAttribute("aria-modal", "true");
        if (!wasOpen) query.focus();
      } else {
        search.removeAttribute("role");
        search.removeAttribute("aria-label");
        search.removeAttribute("aria-modal");
        if (wasOpen && !tabbingOut) {
          const target = wideSearch.matches ? header.querySelector(".md-logo") : searchTrigger;
          target.focus();
        }
      }
      wasOpen = open;
    }

    search.addEventListener("keydown", (event) => {
      if (!searchToggle.checked) return;
      if (event.key === "Tab") {
        // Tab leaves the desktop field in header order. The phone layout
        // fills the screen and keeps keyboard focus inside search.
        event.stopPropagation();
        if (wideSearch.matches) {
          tabbingOut = true;
          query.focus();
          searchToggle.click();
          tabbingOut = false;
        } else {
          wrapTab(event, search);
        }
      } else if (event.target === searchClose && (event.key === " " || event.key === "Enter")) {
        event.stopPropagation();
      }
    });

    // Material opens search by focusing the query. Reveal the inert mobile
    // panel first when its existing keyboard shortcuts are used.
    document.addEventListener("keydown", (event) => {
      if (
        !search.inert ||
        !["f", "s", "/"].includes(event.key) ||
        event.altKey ||
        event.metaKey ||
        event.ctrlKey ||
        event.isComposing ||
        event.target.closest?.("input, select, textarea, [contenteditable]") ||
        drawerToggle?.checked
      ) {
        return;
      }
      event.preventDefault();
      event.stopPropagation();
      searchToggle.click();
    });
    searchToggle.addEventListener("change", syncSearch);
    wideSearch.addEventListener("change", syncSearch);
    syncSearch();
  }

  // Material renders these wrappers before extra_javascript runs.
  const tables = new ResizeObserver((entries) => {
    for (const { target } of entries) {
      const wrapper = target.closest(".md-typeset__scrollwrap");
      if (wrapper.scrollWidth > wrapper.clientWidth) wrapper.tabIndex = 0;
      else wrapper.removeAttribute("tabindex");
    }
  });
  for (const wrapper of document.querySelectorAll(".md-typeset__scrollwrap")) {
    tables.observe(wrapper);
    // The wrapper can hold the same width while its table grows or shrinks.
    tables.observe(wrapper.firstElementChild);
  }
}

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", enhanceMaterialAccessibility, { once: true });
} else {
  enhanceMaterialAccessibility();
}
