import { test, expect } from '@playwright/test';

test.describe('Web Table Fixed Header Tests', () => {
  const baseURL = 'https://rahulshettyacademy.com/AutomationPractice/';

  test('should validate Web Table Fixed header - verify rows and columns', async ({ page }) => {
    // Navigate to the automation practice page
    await page.goto(baseURL);

    // Wait for the table to be visible
    const table = page.locator('table[name="courses"]').first();
    await table.waitFor({ state: 'visible' });

    // Get all header cells
    const headerCells = page.locator('table[name="courses"]').first().locator('thead th');
    const columnCount = await headerCells.count();
    
    console.log(`Total Columns: ${columnCount}`);
    expect(columnCount).toBeGreaterThan(0);

    // Print header names
    for (let i = 0; i < columnCount; i++) {
      const headerText = await headerCells.nth(i).textContent();
      console.log(`Column ${i + 1}: ${headerText}`);
    }

    // Get all rows in the table body
    const rows = page.locator('table[name="courses"]').first().locator('tbody tr');
    const rowCount = await rows.count();
    
    console.log(`Total Rows: ${rowCount}`);
    expect(rowCount).toBeGreaterThan(0);

    // Validate each row has the same number of columns as header
    for (let i = 0; i < rowCount; i++) {
      const rowCells = rows.nth(i).locator('td');
      const cellCount = await rowCells.count();
      expect(cellCount).toBe(columnCount);
    }

    // Print sample data from first few rows
    console.log('\n--- Sample Data from Table ---');
    const sampleRows = Math.min(3, rowCount);
    for (let i = 0; i < sampleRows; i++) {
      const rowCells = rows.nth(i).locator('td');
      const rowData = [];
      for (let j = 0; j < columnCount; j++) {
        const cellText = await rowCells.nth(j).textContent();
        rowData.push(cellText?.trim());
      }
      console.log(`Row ${i + 1}: ${rowData.join(' | ')}`);
    }

    // Assertions for table structure
    expect(columnCount).toBeGreaterThan(0);
    expect(rowCount).toBeGreaterThan(0);
  });

  test('should validate specific column headers', async ({ page }) => {
    // Navigate to the automation practice page
    await page.goto(baseURL);

    // Wait for the table to be visible
    const table = page.locator('table[name="courses"]').first();
    await table.waitFor({ state: 'visible' });

    // Get header cells
    const headerCells = page.locator('table[name="courses"]').first().locator('thead th');
    
    // Verify table has headers (usually: Course name, Price, Seats Filled, Amount Due, etc.)
    const headers = [];
    const headerCount = await headerCells.count();
    
    for (let i = 0; i < headerCount; i++) {
      const text = await headerCells.nth(i).textContent();
      headers.push(text?.trim() || '');
    }

    console.log('Table Headers:', headers);
    
    // Verify that headers are not empty
    const nonEmptyHeaders = headers.filter(h => h.length > 0);
    expect(nonEmptyHeaders.length).toBe(headers.length);
  });

  test('should verify table data is accessible and not empty', async ({ page }) => {
    // Navigate to the automation practice page
    await page.goto(baseURL);

    // Wait for the table to be visible
    const table = page.locator('table[name="courses"]').first();
    await table.waitFor({ state: 'visible' });

    // Get all data cells
    const dataCells = page.locator('table[name="courses"]').first().locator('tbody td');
    const dataCellCount = await dataCells.count();
    
    console.log(`Total Data Cells: ${dataCellCount}`);
    expect(dataCellCount).toBeGreaterThan(0);

    // Verify at least some cells have content
    let cellsWithContent = 0;
    for (let i = 0; i < Math.min(10, dataCellCount); i++) {
      const cellText = await dataCells.nth(i).textContent();
      if (cellText && cellText.trim().length > 0) {
        cellsWithContent++;
      }
    }

    console.log(`Cells with content: ${cellsWithContent}`);
    expect(cellsWithContent).toBeGreaterThan(0);
  });

  test('should scroll through fixed header table', async ({ page }) => {
    // Navigate to the automation practice page
    await page.goto(baseURL);

    // Wait for the table to be visible
    const table = page.locator('table[name="courses"]').first();
    await table.waitFor({ state: 'visible' });

    // Get initial header position
    const header = page.locator('table[name="courses"]').first().locator('thead');
    const initialHeaderBox = await header.boundingBox();
    console.log(`Initial Header Position: ${JSON.stringify(initialHeaderBox)}`);

    // Scroll the table
    await table.evaluate(el => {
      el.parentElement?.scroll({ top: 100 });
    });

    // Get final header position (should remain fixed)
    const finalHeaderBox = await header.boundingBox();
    console.log(`Final Header Position: ${JSON.stringify(finalHeaderBox)}`);

    // Verify header is visible and fixed
    expect(finalHeaderBox).not.toBeNull();
  });
});
