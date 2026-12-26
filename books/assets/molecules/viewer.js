// @ts-check
// This module runs only on an individual model's page. The build supplies local
// filenames and the reviewed scene commands. Links never carry Jmol commands.

/**
 * @typedef {{label: string, name: string, detail: string, script: string}} Scene
 * @typedef {{
 *   getAppletHtml: (id: string, options: object) => string,
 *   coverApplet: (applet: object, covered: boolean) => void,
 *   featureDetection: {allowDestroy: boolean},
 *   evaluateVar: (applet: object, expression: string) => number | string,
 *   script: (applet: object, command: string) => void
 * }} JSmol
 */

/** @param {string} id */
function element(id) {
  const node = document.getElementById(id);
  if (!node) throw new Error("Missing viewer element " + id);
  return node;
}

const viewer = element("viewer");
const status = element("status");
const picture = element("picture");
const choices = element("choices");
const toggle = element("still");
const runtime = new URL("../jsmol/", import.meta.url);
const blank = "data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27/%3E";
const reset =
  "frame all; select all; label off; spacefill off; wireframe off; cartoon off; reset; ";
const controls = new Map([
  ["left", "rotate y -20;"],
  ["right", "rotate y 20;"],
  ["in", "zoom * 1.2;"],
  ["out", "zoom / 1.2;"],
]);

/** @type {Scene[]} */
const scenes = JSON.parse(element("study").getAttribute("data-scenes") || "[]");

/** @param {JSmol} jmol @param {object} applet */
function activate(jmol, applet) {
  let active = 0;
  /** @param {number} index */
  function showScene(index) {
    const scene = scenes[index];
    if (!scene) throw new Error("Missing scene");
    active = index;
    jmol.script(applet, reset + scene.script + " select all;");
    Array.from(choices.children).forEach((button, i) =>
      button.setAttribute("aria-pressed", String(i === index)),
    );
    element("name").textContent = scene.name;
    element("detail").textContent = scene.detail;
    status.textContent = scene.label + " view";
  }

  for (const [index, scene] of scenes.entries()) {
    const button = document.createElement("button");
    button.type = "button";
    button.dataset.scene = String(index);
    button.textContent = scene.label;
    button.onclick = () => showScene(index);
    choices.append(button);
  }

  for (const button of document.querySelectorAll("button[data-control]")) {
    button.addEventListener("click", () => {
      const action = button.getAttribute("data-control") || "";
      if (action === "reset") return showScene(active);
      const command = controls.get(action);
      if (command) jmol.script(applet, command);
    });
  }

  /** @param {boolean} still */
  function showStill(still) {
    picture.hidden = !still;
    viewer.style.visibility = still ? "hidden" : "visible";
    toggle.textContent = still ? "Show 3D model" : "Show illustration";
    for (const id of ["tools", "choices", "hint", "name", "detail"]) element(id).hidden = still;
    status.textContent = still ? "Static illustration" : scenes[active]?.label + " view";
  }

  showScene(active);
  toggle.hidden = false;
  toggle.onclick = () => showStill(picture.hidden === true);
  showStill(false);
}

let loading = true;
let check = 0;
const timeout = window.setTimeout(failed, 25000);

function finishLoading() {
  loading = false;
  window.clearInterval(check);
  window.clearTimeout(timeout);
}

function failed() {
  if (!loading) return;
  finishLoading();
  element("name").textContent = "Static illustration";
  element("detail").textContent =
    "You can still inspect the illustration or download the coordinates.";
  status.textContent = "The 3D model could not load.";
}

function initialize() {
  if (!loading) return;
  const host = /** @type {Window & typeof globalThis & {Jmol: JSmol, textbookModel: object}} */ (
    window
  );
  const jmol = host.Jmol;
  if (!jmol) return failed();
  // Each page owns one HTML5 viewer. JSmol's beforeunload teardown can
  // destroy its panel while a resize is pending or the page is cached.
  jmol.featureDetection.allowDestroy = false;
  const options = {
    width: "100%",
    height: "100%",
    color: "0xffffff",
    use: "HTML5",
    deferApplet: true,
    j2sPath: new URL("j2s", runtime).href,
    disableJ2SLoadMonitor: true,
    disableInitialConsole: true,
    allowJavaScript: false,
    appletLoadingImage: blank,
    script:
      "set frank off; set disablePopupMenu true; set zoomLarge false; background white; " +
      "set antialiasDisplay true; set hermiteLevel 5; set refreshing true; " +
      'load "' +
      element("pdb").getAttribute("href") +
      '";',
    /** @param {object} applet */
    readyFunction(applet) {
      if (!loading) return;
      // JSmol signals applet readiness before the PDB is necessarily available.
      check = window.setInterval(() => {
        if (jmol.evaluateVar(applet, "_errormessage")) return failed();
        if (!(Number(jmol.evaluateVar(applet, "{*}.count")) > 0)) return;
        finishLoading();
        activate(jmol, applet);
      }, 100);
    },
  };
  const holder = document.createElement("template");
  holder.innerHTML = jmol.getAppletHtml("textbookModel", options);
  // The illustration supplies loading feedback in place of JSmol's wait image.
  holder.content.querySelector("#textbookModel_waitimage")?.setAttribute("src", blank);
  viewer.replaceChildren(holder.content);
  // Start after insertion. Automatic startup uses a failed directory image
  // request, which can produce a 404 on static hosts without directory listings.
  jmol.coverApplet(host.textbookModel, false);
}

// JSmol accepts runtime overrides in the query string. These pages always use
// the version and HTML5 renderer included with the book.
if (location.search) history.replaceState(history.state, "", location.pathname + location.hash);
status.textContent = "Loading the 3D model...";
const library = document.createElement("script");
library.src = new URL("JSmol.min.js", runtime).href;
library.onerror = failed;
library.onload = initialize;
document.head.append(library);
