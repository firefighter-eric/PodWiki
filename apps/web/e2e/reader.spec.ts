import { expect, test, type Page } from "@playwright/test";

const episodePath = "/shows/latetalk/episodes/178-tian-yuandong";
const legacyEpisodePath = "/shows/luoyonghao/episodes/002-he-xiaopeng";

function watchConsole(page: Page) {
  const failures: string[] = [];
  page.on("console", (message) => {
    if (message.type() === "error" || message.type() === "warning") {
      failures.push(`${message.type()}: ${message.text()}`);
    }
  });
  page.on("pageerror", (error) => failures.push(`pageerror: ${error.message}`));
  return () => expect(failures).toEqual([]);
}

async function openSearch(page: Page) {
  const viewport = page.viewportSize();
  if (viewport && viewport.width <= 960) {
    await page.keyboard.press("Control+K");
  } else {
    await page.getByRole("button", { name: "搜索全文" }).click();
  }
  await expect(page.getByRole("dialog", { name: "搜索全文" })).toBeVisible();
}

test("renders the complete reader summary without editorial workflow copy", async ({
  page,
  request,
}) => {
  const assertConsoleIsClean = watchConsole(page);
  const rootResponse = await request.get("/", { maxRedirects: 0 });
  expect(rootResponse.status()).toBe(308);

  await page.goto(episodePath);
  await expect(page).toHaveTitle(/田渊栋 · RSI 与 AI 自进化路径/u);
  await expect(page.getByText("内容状态", { exact: true })).toHaveCount(0);
  await expect(page.getByText(/当前为草稿/u)).toHaveCount(0);
  await expect(page.locator("#why-read li")).toHaveCount(4);
  await expect(page.getByRole("heading", {
    name: /RSI 变得可做，关键不是概念新/u,
  })).toBeVisible();
  await expect(page.getByText("嘉宾主张", { exact: true }).first()).toBeVisible();
  await expect(page.getByRole("heading", { name: "阅读边界" })).toBeVisible();
  await expect(page.getByText(/不代表公司的正式路线/u)).toBeVisible();
  await expect(page.getByRole("heading", { name: "事实边界与待核实" })).toHaveCount(0);
  await expect(page.getByText(/人工审核时应重点回听/u)).toHaveCount(0);
  await expect(page.getByText(/一百五十人临界点/u).first()).toBeVisible();

  const searchResponse = await request.get(
    `/api/search?q=${encodeURIComponent("一百五十人临界点")}`,
  );
  expect(searchResponse.ok()).toBe(true);
  const searchResults = await searchResponse.json() as Array<{ section: string }>;
  expect(searchResults.some((result) => result.section === "总结")).toBe(true);

  if (page.viewportSize()?.width === 390) {
    const hasHorizontalOverflow = await page.evaluate(
      () => document.documentElement.scrollWidth > document.documentElement.clientWidth,
    );
    expect(hasHorizontalOverflow).toBe(false);
  }
  assertConsoleIsClean();
});

test("keeps a long bilingual transcript at the timestamp selected from its summary", async ({ page }) => {
  const assertConsoleIsClean = watchConsole(page);
  const viewport = page.viewportSize();
  if (viewport && viewport.width > 960) {
    await page.setViewportSize({ width: 1272, height: 740 });
  }
  const summaryPath = "/shows/dwarkesh/episodes/youtube-4c775151376e4243475373-si-sheppard";
  await page.goto(summaryPath);
  await expect(page.getByRole("heading", { level: 1, name: "Si Sheppard" })).toBeVisible();
  // Exercise the same Chinese webfont path as Linux, including on macOS hosts.
  await page.addStyleTag({
    content: ":root { --sans: var(--font-sf-pro), var(--font-noto-sans-sc), sans-serif; --mono: var(--font-sf-mono), var(--font-noto-sans-sc), monospace; }",
  });
  await page.locator("main").getByRole("link", { name: "00:17:15", exact: true }).first().click();
  await expect(page).toHaveURL(`${summaryPath}/transcript#t-00-17-15`);
  const target = page.locator("#t-00-17-15");
  const assertAnchorIsVisible = async () => {
    let visibleSamples = 0;
    const samples: Array<{ top: number; viewport: number; fonts: string }> = [];
    try {
      await expect.poll(async () => {
        const sample = await target.evaluate((element) => ({
          top: element.getBoundingClientRect().top,
          viewport: window.innerHeight,
          fonts: document.fonts.status,
        }));
        samples.push(sample);
        const visible = sample.top >= 0 && sample.top < sample.viewport;
        visibleSamples = visible ? visibleSamples + 1 : 0;
        return visibleSamples;
      }, { intervals: [200, 500, 500], timeout: 10_000 }).toBeGreaterThanOrEqual(3);
    } catch (error) {
      throw new Error(`Timestamp layout samples: ${JSON.stringify(samples.slice(-5))}`, { cause: error });
    }
  };
  await assertAnchorIsVisible();

  // Simulate a font/layout change after the initial one-second alignment window.
  await page.waitForTimeout(1500);
  await page.addStyleTag({
    content: "html { overflow-anchor: none; } .transcript-lines { font-size: 24px; --body-leading: 2.2; }",
  });
  await assertAnchorIsVisible();
  await expect(target.locator('[lang="en"]')).toContainText("just as critical was the diplomacy");
  await expect(target.locator('[lang="zh-CN"]')).toContainText("外交");

  await page.keyboard.press("PageDown");
  await expect.poll(() => target.evaluate((element) => element.getBoundingClientRect().top))
    .toBeLessThan(0);
  let manualScrollY = -1;
  let settledSamples = 0;
  await expect.poll(async () => {
    const scrollY = await page.evaluate(() => window.scrollY);
    settledSamples = Math.abs(scrollY - manualScrollY) < 1 ? settledSamples + 1 : 0;
    manualScrollY = scrollY;
    return settledSamples;
  }, { intervals: [200, 500, 500] }).toBeGreaterThanOrEqual(3);
  await page.addStyleTag({ content: ".transcript-lines { font-size: 26px; }" });
  let manualScrollSamples = 0;
  await expect.poll(async () => {
    const scrollY = await page.evaluate(() => window.scrollY);
    manualScrollSamples = Math.abs(scrollY - manualScrollY) < 1 ? manualScrollSamples + 1 : 0;
    return manualScrollSamples;
  }, { intervals: [200, 500, 500] }).toBeGreaterThanOrEqual(3);
  assertConsoleIsClean();
});

test("keeps the keyboard-active search result inside the scroll viewport and restores focus", async ({
  page,
}) => {
  const assertConsoleIsClean = watchConsole(page);
  await page.goto(episodePath);
  await openSearch(page);

  const input = page.getByRole("combobox", { name: "搜索全文" });
  await input.fill("AI");
  const resultList = page.getByRole("listbox", { name: "全文搜索结果" });
  await expect.poll(() => resultList.getByRole("option").count()).toBeGreaterThan(10);

  for (let index = 0; index < 10; index += 1) {
    await input.press("ArrowDown");
  }

  const activeOption = resultList.locator('[role="option"][aria-selected="true"]');
  await expect(activeOption).toHaveAttribute("id", "search-option-10");
  await expect.poll(() => resultList.evaluate((element) => element.scrollTop)).toBeGreaterThan(0);
  const activeIsVisible = await activeOption.evaluate((element) => {
    const optionRect = element.getBoundingClientRect();
    const listRect = element.parentElement?.getBoundingClientRect();
    return Boolean(
      listRect
      && optionRect.top >= listRect.top - 1
      && optionRect.bottom <= listRect.bottom + 1,
    );
  });
  expect(activeIsVisible).toBe(true);

  await input.press("Escape");
  const returnTarget = page.viewportSize()?.width && page.viewportSize()!.width <= 960
    ? page.getByRole("button", { name: "打开节目导航" })
    : page.getByRole("button", { name: "搜索全文" });
  await expect(returnTarget).toBeFocused();
  assertConsoleIsClean();
});

test("traps and restores focus for the 390px navigation drawer", async ({ page }, testInfo) => {
  test.skip(testInfo.project.name !== "chromium-mobile-390", "mobile-only navigation behavior");
  const assertConsoleIsClean = watchConsole(page);
  await page.goto(episodePath);

  const trigger = page.getByRole("button", { name: "打开节目导航" });
  await trigger.click();
  const drawer = page.getByRole("dialog", { name: "节目导航" });
  await expect(drawer).toBeVisible();
  await expect(page.getByRole("button", { name: "关闭节目导航" })).toBeFocused();
  await expect(page.locator(".app-surface")).toHaveAttribute("inert", "");

  await page.keyboard.press("Escape");
  await expect(trigger).toBeFocused();
  await expect(drawer).not.toBeVisible();
  assertConsoleIsClean();
});

test("hides repository provenance at 390px without introducing overflow", async ({ page }, testInfo) => {
  test.skip(testInfo.project.name !== "chromium-mobile-390", "mobile-only reader regression");
  const assertConsoleIsClean = watchConsole(page);
  await page.goto(legacyEpisodePath);

  await expect(page.locator("code").filter({
    hasText: "fd05b043c445188b206259145dfba480fc8cd1c3cc308f99052220ecd83d0e0d",
  })).toHaveCount(0);
  await expect(page.getByText(/SHA-256|selected|机器初稿/u)).toHaveCount(0);
  const hasHorizontalOverflow = await page.evaluate(
    () => document.documentElement.scrollWidth > document.documentElement.clientWidth,
  );
  expect(hasHorizontalOverflow).toBe(false);
  assertConsoleIsClean();
});

test("removes spatial search motion when the user requests reduced motion", async ({ page }) => {
  const assertConsoleIsClean = watchConsole(page);
  await page.emulateMedia({ reducedMotion: "reduce" });
  await page.goto(episodePath);
  expect(await page.evaluate(() => matchMedia("(prefers-reduced-motion: reduce)").matches)).toBe(true);

  await openSearch(page);
  const dialog = page.getByRole("dialog", { name: "搜索全文" });
  await expect(dialog).toHaveCSS("transform", "none");
  const spatialKeyframes = await dialog.evaluate((element) => (
    element.getAnimations({ subtree: true }).flatMap((animation) => {
      const effect = animation.effect;
      if (!(effect instanceof KeyframeEffect)) return [];
      return effect.getKeyframes().flatMap((keyframe) => (
        typeof keyframe.transform === "string" && keyframe.transform !== "none"
          ? [keyframe.transform]
          : []
      ));
    })
  ));
  expect(spatialKeyframes).toEqual([]);
  assertConsoleIsClean();
});

test("keeps preferences interactive when localStorage throws SecurityError", async ({
  page,
}, testInfo) => {
  test.skip(testInfo.project.name !== "chromium-desktop", "desktop sidebar control is required");
  const assertConsoleIsClean = watchConsole(page);
  await page.addInitScript(() => {
    const blocked = () => {
      throw new DOMException("Access denied", "SecurityError");
    };
    Object.defineProperty(Storage.prototype, "getItem", { configurable: true, value: blocked });
    Object.defineProperty(Storage.prototype, "setItem", { configurable: true, value: blocked });
  });
  await page.goto(episodePath);

  const collapse = page.getByRole("button", { name: "收起节目栏" });
  await collapse.click();
  await expect(page.getByRole("button", { name: "展开节目栏" })).toBeVisible();
  assertConsoleIsClean();
});

test("retains sidebar scope across client navigation and resets on deep-link reload", async ({
  page,
}, testInfo) => {
  test.skip(testInfo.project.name !== "chromium-desktop", "desktop sidebar navigation check");
  const assertConsoleIsClean = watchConsole(page);

  await page.goto("/shows");
  await expect(page.locator(".episode-list-heading p")).toHaveText("全部单集");
  await page.locator(".episode-list a.episode-card").first().click();
  await expect(page).toHaveURL(/\/shows\/[^/]+\/episodes\/[^/]+$/u);
  await expect(page.locator(".episode-list-heading p")).toHaveText("全部单集");

  await page.locator('#global-sidebar a.show-tag[href="/shows/sv101"]').click();
  await expect(page).toHaveURL("/shows/sv101");
  await expect(page.locator(".episode-list-heading p")).toHaveText("节目单集");
  await page.locator(".episode-list a.episode-card").first().click();
  await expect(page).toHaveURL(/\/shows\/sv101\/episodes\/[^/]+$/u);
  await expect(page.locator(".episode-list-heading p")).toHaveText("节目单集");

  await page.reload();
  await expect(page.locator(".episode-list-heading p")).toHaveText("节目单集");
  assertConsoleIsClean();
});

test("persists sidebar and reading preferences across reload", async ({
  page,
}, testInfo) => {
  test.skip(testInfo.project.name !== "chromium-desktop", "desktop preference persistence check");
  const assertConsoleIsClean = watchConsole(page);

  await page.goto(episodePath);
  await page.getByRole("button", { name: "收起节目栏" }).click();
  await page.locator("#reading-settings").getByRole("radio", { name: "大" }).check({ force: true });
  await page.locator("#reading-settings").getByRole("radio", { name: "宽行" }).check({ force: true });

  await expect(page.locator("html")).toHaveAttribute("data-sidebar-state", "collapsed");
  await expect(page.locator("html")).toHaveAttribute("data-reader-font-size", "large");
  await expect(page.locator("html")).toHaveAttribute("data-reader-measure", "wide");

  await page.reload();
  await expect(page.locator("html")).toHaveAttribute("data-sidebar-state", "collapsed");
  await expect(page.locator("html")).toHaveAttribute("data-reader-font-size", "large");
  await expect(page.locator("html")).toHaveAttribute("data-reader-measure", "wide");
  assertConsoleIsClean();
});

test("redirects legacy ?view=transcript query and serves 404 for unknown routes", async ({
  request,
}) => {
  const redirectResponse = await request.get(`${episodePath}?view=transcript`, {
    maxRedirects: 0,
  });
  expect(redirectResponse.status()).toBe(308);
  expect(redirectResponse.headers().location).toMatch(
    new RegExp(`^${episodePath}/transcript(?:\\?|$)`),
  );

  const notFoundResponse = await request.get("/shows/sv101/episodes/does-not-exist-9999");
  expect(notFoundResponse.status()).toBe(404);
});
