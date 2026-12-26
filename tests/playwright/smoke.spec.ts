import { expect, test } from "@playwright/test";

// The card and unit-first breadcrumb contract is in docs/DESIGN_DECISIONS.md.
// Card titles are links inside level-two headings. Page titles are level-one headings.
// Keyboard controls and their accessible names come from books/assets/accessibility.js.

test("smoke: students can navigate from the book home and return by breadcrumb", async ({
  page,
}) => {
  await page.goto("/biochem/");
  await expect(
    page.getByRole("heading", { name: "Upper-Level Introductory Biochemistry", level: 1 }),
  ).toBeVisible();

  await page
    .getByRole("heading", { name: "Unit 1. Proteins", level: 2, exact: true })
    .getByRole("link")
    .click();
  await expect(page.getByRole("heading", { name: "Unit 1. Proteins", level: 1 })).toBeVisible();

  await page
    .getByRole("heading", { name: "1.1 Molecules of Life", level: 2, exact: true })
    .getByRole("link")
    .click();
  await expect(
    page.getByRole("heading", { name: "1.1 Molecules of Life", level: 1 }),
  ).toBeVisible();

  await page
    .getByRole("heading", {
      name: "1.1.1 Cellular Foundations of Biochemistry",
      level: 2,
      exact: true,
    })
    .getByRole("link")
    .click();
  await expect(
    page.getByRole("heading", { name: "1.1.1 Cellular Foundations of Biochemistry", level: 1 }),
  ).toBeVisible();

  const breadcrumbs = page.getByRole("navigation", { name: "Breadcrumbs" });
  await expect(breadcrumbs.getByRole("link").first()).toHaveAccessibleName("Unit 1: Proteins");
  await breadcrumbs.getByRole("link", { name: "Ch 1: Molecules of Life", exact: true }).click();
  await expect(
    page.getByRole("heading", { name: "1.1 Molecules of Life", level: 1 }),
  ).toBeVisible();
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
  await expect(searchField).toBeVisible();
  await expect(searchField).toBeFocused();
  await page.keyboard.press("Escape");
  await expect(search).toHaveCount(0);
  await expect(openSearch).toBeFocused();

  await page.reload();
  await page.keyboard.press("Tab");
  await expect(skip).toBeFocused();
  await page.keyboard.press("Enter");
  await expect(
    page.getByRole("heading", { name: "Upper-Level Introductory Biochemistry", level: 1 }),
  ).toBeFocused();
});
