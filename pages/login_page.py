"""
Login Page Object
"""

from .base_page import BasePage
from playwright.sync_api import expect
import time


class LoginPage(BasePage):
    """Page object for the login page"""
    
    # Selectors
    USERNAME_FIELD_SELECTORS = [
        "input[name*='username' i]",
        "input[id*='username' i]",
        "input[name*='user' i]",
        "input[type='text']",
        "input[type='email']"
    ]
    
    LOGIN_BUTTON_SELECTORS = [
        "button:has-text('Log in')",
        "button:has-text('Login')",
        "input[type='submit']",
        "button[type='submit']",
        "input[value*='Log in' i]",
        "input[value*='Login' i]",
        "button[name='login']",
        "button[id*='login' i]"
    ]
    
    ERROR_MESSAGE_SELECTOR = "text=/The Password field is required/i"
    
    def verify_on_identity_domain(self):
        """Verify we're on the identity domain"""
        current_url = self.get_current_url()
        assert "identity.ticketer" in current_url.lower() or "portal.ticketer" in current_url.lower(), \
            f"Expected identity/portal domain, got: {current_url}"
        return current_url
    
    def enter_username(self, username: str):
        """Enter username in the username field"""
        for selector in self.USERNAME_FIELD_SELECTORS:
            try:
                field = self.page.locator(selector).first
                if field.is_visible(timeout=2000):
                    field.fill(username)
                    return
            except:
                continue
        
        raise Exception("Username field not found")
    
    def click_login_button(self):
        """Click the login/submit button"""
        for selector in self.LOGIN_BUTTON_SELECTORS:
            try:
                button = self.page.locator(selector).first
                if button.is_visible(timeout=2000):
                    button.click(timeout=5000)
                    time.sleep(2)
                    return
            except:
                continue
        
        raise Exception("Login button not found")
    
    def verify_password_required_error(self):
        """Verify that password required error is displayed"""
        error_message = self.page.locator(self.ERROR_MESSAGE_SELECTOR)
        expect(error_message).to_be_visible(timeout=10000)
