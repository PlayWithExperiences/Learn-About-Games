import { expect, test } from '@playwright/test';
import materials from '../../src/data/study-materials.json' with { type: 'json' };

test('study filter combines with search and restores from a shared link', async ({ page }) => {
  test.setTimeout(120_000);
  await page.goto('./resources/?materials=1', { waitUntil: 'domcontentloaded' });
  const only = page.locator('[data-study-only]');
  await expect(only).toBeChecked();
  await expect(page.locator('#resource-result-count')).toContainText(`共 ${materials.length} 条`);
  await expect(page.locator('article[data-study-materials]:not([hidden])')).toHaveCount(materials.length);
  await page.locator('[data-resource-search]').fill('Critiquing Game Visuals');
  await expect(page.locator('#resource-result-count')).toContainText('共 1 条');
  await page.reload({ waitUntil: 'domcontentloaded' });
  const row = page.locator('article[data-result-id="yt-20260820-gdc-Dm24XyRPMwg"]');
  await expect(row).toBeVisible();
  await row.getByText('中文导读', { exact: true }).click();
  await expect(row.locator('.study-guide p')).toBeVisible();
  await expect(row.getByText('信息图', { exact: true })).toBeVisible();
  await expect(row.getByText('思维导图', { exact: true })).toBeVisible();
  await expect(row.getByText('幻灯片 PPTX', { exact: true })).toBeVisible();
  await only.uncheck();
  expect(new URL(page.url()).searchParams.has('materials')).toBe(false);
  await page.goBack({ waitUntil: 'domcontentloaded' });
  await expect(only).toBeChecked();
});

test('the original video stays visible for works with a subscription page', async ({ page }) => {
  test.setTimeout(120_000);
  await page.setViewportSize({width: 375, height: 812});
  await page.goto('./resources/?q=Weaving%2013%20Prototypes&materials=1', { waitUntil: 'domcontentloaded' });
  const row = page.locator('article[data-study-materials]:not([hidden])').first();
  await expect(row.getByRole('link', { name: '观看原视频' })).toHaveAttribute('href', /0xVYVP0hxME/);
  await expect(row.locator('[data-study-file]')).toHaveCount(4);
  await expect(row.getByRole('link', { name: 'PDF', exact: true })).toBeVisible();
  await expect(row.getByRole('link', { name: '打开资源原页' })).toHaveAttribute('href', /gdcvault/);
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
});
