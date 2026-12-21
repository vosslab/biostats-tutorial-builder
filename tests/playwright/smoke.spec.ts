import { expect, test } from "@playwright/test";

const BABIES_PAGE = "babies_1_z_test/";
const E16_FORMULA =
  '=IF(E11 <= E14, "Reject the Null Hypothesis", "Fail to Reject the Null Hypothesis")';

test.describe("published tutorial interactions", () => {
  test("loads the catalog and a lesson below the Pages project prefix", async ({ page }) => {
    await page.goto("./");
    await expect(page.getByRole("heading", { name: "Biostatistics tutorials" })).toBeVisible();
    await expect(
      page.getByRole("link", { name: /Joe's Hospital of Fried Foods/ }).first(),
    ).toBeVisible();
    await page.goto(BABIES_PAGE);
    await expect(page.locator("article.tutorial")).toBeVisible();
    await expect(
      page.locator("article.tutorial .worksheet-action[data-target='E16'] code.formula"),
    ).toHaveText(E16_FORMULA);
  });

  test("keeps every catalog lesson usable in a 640px pane", async ({ page }) => {
    await page.setViewportSize({ width: 640, height: 800 });
    await page.goto("./");
    const lessonRoutes = await page
      .locator("main h3 > a[href]:not([href^='#'])")
      .evaluateAll((links) => links.map((link) => (link as HTMLAnchorElement).href));
    expect(lessonRoutes.length).toBeGreaterThan(0);
    for (const route of lessonRoutes) {
      await page.goto(route);
      await expect(page.locator("article.tutorial h1")).toBeVisible();
      await expect
        .poll(
          () => page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth),
          { message: `Page-wide horizontal overflow at ${route}` },
        )
        .toBe(true);
    }
  });

  test("copies the exact Babies E16 formula and reports clipboard denial", async ({ browser }) => {
    const successContext = await browser.newContext();
    await successContext.grantPermissions(["clipboard-read", "clipboard-write"]);
    const successPage = await successContext.newPage();
    await successPage.goto(BABIES_PAGE);
    const copy = successPage.getByRole("button", { name: /Copy formula for .* E16/ });
    await expect(copy).toBeVisible();
    await copy.click();
    await expect(copy).toHaveAttribute("data-copy-state", "copied");
    await expect(copy.locator("..").getByRole("status")).toHaveText("Copied formula");
    expect(await successPage.evaluate(() => navigator.clipboard.readText())).toBe(E16_FORMULA);
    await successContext.close();

    const deniedContext = await browser.newContext();
    await deniedContext.grantPermissions([]);
    const deniedPage = await deniedContext.newPage();
    await deniedPage.goto(BABIES_PAGE);
    const deniedCopy = deniedPage.getByRole("button", { name: /Copy formula for .* E16/ });
    await deniedCopy.click();
    await expect(deniedCopy).toHaveAttribute("data-copy-state", "failed");
    await expect(deniedCopy.locator("..").getByRole("status")).toContainText("Copy failed");
    await deniedContext.close();
  });

  test("keeps formula text available when scripts are disabled", async ({ browser }) => {
    const context = await browser.newContext({ javaScriptEnabled: false });
    const page = await context.newPage();
    await page.goto(BABIES_PAGE);
    await expect(
      page.locator("article.tutorial .worksheet-action[data-target='E16'] code.formula"),
    ).toHaveText(E16_FORMULA);
    await expect(page.getByRole("button", { name: /Copy formula/ })).toHaveCount(0);
    await context.close();
  });

  test("supports keyboard fragment navigation and resolves the lesson workbook", async ({
    page,
  }) => {
    await page.goto(BABIES_PAGE);
    const outline = page.locator("article.tutorial details.lesson-outline");
    await outline.locator("summary").click();
    const outlineLink = outline.locator("a[href^='#']").first();
    await expect(outlineLink).toBeVisible();
    await outlineLink.focus();
    await expect(outlineLink).toBeFocused();
    await page.keyboard.press("Enter");
    await expect(page).toHaveURL(/#.+$/);
    const workbook = page.getByRole("link", { name: "Download the starter workbook" });
    const destination = (await workbook.getAttribute("href")) ?? "";
    const response = await page.request.get(new URL(destination, page.url()).href);
    expect(response.ok()).toBe(true);
  });

  test("keeps the three Caffeine lessons pointed at one shared workbook", async ({ page }) => {
    const routes = [
      "caffeine_1_descriptive_statistics/",
      "caffeine_2_linear_regression/",
      "caffeine_3_quadratic_regression/",
    ];
    const destinations: string[] = [];
    for (const route of routes) {
      await page.goto(route);
      const workbook = page.getByRole("link", { name: "Download the starter workbook" });
      await expect(workbook).toBeVisible();
      const destination = await workbook.getAttribute("href");
      expect(destination).toBeTruthy();
      destinations.push(destination ?? "");
    }
    expect(new Set(destinations).size).toBe(1);
    const response = await page.request.get(new URL(destinations[0] ?? "", page.url()).href);
    expect(response.ok()).toBe(true);
  });

  test("opens linked figures in a labeled dialog and closes with Escape", async ({ page }) => {
    await page.goto(BABIES_PAGE);
    const figure = page.locator("article.tutorial figure > a:has(> img)").first();
    await expect(figure).toBeVisible();
    await figure.click();
    const dialog = page.getByRole("dialog", { name: "Enlarged figure" });
    await expect(dialog).toBeVisible();
    await expect(dialog.locator("img")).toHaveAttribute("src", /.+/);
    await page.keyboard.press("Escape");
    await expect(dialog).toBeHidden();
  });

  for (const width of [640, 1280]) {
    for (const zoom of [1, 2]) {
      test(`reflows at ${width}px viewport and ${zoom * 100}% zoom`, async ({ page }) => {
        await page.setViewportSize({ width, height: 800 });
        await page.goto(BABIES_PAGE);
        await page.evaluate((scale) => {
          document.documentElement.style.zoom = String(scale);
        }, zoom);
        await expect
          .poll(() =>
            page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth),
          )
          .toBe(true);
      });
    }
  }
});
