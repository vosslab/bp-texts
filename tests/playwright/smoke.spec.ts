import { expect, test } from "@playwright/test";

// The card and unit-first breadcrumb contract is in docs/DESIGN_DECISIONS.md.
// Card titles are links inside level-two headings. Page titles are level-one headings.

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
