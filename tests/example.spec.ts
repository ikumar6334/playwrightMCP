import { test, expect } from '@playwright/test';

test.describe('Example Tests', () => {
  test('should navigate to example.com and check title', async ({ page }) => {
    await page.goto('https://example.com');
    await expect(page).toHaveTitle('Example Domain');
  });

  test('should find an element on the page', async ({ page }) => {
    await page.goto('https://example.com');
    const heading = page.locator('h1');
    await expect(heading).toContainText('Example Domain');
  });

  test('should perform a basic interaction', async ({ page }) => {
    await page.goto('https://example.com');
    const pageContent = await page.textContent('body');
    expect(pageContent).toBeTruthy();
  });
});
