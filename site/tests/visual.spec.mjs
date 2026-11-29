// Visual regression: one screenshot per section at each viewport, compared with tests/__screenshots__.
// Motion is reduced (playwright.config) so loops and moments rest on their finished picture; the hero's
// WebGL grounds are hidden during the shot (their CSS fallback shows) because their painting differs between GPUs.
import { test, expect } from '@playwright/test';

const HIDE_WEBGL = '[data-fx] canvas, canvas { visibility: hidden !important; }';
const SECTIONS = ['#bank', '#how', '#fair', '#contribute', '#faq', '#developers', 'footer.closing'];

test.beforeEach(async ({ page }) => {
  await page.goto('/', { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  // load every lazy image before any shot
  await page.evaluate(async () => {
    for (const img of document.querySelectorAll('img[loading="lazy"]')) img.loading = 'eager';
    await Promise.all([...document.images].map((i) => (i.complete ? null : new Promise((r) => { i.onload = i.onerror = r; }))));
  });
});

test('hero', async ({ page }) => {
  await expect(page).toHaveScreenshot('hero.png', { style: HIDE_WEBGL });
});

for (const sel of SECTIONS) {
  test(`section ${sel}`, async ({ page }) => {
    const el = page.locator(sel).first();
    await el.scrollIntoViewIfNeeded();
    await page.waitForTimeout(400);
    await expect(el).toHaveScreenshot(`${sel.replace(/[#.]/g, '').replace(/\s+/g, '-')}.png`, {
      style: HIDE_WEBGL,
    });
  });
}
