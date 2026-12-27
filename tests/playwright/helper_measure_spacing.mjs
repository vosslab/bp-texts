import { chromium } from "playwright";

const baseAddress = process.argv[2];
if (!baseAddress) {
  process.stderr.write(
    "Usage: node tests/playwright/helper_measure_spacing.mjs <preview-url> [relative-route ...]\n",
  );
  process.exit(2);
}
const baseUrl = new URL(baseAddress.endsWith("/") ? baseAddress : `${baseAddress}/`);

const routes = process.argv.slice(3);
if (routes.length === 0) {
  routes.push("biochem/ch02/", "biochem/ch02/02.04/", "biochem/ch04/04.07.04/");
}

const viewports = [
  { width: 1366, height: 768 },
  { width: 390, height: 844 },
];
const browser = await chromium.launch({ headless: true });
const rows = [];

try {
  for (const viewport of viewports) {
    const page = await browser.newPage({
      viewport,
      reducedMotion: "reduce",
    });

    for (const route of routes) {
      const url = new URL(route, baseUrl);
      if (url.origin !== baseUrl.origin) {
        throw new Error(`Route must stay on the preview origin: ${route}`);
      }
      const response = await page.goto(url.href, { waitUntil: "domcontentloaded" });
      if (!response?.ok()) {
        throw new Error(`Preview returned ${response?.status() ?? "no response"}: ${url.href}`);
      }
      await page.waitForFunction(
        () =>
          !document.querySelector(".bp-molecule #tools[hidden]") ||
          document.querySelector(".bp-molecule #status")?.textContent ===
            "The 3D model could not load.",
      );
      await page.evaluate(async () => {
        await document.fonts.ready;
      });

      const initial = await page.evaluate(() => {
        const pageTop = (element) =>
          element ? Math.round(element.getBoundingClientRect().top + scrollY) : null;
        const isRendered = (element) => {
          if (!element) return false;
          if (element.closest('[hidden], [aria-hidden="true"]')) return false;
          const rect = element.getBoundingClientRect();
          return (
            rect.width > 0 &&
            rect.height > 0 &&
            element.checkVisibility({ visibilityProperty: true, opacityProperty: true })
          );
        };
        const header = document.querySelector(".md-header");
        const headerStyle = header && getComputedStyle(header);
        const headerRect = header?.getBoundingClientRect();
        const headerBottom =
          header &&
          headerStyle.display !== "none" &&
          ["fixed", "sticky"].includes(headerStyle.position) &&
          headerRect.bottom > 0
            ? headerRect.bottom
            : 0;
        const isCompleteInViewport = (element) => {
          if (!isRendered(element)) return false;
          const rect = element.getBoundingClientRect();
          if (
            rect.top < headerBottom ||
            rect.bottom > innerHeight ||
            rect.left < 0 ||
            rect.right > innerWidth
          )
            return false;
          return true;
        };
        const title = document.querySelector("h1");
        const objective = document.querySelector(".bp-bookend--objectives li");
        const cardHeading = document.querySelector(".bp-cards h2 a");
        const lesson = document.querySelector(
          ".bp-textbook > :not(h1):not(.bp-cards):not(.bp-goals)",
        );
        const content =
          cardHeading || lesson || document.querySelector("#frame, .bp-catalog__book-details h2 a");
        const taskControls = [
          ...document.querySelectorAll(
            ".bp-card h2 a[href], .bp-textbook a[href], .bp-textbook summary, .bp-textbook button, .bp-catalog__book-details a[href], #tools a[href], #tools button:enabled",
          ),
        ].filter(
          (element) =>
            !element.matches("a.headerlink, :disabled, [aria-disabled='true']") &&
            isRendered(element),
        );
        const control = taskControls[0];
        const cards = [...document.querySelectorAll(".bp-card")];
        const completeCards = cards.filter(isCompleteInViewport).length;
        const completeControls = taskControls.filter(isCompleteInViewport).length;
        const completeParagraphs = [...document.querySelectorAll(".bp-textbook > p")].filter(
          isCompleteInViewport,
        ).length;
        return {
          titleY: pageTop(title),
          objectiveY: pageTop(objective),
          contentY: pageTop(content),
          lessonY: pageTop(lesson),
          contentKind: cardHeading
            ? "card"
            : content?.id === "frame"
              ? "frame"
              : content
                ? "text"
                : "—",
          controlY: pageTop(control),
          controlKind: control?.matches("summary")
            ? "summary"
            : control?.matches("a")
              ? "link"
              : control?.matches("button")
                ? "button"
                : "—",
          completeCards,
          completeControls,
          completeParagraphs,
        };
      });

      await page.evaluate(() => scrollTo(0, Math.min(500, document.documentElement.scrollHeight)));
      await page.evaluate(
        () => new Promise((resolve) => requestAnimationFrame(() => requestAnimationFrame(resolve))),
      );
      const persistentPercent = await page.evaluate(() => {
        const header = document.querySelector(".md-header");
        const headerRect = header?.getBoundingClientRect();
        const headerStyle = header && getComputedStyle(header);
        const headerHeight =
          header &&
          headerStyle.display !== "none" &&
          headerStyle.visibility !== "hidden" &&
          headerRect.width > 0
            ? Math.max(0, Math.min(innerHeight, headerRect.bottom) - Math.max(0, headerRect.top))
            : 0;
        let sidebarArea = 0;
        for (const sidebar of document.querySelectorAll(".md-sidebar__scrollwrap")) {
          const style = getComputedStyle(sidebar);
          const rect = sidebar.getBoundingClientRect();
          if (style.display === "none" || style.visibility === "hidden") continue;
          const width = Math.max(0, Math.min(innerWidth, rect.right) - Math.max(0, rect.left));
          const top = Math.max(headerHeight, 0, rect.top);
          const bottom = Math.min(innerHeight, rect.bottom);
          sidebarArea += width * Math.max(0, bottom - top);
        }
        const area = headerHeight * innerWidth + sidebarArea;
        return Math.round((1000 * area) / (innerWidth * innerHeight)) / 10;
      });

      rows.push([
        `/${url.pathname.replace(/^\/+/, "")}`,
        viewport.width,
        initial.titleY,
        initial.objectiveY,
        initial.lessonY,
        initial.contentY === null
          ? "—"
          : `${initial.contentY} (${Math.round((100 * initial.contentY) / viewport.height)}%) ${initial.contentKind}`,
        initial.controlY,
        initial.controlKind,
        initial.completeCards,
        initial.completeControls,
        initial.completeParagraphs,
        `${persistentPercent}%`,
      ]);
    }
    await page.close();
  }
} finally {
  await browser.close();
}

const headings = [
  "path",
  "width",
  "titleY",
  "objectiveY",
  "lessonY",
  "firstContent",
  "firstControlY",
  "firstControlKind",
  "completeCards",
  "completeControls",
  "completeParagraphs",
  "persistentNav",
];
process.stdout.write(`${headings.join("\t")}\n${rows.map((row) => row.join("\t")).join("\n")}\n`);
