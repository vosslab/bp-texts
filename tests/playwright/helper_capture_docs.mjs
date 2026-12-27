// Run from the repository root against a local build. See docs/USAGE.md.
import { execFileSync } from "node:child_process";
import { writeFile } from "node:fs/promises";
import { chromium } from "playwright";

const preview = process.argv[2];
if (!preview) throw new Error("Expected the preview URL, including any site prefix.");
const base = new URL("biochem/", preview.endsWith("/") ? preview : preview + "/");
const browser = await chromium.launch();

try {
  const page = await browser.newPage({
    viewport: { width: 960, height: 788 },
    deviceScaleFactor: 2,
    colorScheme: "light",
    reducedMotion: "reduce",
  });

  async function openLesson(path) {
    const response = await page.goto(new URL(path, base).href, { waitUntil: "load" });
    if (!response?.ok()) throw new Error("Failed to open " + path);
    await page.evaluate(() => document.fonts.ready);
  }

  async function capture(name) {
    const image = await page.screenshot({ animations: "disabled" });
    const webp = execFileSync("cwebp", ["-quiet", "-q", "90", "-o", "-", "--", "-"], {
      input: image,
    });
    const output = "docs/screenshots/" + name + ".webp";
    await writeFile(output, webp);
    process.stdout.write(`${new Date().toISOString()} ${output} ${page.url()}\n`);
  }

  await openLesson("ch05/");
  await page
    .locator(".bp-card img")
    .evaluateAll((images) => Promise.all(images.map((image) => image.decode())));
  await capture("bp_protein_purification");

  await page.setViewportSize({ width: 860, height: 448 });
  await openLesson("back/subject_index/");
  const example = page.getByRole("link", { name: "2.4.4 How a buffer responds", exact: true });
  await page.getByText("binding", { exact: true }).evaluate((node) => {
    window.scrollBy(0, node.getBoundingClientRect().top - 60);
  });
  await capture("bp_subject_index");

  await example.click();
  await page.setViewportSize({ width: 860, height: 560 });
  await page.locator('img[src$="titration.svg"]').evaluate((image) => image.decode());
  await page.locator("#how-a-buffer-responds").evaluate((heading) => {
    window.scrollBy(0, heading.getBoundingClientRect().top - 64);
  });
  await capture("bp_buffer_example");

  await page.setViewportSize({ width: 960, height: 700 });
  await openLesson("ch14/14.08/");
  await page.getByRole("link", { name: /^Explore in 3D.*TAS1R3/i }).click();
  await page.getByRole("button", { name: "Binding site", exact: true }).click();
  await page.waitForFunction(
    () => window.Jmol.evaluateVar(window.textbookModel, "{visible and [LIG]}.count") === 23,
  );
  await capture("tas1r3_jsmol_binding_site");
} finally {
  await browser.close();
}
