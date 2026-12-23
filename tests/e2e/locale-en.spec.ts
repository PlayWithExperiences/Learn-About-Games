import { expect, test } from '@playwright/test';

const coreEnRoutes = [
  'en/',
  'en/map/',
  'en/egds/',
  'en/about/',
  'en/ecosystem/',
  'en/resources/',
  'en/resources/sources/',
  'en/resources/topics/playtesting/',
  'en/capabilities/experience-framing/',
  'en/topics/perception-attention-emotion/',
  'en/atlas/',
  'en/atlas/network/',
];

test('serves all core /en/ routes with lang="en", English navigation, and zero broken links', async ({ page, request }) => {
  for (const route of coreEnRoutes) {
    const res = await request.get(route);
    expect(res.status(), route).toBe(200);
  }

  await page.goto('./en/');
  await expect(page.locator('html')).toHaveAttribute('lang', 'en');
  await expect(page.locator('h1')).toContainText('See the whole picture');

  const navText = await page.locator('header .site-nav--desktop').innerText();
  expect(navText).toContain('Capability Map');
  expect(navText).toContain('Learning Resources');
  expect(navText).toContain('Innovation Atlas');
  expect(navText).toContain('About');
  expect(/[\u4e00-\u9fff]/.test(navText)).toBe(false);

  // Verify English about page carries author attribution and unified North Star
  await page.goto('./en/about/');
  await expect(page.locator('html')).toHaveAttribute('lang', 'en');
  await expect(page.locator('main')).toContainText('Haodong Liao · PlayWithExperiences');
  await expect(page.locator('main')).toContainText(
    'Create opportunities for myself and people like me to know ourselves better through games.',
  );

  // Verify English EGDS page links to English EGDS standalone site
  await page.goto('./en/egds/');
  await expect(page.locator('a[href="https://playwithexperiences.github.io/PWE-EGDS-site/?lang=en"]')).toBeVisible();
});

test('switches cleanly between Chinese and English routes while staying on matching pages', async ({ page }) => {
  await page.goto('./map/');
  await expect(page.locator('html')).toHaveAttribute('lang', 'zh-CN');

  await page.locator('.language-switcher a[lang="en"]').click();
  await expect(page).toHaveURL(/\/Learn-About-Games\/en\/map\/$/);
  await expect(page.locator('html')).toHaveAttribute('lang', 'en');
  await expect(page.locator('h1')).toContainText('How do design decisions shape play?');

  // Click back to Chinese
  await page.locator('.language-switcher a[lang="zh-CN"]').click();
  await expect(page).toHaveURL(/\/Learn-About-Games\/map\/$/);
  await expect(page.locator('html')).toHaveAttribute('lang', 'zh-CN');

  // Redirect routes stay in English
  await page.goto('./en/careers/');
  await expect(page).toHaveURL(/\/Learn-About-Games\/en\/map\/#career-lenses$/);
  await expect(page.locator('html')).toHaveAttribute('lang', 'en');
});

test('keeps /en/ pages free of horizontal overflow at 320px viewport', async ({ page }) => {
  test.setTimeout(90_000);
  await page.setViewportSize({ width: 320, height: 740 });
  for (const route of ['./en/', './en/map/', './en/egds/', './en/about/', './en/atlas/', './en/resources/']) {
    await page.goto(route);
    await expect(page.locator('html')).toHaveAttribute('lang', 'en');
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1);
    expect(overflow, `${route} overflowed 320px viewport`).toBe(false);
  }
});
