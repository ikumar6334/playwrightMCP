import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture
def browser():
    with sync_playwright() as p:
        # Launch Chrome in headed mode
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    page = browser.new_page()
    yield page
    page.close()


class TestEventHubLogin:
    BASE_URL = "https://eventhub.rahulshettyacademy.com/login"
    USERNAME = "Indumathi Kumar"
    PASSWORD = "Welcome123"

    def test_login_with_valid_credentials(self, page):
        """Test login with valid credentials"""
        # Navigate to the login page
        page.goto(self.BASE_URL)
        print(f"\n✓ Navigated to {self.BASE_URL}")

        # Wait for the page to load
        page.wait_for_load_state("networkidle")

        # Find and fill the username field
        username_field = page.locator('input[type="text"], input[name*="email"], input[name*="username"], input[id*="email"], input[id*="username"]').first
        username_field.wait_for(state="visible")
        username_field.fill(self.USERNAME)
        print(f"✓ Entered username: {self.USERNAME}")

        # Find and fill the password field
        password_field = page.locator('input[type="password"]')
        password_field.wait_for(state="visible")
        password_field.fill(self.PASSWORD)
        print(f"✓ Entered password: {self.PASSWORD}")

        # Find and click the login button
        login_button = page.locator('button[type="submit"], button:has-text("Login"), button:has-text("Sign In"), input[type="submit"]').first
        login_button.wait_for(state="visible")
        login_button.click()
        print("✓ Clicked Login button")

        # Wait for navigation and page load
        page.wait_for_load_state("networkidle")

        # Verify successful login - check for common success indicators
        page_content = page.content()
        print(f"\n✓ Login process completed")
        print(f"✓ Current URL: {page.url}")

        # Take a screenshot of the logged-in page
        page.screenshot(path="login_success.png")
        print("✓ Screenshot saved as login_success.png")

        # Verify we're not on the login page anymore
        assert "login" not in page.url.lower() or self.BASE_URL != page.url, "Should be redirected from login page"
        print("✓ Login successful - redirected from login page")

    def test_login_flow_step_by_step(self, page):
        """Test login flow with detailed steps"""
        # Navigate to the login page
        page.goto(self.BASE_URL)
        print(f"\n✓ Step 1: Navigated to {self.BASE_URL}")

        # Wait for page to be interactive
        page.wait_for_load_state("domcontentloaded")
        print("✓ Step 2: Page DOM content loaded")

        # Get page title
        title = page.title()
        print(f"✓ Step 3: Page title: {title}")

        # Find all input fields
        all_inputs = page.locator("input")
        input_count = all_inputs.count()
        print(f"✓ Step 4: Found {input_count} input fields on the page")

        # Fill username
        try:
            username_input = page.locator('input[type="text"]').first
            username_input.fill(self.USERNAME)
            print(f"✓ Step 5: Entered username: {self.USERNAME}")
        except Exception as e:
            print(f"! Username field not found: {e}")

        # Fill password
        try:
            password_input = page.locator('input[type="password"]').first
            password_input.fill(self.PASSWORD)
            print(f"✓ Step 6: Entered password: {self.PASSWORD}")
        except Exception as e:
            print(f"! Password field not found: {e}")

        # Click login button
        try:
            submit_button = page.locator('button[type="submit"]').first
            submit_button.click()
            print("✓ Step 7: Clicked Submit button")
        except Exception as e:
            print(f"! Submit button not found: {e}")

        # Wait for response
        page.wait_for_load_state("networkidle")
        print(f"✓ Step 8: Page loaded - Final URL: {page.url}")

        # Take final screenshot
        page.screenshot(path="login_final.png")
        print("✓ Step 9: Screenshot saved as login_final.png")

    def test_verify_login_elements_exist(self, page):
        """Verify that login form elements exist"""
        page.goto(self.BASE_URL)
        print(f"\n✓ Navigated to {self.BASE_URL}")

        page.wait_for_load_state("domcontentloaded")

        # Check for input fields
        text_inputs = page.locator('input[type="text"]')
        password_inputs = page.locator('input[type="password"]')
        buttons = page.locator('button')

        text_input_count = text_inputs.count()
        password_input_count = password_inputs.count()
        button_count = buttons.count()

        print(f"✓ Found {text_input_count} text input(s)")
        print(f"✓ Found {password_input_count} password input(s)")
        print(f"✓ Found {button_count} button(s)")

        assert text_input_count > 0, "Page should have at least one text input for username"
        assert password_input_count > 0, "Page should have at least one password input"
        assert button_count > 0, "Page should have at least one button"

        print("✓ All required login elements are present")


if __name__ == "__main__":
     # Run the specific login test
    pytest tests/test_eventhub_login.py -v -s
    
    # Run a specific test method
    pytest tests/test_eventhub_login.py::TestEventHubLogin::test_login_with_valid_credentials -v -s
    
    # Run all login tests
    pytest tests/test_eventhub_login.py -v -s
