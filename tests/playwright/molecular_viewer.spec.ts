import { text } from "node:stream/consumers";
import { expect, type Page, test } from "@playwright/test";

declare global {
  interface Window {
    Jmol: {
      evaluateVar(applet: unknown, expression: string): unknown;
      getPropertyAsArray(applet: unknown, name: "orientationInfo"): { moveTo: string };
    };
    textbookModel: unknown;
  }
}

const tasteLesson = "/biochem/ch14/14.08/";

function visibleAtoms(page: Page, selection: string): Promise<unknown> {
  return page.evaluate(
    (expression) =>
      window.Jmol.evaluateVar(window.textbookModel, "{visible and " + expression + "}.count"),
    selection,
  );
}

test("molecular viewer: students explore the TAS1R3 binding site without loading it on the lesson", async ({
  page,
}) => {
  const requests: string[] = [];
  page.on("request", (request) => {
    const path = new URL(request.url()).pathname;
    if (path.includes("/assets/jsmol/") || path.endsWith(".pdb")) requests.push(path);
  });

  await page.goto(tasteLesson);
  expect(requests).toEqual([]);
  await page.getByRole("link", { name: /^Explore in 3D.*TAS1R3/i }).click();
  const site = page.getByRole("button", { name: "Binding site", exact: true });
  await site.click();
  await expect(site).toHaveAttribute("aria-pressed", "true");

  // Met1 and sucrose share residue number 1. Only the ligand and its contacts belong here.
  await expect.poll(() => visibleAtoms(page, "[LIG]")).toBe(23);
  await expect.poll(() => visibleAtoms(page, "(499:A or 500:A or 521:A)")).toBe(18);
  await expect.poll(() => visibleAtoms(page, "not ([LIG] or 499:A or 500:A or 521:A)")).toBe(0);

  const view = (): Promise<string> =>
    page.evaluate(
      () => window.Jmol.getPropertyAsArray(window.textbookModel, "orientationInfo").moveTo,
    );
  const initial = await view();
  await page.getByRole("button", { name: "Rotate left" }).press("Enter");
  await expect.poll(view).not.toEqual(initial);
  const rotated = await view();
  await page.getByRole("button", { name: "Zoom in" }).press("Enter");
  await expect.poll(view).not.toEqual(rotated);
  await page.getByRole("button", { name: "Reset view" }).press("Enter");
  await expect.poll(view).toEqual(initial);

  await page.getByRole("button", { name: "Show illustration" }).click();
  await expect(page.getByRole("img", { name: /TAS1R3/ })).toBeVisible();
  await page.getByRole("button", { name: "Show 3D model" }).click();
  await expect(page.locator("#viewer canvas")).toBeVisible();
  expect(requests.filter((path) => path.endsWith(".pdb"))).toHaveLength(1);

  await page.getByRole("link", { name: /Back to lesson/i }).click();
  await expect(page.locator(".bp-model:target")).toContainText("TAS1R3");
});

for (const [resource, pattern] of [
  ["PDB", "**/*.pdb"],
  ["JSmol", "**/assets/jsmol/JSmol.min.js"],
] as const) {
  test(`a failed ${resource} load keeps the illustration and lesson links usable`, async ({
    page,
  }) => {
    await page.route(pattern, (route) => route.abort());
    await page.goto(tasteLesson);
    await page.getByRole("link", { name: /^Explore in 3D.*TAS1R3/i }).click();
    await expect(page.getByRole("status")).toContainText(/could not load|unavailable/i);
    await expect(page.getByRole("img", { name: /TAS1R3/ })).toBeVisible();
    await expect(page.getByRole("link", { name: "Back to lesson" })).toBeVisible();
    await expect(page.getByRole("link", { name: /Download PDB/i })).toBeVisible();
  });
}

test("membrane views show both lipid species and both scaffold chains", async ({ page }) => {
  await page.goto("/biochem/ch13/13.06/");
  await page.getByRole("link", { name: /^Explore in 3D.*bicelle/i }).click();
  await page.getByRole("button", { name: "Head groups" }).click();
  await expect.poll(() => visibleAtoms(page, "not phosphorus")).toBe(0);
  await expect.poll(() => visibleAtoms(page, "[DMP]")).toBe(84);
  await expect.poll(() => visibleAtoms(page, "[C6D]")).toBe(84);
  await page.getByRole("link", { name: "Back to lesson" }).click();
  await page.getByRole("link", { name: /^Explore in 3D.*nanodisc/i }).click();
  const scaffold = page.getByRole("button", { name: "Scaffold" });
  await expect(scaffold).toBeVisible();
  for (const selection of ["[DMP]", "protein and */2", "protein and */3"]) {
    await expect.poll(() => visibleAtoms(page, selection)).toBeGreaterThan(0);
  }
  await scaffold.click();
  await expect.poll(() => visibleAtoms(page, "[DMP]")).toBe(0);
  await expect.poll(() => visibleAtoms(page, "protein")).toBeGreaterThan(0);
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
    await page.getByRole("link", { name: "Back to lesson" }).click();
    await expect(page.locator(".bp-model:target")).toContainText("TAS1R3");
  });
});

test("downloaded TAS1R3 coordinates contain the ligand selected by the saved view", async ({
  page,
}) => {
  await page.goto(tasteLesson);
  const model = page.locator(".bp-model").filter({ hasText: "TAS1R3" });
  const downloadText = async (name: RegExp): Promise<string> => {
    const pending = page.waitForEvent("download");
    await model.getByRole("link", { name }).click();
    const file = await pending;
    return text(await file.createReadStream());
  };
  const coordinates = await downloadText(/Download PDB/i);
  await model.getByText("Original iCn3D view", { exact: true }).click();
  const view = await downloadText(/Download saved view/i);
  expect(coordinates).toMatch(/^ATOM +\d+/m);
  const picked = /^pickatom +(\d+)/m.exec(view);
  expect(picked, "The saved view should select a sucrose atom").not.toBeNull();
  const ligandAtoms = coordinates
    .split("\n")
    .filter((line) => line.startsWith("HETATM") && line.slice(17, 20) === "LIG")
    .map((line) => line.slice(6, 11).trim());
  expect(ligandAtoms).toContain(picked?.[1]);
});
