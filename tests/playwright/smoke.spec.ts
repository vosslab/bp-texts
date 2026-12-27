import { expect, test } from "@playwright/test";

test("students follow a section thumbnail from the book home and return by breadcrumb", async ({
  page,
}) => {
  await page.goto("/biochem/");
  for (const [card, title] of [
    ["Unit 1 Proteins", "Unit 1. Proteins"],
    ["Chapter 5 Protein Purification", "5 Protein Purification"],
  ] as const) {
    await page
      .getByRole("heading", { name: card, level: 2, exact: true })
      .getByRole("link")
      .click();
    await expect(page.getByRole("heading", { name: title, level: 1 })).toBeVisible();
  }

  const sections = page.getByRole("navigation", { name: "Sections", exact: true });
  const chromatography = sections.getByRole("link", { name: "5.3 Chromatography", exact: true });
  await chromatography.locator("img").click();
  await expect(page.getByRole("heading", { level: 1, name: "5.3 Chromatography" })).toBeVisible();

  const subsections = page.getByRole("navigation", { name: "Subsections", exact: true });
  const ionExchange = subsections.getByRole("article").filter({ hasText: "5.3.3" });
  const summary = await ionExchange.locator(".bp-card__summary").innerText();
  expect(summary).toMatch(/\S/);
  const thumbnail = ionExchange.locator("img");
  const artwork = await thumbnail.evaluate((image: HTMLImageElement) => image.src);
  await thumbnail.click();
  const objectives = page.locator(".bp-textbook > h1 + .bp-bookend--objectives");
  await expect(objectives.getByRole("heading", { name: "Learning Objectives" })).toBeVisible();
  await expect(objectives.locator("img")).toHaveJSProperty("src", artwork);
  await expect(page.getByText(summary, { exact: true })).toHaveCount(0);

  const breadcrumbs = page.getByRole("navigation", { name: "Breadcrumbs" });
  await expect(breadcrumbs.getByRole("link").first()).toHaveAccessibleName("Unit 1: Proteins");
  await breadcrumbs.getByRole("link", { name: "Ch 5: Protein Purification" }).click();
  await expect(
    page.getByRole("heading", { name: "5 Protein Purification", level: 1 }),
  ).toBeVisible();
});

test("paired figure panels stay centered side by side and when stacked", async ({ page }) => {
  await page.goto("/biochem/ch07/07.02.01/");
  const pair = page.locator(".bp-textbook > p:has(> img + img)");
  await pair.scrollIntoViewIfNeeded();
  await pair.evaluate(async (row) => {
    await Promise.all([...row.querySelectorAll("img")].map((img) => img.decode()));
  });
  for (const width of [1366, 390]) {
    await page.setViewportSize({ width, height: 844 });
    const { first, second, center } = await pair.evaluate((row) => {
      const column = row.closest(".bp-textbook")!.getBoundingClientRect();
      const panels = row.querySelectorAll("img");
      return {
        first: panels.item(0).getBoundingClientRect().toJSON(),
        second: panels.item(1).getBoundingClientRect().toJSON(),
        center: column.left + column.width / 2,
      };
    });
    if (width === 1366) {
      expect(first.right).toBeLessThan(second.left);
      expect((first.left + second.right) / 2).toBeCloseTo(center, 0);
    } else {
      expect(first.bottom).toBeLessThan(second.top);
      for (const panel of [first, second]) {
        expect(panel.left + panel.width / 2).toBeCloseTo(center, 0);
      }
    }
  }
});

test("keyboard: students can reach mobile navigation, search, and page content", async ({
  page,
}) => {
  await page.setViewportSize({ width: 375, height: 812 });
  await page.emulateMedia({ colorScheme: "light" });
  await page.goto("/biochem/");

  const skip = page.getByRole("link", { name: "Skip to content" });
  const openNavigation = page.getByRole("button", { name: "Open navigation" });
  await page.keyboard.press("Tab");
  await expect(skip).toBeFocused();
  await page.keyboard.press("Tab");
  await expect(openNavigation).toBeFocused();
  await page.keyboard.press("Enter");

  const navigation = page.getByRole("dialog", { name: "Book navigation" });
  await expect(navigation).toBeVisible();
  await expect(
    page.getByRole("button", { name: "Back from Upper-Level Introductory Biochemistry" }),
  ).toBeFocused();
  await page.keyboard.press("Escape");
  await expect(navigation).toHaveCount(0);
  await expect(openNavigation).toBeFocused();

  await page.keyboard.press("Tab");
  const lightMode = page.getByRole("radio", { name: "Light mode" });
  const darkMode = page.getByRole("radio", { name: "Dark mode" });
  await expect(lightMode).toBeFocused();
  await expect(lightMode).toBeChecked();
  await page.keyboard.press("ArrowRight");
  await expect(darkMode).toBeFocused();
  await expect(darkMode).toBeChecked();
  await page.keyboard.press("Tab");
  const openSearch = page.getByRole("button", { name: "Open search" });
  await expect(openSearch).toBeFocused();
  await page.keyboard.press("Enter");
  const search = page.getByRole("dialog", { name: "Site search" });
  const searchField = search.getByRole("textbox", { name: "Search" });
  await expect(searchField).toBeFocused();
  await page.keyboard.press("Escape");
  await expect(search).toHaveCount(0);
  await expect(openSearch).toBeFocused();

  await page.reload();
  await page.keyboard.press("Tab");
  await page.keyboard.press("Enter");
  await expect(
    page.getByRole("heading", { name: "Upper-Level Introductory Biochemistry", level: 1 }),
  ).toBeFocused();
});

// Chapter 13 has long section titles and enough cards to exercise both column layouts.
for (const [width, colorScheme] of [
  [375, "dark"],
  [1280, "light"],
] as const) {
  test(`section previews fit at ${width}px in ${colorScheme} mode`, async ({ page }, info) => {
    await page.setViewportSize({ width, height: 812 });
    await page.emulateMedia({ colorScheme });
    await page.goto("/biochem/ch13/");
    await expect(
      page.getByRole("radio", { name: new RegExp(colorScheme + " mode", "i") }),
    ).toBeChecked();
    const cards = page
      .getByRole("navigation", { name: "Sections", exact: true })
      .getByRole("article");
    await expect(cards.first()).toBeVisible();
    for (const card of await cards.all()) {
      const image = card.getByRole("link").locator("img");
      await expect(image).toBeVisible();
      await image.evaluate((img: HTMLImageElement) => img.decode());
      await expect(card.locator(".bp-card__summary")).toHaveText(/\S/);
    }
    await page.evaluate(() => document.fonts.ready);
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(
      width,
    );
    const clipped = await cards.evaluateAll((items) =>
      items
        .filter(
          (item) => item.scrollWidth > item.clientWidth || item.scrollHeight > item.clientHeight,
        )
        .map((item) => item.querySelector("h2")?.textContent?.trim()),
    );
    expect(clipped, "Overflowing sections").toEqual([]);
    await page.screenshot({ path: info.outputPath("sections.png") });
  });
}

test("equilibrium fractions keep their indices and wide reactions scroll locally", async ({
  page,
}) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto("/biochem/ch01/01.03/");
  const equilibrium = page
    .locator(".bp-equation math mfrac")
    .filter({ has: page.locator("msubsup") })
    .first();
  await expect(equilibrium).toBeVisible();
  await expect(equilibrium.locator("msubsup")).toHaveCount(4);

  const reaction = page.locator(".bp-equation[tabindex='0']").first();
  await reaction.focus();
  await page.keyboard.press("ArrowRight");
  await expect.poll(() => reaction.evaluate((node) => node.scrollLeft)).toBeGreaterThan(0);
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBe(390);

  await page.setViewportSize({ width: 1366, height: 768 });
  await expect(page.locator(".bp-equation[tabindex]")).toHaveCount(0);
});
