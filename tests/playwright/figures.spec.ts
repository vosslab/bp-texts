import { expect, test } from "@playwright/test";

test.use({ viewport: { width: 320, height: 720 }, reducedMotion: "reduce" });

test("students can explore the graphs from the model guide and reset each example", async ({
  page,
}) => {
  const examples = [
    ["Acetic acid titration", "NaOH added", "End", "pH 11.96"],
    ["ELISA", "Midpoint", "Home", "1.337"],
    ["Reversible reactions", "Forward rate constant", "End", "7.14 mM"],
    ["Michaelis–Menten kinetics", "Maximum rate", "End", "10 µM/s"],
    ["Ligand binding", "Dissociation constant", "End", "10 µM free ligand"],
    ["Competitive inhibition", "Inhibitor", "Home", "Initial rate 8.00 µM/s"],
  ] as const;
  for (const [lesson, parameter, key, result] of examples) {
    await page.goto("/biochem/front/interactive_models/");
    await page.getByRole("link", { name: lesson, exact: true }).click();
    const slider = page.getByRole("slider", { name: parameter });
    await expect(slider).toBeInViewport();
    const answer = page.locator("output");
    const initial = await answer.innerText();
    await slider.press(key);
    await expect(answer).toContainText(result);
    await page.getByRole("button", { name: "Reset", exact: true }).click();
    await expect(answer).toHaveText(initial);
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(
      320,
    );
  }
});

test("myoglobin starts still, plays in place and stops on request", async ({ page }) => {
  await page.goto("/biochem/ch04/04.06/#myoglobin");
  const image = page.getByRole("img", { name: /Myoglobin globin chain/ });
  await expect(image).toHaveAttribute("src", /myoglobin_heme\.webp$/);
  await page.getByRole("button", { name: "Play myoglobin rotation" }).click();
  await expect(image).toHaveAttribute("src", /myoglobin_heme_animation\.webp$/);
  await image.evaluate((img: HTMLImageElement) => img.decode());
  await page.getByRole("button", { name: "Stop myoglobin rotation" }).click();
  await expect(image).toHaveAttribute("src", /myoglobin_heme\.webp$/);
});
