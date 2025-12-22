"""
Base Page Object - Contains common methods for all page objects
"""

from playwright.sync_api import Page, expect
import time


class BasePage:
    """Base class for all page objects"""
    
    def __init__(self, page: Page):
        self.page = page
    
    def navigate_to(self, url: str):
        """Navigate to a specific URL"""
        self.page.goto(url, wait_until="networkidle")
    
    def wait_for_load(self, timeout: int = 10000):
        """Wait for page to load"""
        self.page.wait_for_load_state("networkidle", timeout=timeout)
    
    def scroll_to_top(self):
        """Scroll to the top of the page"""
        self.page.evaluate("window.scrollTo(0, 0)")
        time.sleep(0.5)
    
    def is_element_visible(self, selector: str, timeout: int = 5000) -> bool:
        """Check if an element is visible"""
        try:
            element = self.page.locator(selector).first
            return element.is_visible(timeout=timeout)
        except:
            return False
    
    def click_element(self, selector: str, force: bool = False, timeout: int = 5000):
        """Click an element"""
        element = self.page.locator(selector).first
        element.click(force=force, timeout=timeout)
    
    def fill_input(self, selector: str, text: str, timeout: int = 5000):
        """Fill an input field"""
        element = self.page.locator(selector).first
        element.fill(text, timeout=timeout)
    
    def get_current_url(self) -> str:
        """Get the current page URL"""
        return self.page.url
    
    def assert_text_visible(self, text: str, timeout: int = 10000):
        """Assert that text is visible on the page"""
        element = self.page.locator(f"text=/{text}/i")
        expect(element).to_be_visible(timeout=timeout)
    
    def take_screenshot(self, filename: str):
        """Take a screenshot"""
        self.page.screenshot(path=filename)
