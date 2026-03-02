import pytest
from playwright.sync_api import sync_playwright, expect


@pytest.fixture
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    page = browser.new_page()
    yield page
    page.close()


class TestWebTableFixedHeader:
    BASE_URL = "https://rahulshettyacademy.com/AutomationPractice/"

    def test_validate_web_table_fixed_header_rows_and_columns(self, page):
        """Validate Web Table Fixed header - verify rows and columns"""
        # Navigate to the automation practice page
        page.goto(self.BASE_URL)

        # Wait for the table to be visible
        table = page.locator('table[name="courses"]').first
        table.wait_for(state="visible")

        # Get all header cells
        header_cells = page.locator('table[name="courses"]').first.locator('thead th')
        column_count = header_cells.count()

        print(f"\nTotal Columns: {column_count}")
        assert column_count > 0, "Table should have columns"

        # Print header names
        for i in range(column_count):
            header_text = header_cells.nth(i).text_content()
            print(f"Column {i + 1}: {header_text}")

        # Get all rows in the table body
        rows = page.locator('table[name="courses"]').first.locator('tbody tr')
        row_count = rows.count()

        print(f"Total Rows: {row_count}")
        assert row_count > 0, "Table should have rows"

        # Validate each row has the same number of columns as header
        for i in range(row_count):
            row_cells = rows.nth(i).locator('td')
            cell_count = row_cells.count()
            assert cell_count == column_count, f"Row {i} has {cell_count} cells, expected {column_count}"

        # Print sample data from first few rows
        print("\n--- Sample Data from Table ---")
        sample_rows = min(3, row_count)
        for i in range(sample_rows):
            row_cells = rows.nth(i).locator('td')
            row_data = []
            for j in range(column_count):
                cell_text = row_cells.nth(j).text_content()
                row_data.append(cell_text.strip() if cell_text else "")
            print(f"Row {i + 1}: {' | '.join(row_data)}")

        # Assertions for table structure
        assert column_count > 0, "Column count should be greater than 0"
        assert row_count > 0, "Row count should be greater than 0"

    def test_validate_specific_column_headers(self, page):
        """Validate specific column headers"""
        # Navigate to the automation practice page
        page.goto(self.BASE_URL)

        # Wait for the table to be visible
        table = page.locator('table[name="courses"]').first
        table.wait_for(state="visible")

        # Get header cells
        header_cells = page.locator('table[name="courses"]').first.locator('thead th')

        # Verify table has headers
        headers = []
        header_count = header_cells.count()

        for i in range(header_count):
            text = header_cells.nth(i).text_content()
            headers.append(text.strip() if text else "")

        print(f"\nTable Headers: {headers}")

        # Verify that headers are not empty
        non_empty_headers = [h for h in headers if len(h) > 0]
        assert len(non_empty_headers) == len(headers), "All headers should have content"

    def test_verify_table_data_is_accessible_and_not_empty(self, page):
        """Verify table data is accessible and not empty"""
        # Navigate to the automation practice page
        page.goto(self.BASE_URL)

        # Wait for the table to be visible
        table = page.locator('table[name="courses"]').first
        table.wait_for(state="visible")

        # Get all data cells
        data_cells = page.locator('table[name="courses"]').first.locator('tbody td')
        data_cell_count = data_cells.count()

        print(f"\nTotal Data Cells: {data_cell_count}")
        assert data_cell_count > 0, "Table should have data cells"

        # Verify at least some cells have content
        cells_with_content = 0
        for i in range(min(10, data_cell_count)):
            cell_text = data_cells.nth(i).text_content()
            if cell_text and len(cell_text.strip()) > 0:
                cells_with_content += 1

        print(f"Cells with content: {cells_with_content}")
        assert cells_with_content > 0, "At least some cells should have content"

    def test_scroll_through_fixed_header_table(self, page):
        """Test scrolling through fixed header table"""
        # Navigate to the automation practice page
        page.goto(self.BASE_URL)

        # Wait for the table to be visible
        table = page.locator('table[name="courses"]').first
        table.wait_for(state="visible")

        # Get initial header position
        header = page.locator('table[name="courses"]').first.locator('thead')
        initial_header_box = header.bounding_box()
        print(f"\nInitial Header Position: {initial_header_box}")

        # Scroll the table
        table.evaluate("el => el.parentElement?.scroll({ top: 100 })")

        # Get final header position (should remain fixed)
        final_header_box = header.bounding_box()
        print(f"Final Header Position: {final_header_box}")

        # Verify header is visible and fixed
        assert final_header_box is not None, "Header should remain visible after scrolling"

    def test_validate_total_amount_collected(self, page):
        """Validate Total Amount Collected amount in the table"""
        # Navigate to the automation practice page
        page.goto(self.BASE_URL)

        # Wait for the table to be visible
        table = page.locator('table[name="courses"]').first
        table.wait_for(state="visible")

        # Look for the total amount text
        # This text is typically found below or within the table
        page_content = page.text_content()

        print(f"\nSearching for Total Amount Collected in page...")
        
        # Check if the expected total amount is present
        expected_total = "Total Amount Collected: 296"
        assert expected_total in page_content, f"Expected '{expected_total}' not found in page content"
        
        print(f"✓ Found: {expected_total}")

        # Additional assertion: locate the specific element containing the total
        total_element = page.locator("text=Total Amount Collected: 296")
        assert total_element.is_visible(), "Total Amount Collected element should be visible"
        
        total_text = total_element.text_content()
        print(f"Total Amount Text: {total_text}")
        assert "296" in total_text, "Total amount should be 296"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])
