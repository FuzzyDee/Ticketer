"""
Home Page Object - Represents the Ticketer home page
"""

from .base_page import BasePage
from playwright.sync_api import expect
import time


class HomePage(BasePage):
    """Page object for the Ticketer home page"""
    
    # URLs
    HOME_URL = "https://ticketer.com/en"
    
    # Selectors
    COOKIE_DIALOG = "#CybotCookiebotDialog"
    COOKIE_ACCEPT_SELECTORS = [
        "#CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll",
        "#CybotCookiebotDialogBodyButtonAccept",
        "a#CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll",
        "a#CybotCookiebotDialogBodyButtonAccept",
        "[id*='CybotCookiebot'][id*='Accept']",
        "[id*='CybotCookiebot'][id*='AllowAll']"
    ]
    
    LOGO_SELECTORS = [
        "img[alt*='Ticketer' i]",
        "a.logo img",
        "header img",
        ".header-logo img",
        ".site-logo img",
        "nav img",
        "a[href='/'] img",
        "a[href='/en'] img",
        "header a img"
    ]
    
    LOGIN_BUTTON_SELECTORS = [
        "header a:has-text('Login'), header a:has-text('Log in')",
        "nav a:has-text('Login'), nav a:has-text('Log in')",
        "a.login, a#login",
        "a[href*='login'], a[href*='identity'], a[href*='portal']",
        "header button:has-text('Login'), header button:has-text('Log in')",
        ".header a:has-text('Login'), .header a:has-text('Log in')",
        ".nav a:has-text('Login'), .nav a:has-text('Log in')"
    ]
    
    def load_page(self):
        """Load the home page"""
        self.navigate_to(self.HOME_URL)
    
    def accept_cookies(self):
        """Accept the cookie consent dialog"""
        try:
            self.page.wait_for_selector(self.COOKIE_DIALOG, timeout=5000)
            
            for selector in self.COOKIE_ACCEPT_SELECTORS:
                try:
                    accept_button = self.page.locator(selector).first
                    if accept_button.is_visible(timeout=2000):
                        accept_button.click(force=True, timeout=3000)
                        time.sleep(1)
                        return True
                except:
                    continue
            
            # Fallback: JavaScript click
            self.page.evaluate("""
                const acceptBtn = document.querySelector('#CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll') 
                    || document.querySelector('#CybotCookiebotDialogBodyButtonAccept')
                    || document.querySelector('[id*="CybotCookiebot"][id*="Accept"]');
                if (acceptBtn) acceptBtn.click();
            """)
            time.sleep(1)
            return True
        except Exception as e:
            print(f"Cookie handling: {str(e)}")
            return False
    
    def verify_logo_visible(self):
        """Verify the Ticketer logo is visible"""
        for selector in self.LOGO_SELECTORS:
            try:
                logo = self.page.locator(selector).first
                if logo.is_visible(timeout=2000):
                    expect(logo).to_be_visible()
                    return True
            except:
                continue
        
        # Fallback
        header_images = self.page.locator("header img, nav img")
        if header_images.count() > 0:
            expect(header_images.first).to_be_visible(timeout=5000)
            return True
        
        raise AssertionError("Ticketer logo not found")
    
    def scroll_to_customer_success_section(self):
        """Scroll to the Customer Success section"""
        customer_success = self.page.locator("text=/Customer Success/i").first
        customer_success.scroll_into_view_if_needed()
        time.sleep(1)
    
    def click_login_button(self):
        """Click the login button and return the new page"""
        self.scroll_to_top()
        time.sleep(1)
        
        login_button = None
        for selector in self.LOGIN_BUTTON_SELECTORS:
            try:
                button = self.page.locator(selector).first
                if button.is_visible(timeout=2000):
                    login_button = button
                    break
            except:
                continue
        
        if not login_button:
            raise Exception("Login button not found")
        
        # Set up listener and click
        with self.page.context.expect_page() as new_page_info:
            login_button.click()
        
        new_page = new_page_info.value
        new_page.wait_for_load_state("networkidle", timeout=15000)
        time.sleep(1)
        
        return new_page
