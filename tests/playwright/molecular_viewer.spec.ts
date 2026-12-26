import { expect, test } from "@playwright/test";

declare global {
  interface Window {
    Jmol: {
      evaluateVar(applet: unknown, expression: string): unknown;
      getPropertyAsArray(applet: unknown, name: "orientationInfo"): { moveTo: string };
    };
    textbookModel: unknown;
  }
}

// Viewer contract: a .bp-model lesson link opens a generated molecular-viewer page.
// The viewer uses the local JSmol bundle and PDB only after that navigation. The
// accessible labels are defined by the viewer template and controller.

const tasteLesson = "/biochem/ch14/14.08/";

function isViewerRuntime(url: string): boolean {
  return url.includes("/assets/jsmol/") && url.endsWith(".js");
}

function isCoordinateFile(url: string): boolean {
  return url.endsWith(".pdb");
}

test("molecular viewer: students explore the TAS1R3 binding site without loading it on the lesson", async ({
  page,
}) => {
  const requests: string[] = [];
  page.on("request", (request) => requests.push(request.url()));

  await page.goto(tasteLesson);
  await expect(page.getByRole("link", { name: /^Explore in 3D.*TAS1R3/i })).toBeVisible();
  expect(requests.some(isViewerRuntime)).toBe(false);
  expect(requests.some(isCoordinateFile)).toBe(false);

  await page.getByRole("link", { name: /^Explore in 3D.*TAS1R3/i }).click();
  await expect(page.getByRole("heading", { name: /TAS1R3/i, level: 1 })).toBeVisible();
  await expect(page.getByRole("link", { name: /Back to lesson/i })).toBeVisible();
  await expect(page.getByRole("link", { name: /Download PDB/i })).toBeVisible();
  await expect(page.locator("#viewer canvas")).toHaveCount(1);

  for (const name of ["Ribbon", "Space-fill", "Binding site"]) {
    const scene = page.getByRole("button", { name, exact: true });
    await scene.click();
    await expect(scene).toHaveAttribute("aria-pressed", "true");
  }

  await expect
    .poll(() =>
      page.evaluate(() =>
        window.Jmol.evaluateVar(window.textbookModel, "{visible and [LIG]}.count"),
      ),
    )
    .toBe(23);
  await expect
    .poll(() =>
      page.evaluate(() =>
        window.Jmol.evaluateVar(
          window.textbookModel,
          "{visible and (499:A or 500:A or 521:A)}.count",
        ),
      ),
    )
    .toBe(18);

  await expect
    .poll(() =>
      page.evaluate(() => window.Jmol.evaluateVar(window.textbookModel, "{visible}.count")),
    )
    .toBe(41);
  const view = (): Promise<string> =>
    page.evaluate(
      () => window.Jmol.getPropertyAsArray(window.textbookModel, "orientationInfo").moveTo,
    );
  const initial = await view();
  for (const name of ["Rotate left", "Rotate right", "Zoom in", "Zoom out"]) {
    const before = await view();
    await page.getByRole("button", { name, exact: true }).press("Enter");
    await expect.poll(view).not.toEqual(before);
  }
  await page.getByRole("button", { name: "Zoom in" }).click();
  await expect.poll(view).not.toEqual(initial);
  await page.getByRole("button", { name: "Reset view" }).press("Enter");
  await expect.poll(view).toEqual(initial);

  const stillToggle = page.getByRole("button", { name: "Show illustration", exact: true });
  await stillToggle.click();
  await expect(page.getByRole("button", { name: "Show 3D model", exact: true })).toBeVisible();
  await expect(page.locator("#picture")).toBeVisible();
  await page.getByRole("button", { name: "Show 3D model", exact: true }).click();
  await expect(page.locator("#viewer canvas")).toHaveCount(1);
  expect(requests.filter(isCoordinateFile)).toHaveLength(1);
  expect(requests.filter((url) => url.endsWith("_assets/"))).toEqual([]);

  await page.getByRole("link", { name: /Back to lesson/i }).click();
  await expect(page).toHaveURL(/\/biochem\/ch14\/14\.08\/#model-/);
  await expect(page.locator(".bp-model:target")).toContainText("TAS1R3");
});

test("a missing PDB leaves the illustration and return link available", async ({ page }) => {
  await page.route("**/*.pdb", (route) => route.abort());
  await page.goto(tasteLesson);
  await page.getByRole("link", { name: /^Explore in 3D.*TAS1R3/i }).click();
  await expect(page.getByRole("status")).toContainText(/could not load|unavailable/i);
  await expect(page.getByRole("img", { name: /TAS1R3/ })).toBeVisible();
  await expect(page.getByRole("link", { name: "Back to lesson" })).toBeVisible();
});

test("membrane views show both lipid species and both scaffold chains", async ({ page }) => {
  const count = (selection: string): Promise<unknown> =>
    page.evaluate(
      (expression) =>
        window.Jmol.evaluateVar(window.textbookModel, "{visible and " + expression + "}.count"),
      selection,
    );
  await page.goto("/biochem/ch13/13.06/");
  await page.getByRole("link", { name: /^Explore in 3D.*bicelle/i }).click();
  await page.getByRole("button", { name: "Head groups" }).click();
  await expect.poll(() => count("not phosphorus")).toBe(0);
  await expect.poll(() => count("[DMP]")).toBe(84);
  await expect.poll(() => count("[C6D]")).toBe(84);
  await page.getByRole("link", { name: "Back to lesson" }).click();
  await page.getByRole("link", { name: /^Explore in 3D.*nanodisc/i }).click();
  await expect(page.getByRole("button", { name: "Nanodisc" })).toHaveAttribute(
    "aria-pressed",
    "true",
  );
  for (const selection of ["[DMP]", "protein and */2", "protein and */3"]) {
    await expect.poll(() => count(selection)).toBeGreaterThan(0);
  }
  await page.getByRole("button", { name: "Scaffold" }).click();
  await expect.poll(() => count("[DMP]")).toBe(0);
  await expect.poll(() => count("protein")).toBeGreaterThan(0);
});

test.describe("reading without JavaScript", () => {
  test.use({ javaScriptEnabled: false });
  test("the model illustration, download and return link work", async ({ page }) => {
    await page.goto(tasteLesson);
    await page.getByRole("link", { name: /^Explore in 3D.*TAS1R3/i }).click();
    const image = page.getByRole("img", { name: /TAS1R3/ });
    await expect(image).toBeVisible();
    await expect
      .poll(() => image.evaluate((node) => (node as HTMLImageElement).naturalWidth))
      .toBeGreaterThan(0);
    await expect(page.getByRole("link", { name: "Download PDB" })).toHaveAttribute(
      "href",
      /\.pdb$/,
    );
    await expect(page.getByRole("button")).toHaveCount(0);
    await page.getByRole("link", { name: "Back to lesson" }).click();
    await expect(page.locator(".bp-model:target")).toContainText("TAS1R3");
  });
});

test("molecular viewer: a failed JSmol load leaves the lesson image and PDB download usable", async ({
  page,
}) => {
  await page.setViewportSize({ width: 375, height: 800 });
  await page.route("**/assets/jsmol/JSmol.min.js", (route) => route.abort());
  await page.goto(tasteLesson);
  await page.getByRole("link", { name: /^Explore in 3D.*TAS1R3/i }).focus();
  await page.keyboard.press("Enter");

  await expect(page.getByRole("status")).toContainText(/could not load|unavailable/i);
  await expect(page.locator("#picture")).toBeVisible();
  await expect(page.getByRole("link", { name: /Download PDB/i })).toBeVisible();
  await expect(page.locator("body")).toHaveJSProperty("scrollWidth", 375);
});
