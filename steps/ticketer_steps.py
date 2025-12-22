"""
Step Definitions for Ticketer Website Tests
BDD-style step implementations
"""

from playwright.sync_api import Page
from pages import HomePage, CustomerSuccessPage, WhippetStoryPage, LoginPage


class TicketerSteps:
    """Step definitions for Ticketer website testing"""
    
    def __init__(self, page: Page):
        self.page = page
        self.home_page = HomePage(page)
        self.customer_success_page = CustomerSuccessPage(page)
        self.whippet_story_page = None
        self.login_page = None
    
    def given_user_is_on_ticketer_homepage(self):
        """Given the user navigates to ticketer.com/en"""
        print("Given: User navigates to Ticketer homepage")
        self.home_page.load_page()
        print("✓ Homepage loaded")
    
    def when_user_accepts_cookies(self):
        """When the user accepts the cookie consent"""
        print("\nWhen: User accepts cookies")
        self.home_page.accept_cookies()
        print("✓ Cookies accepted")
    
    def then_ticketer_logo_should_be_visible(self):
        """Then the Ticketer logo should be visible"""
        print("\nThen: Ticketer logo should be visible")
        self.home_page.verify_logo_visible()
        print("✓ Logo is visible")
    
    def when_user_scrolls_to_customer_success_section(self):
        """When the user scrolls to Customer Success section"""
        print("\nWhen: User scrolls to Customer Success section")
        self.home_page.scroll_to_customer_success_section()
        print("✓ Scrolled to Customer Success")
    
    def when_user_navigates_to_whippet_story(self):
        """When the user navigates to the Whippet story"""
        print("\nWhen: User clicks Right Arrow until Whippet story appears")
        found = self.customer_success_page.navigate_to_whippet_story()
        if found:
            print("✓ Whippet story found")
        else:
            print("⚠ Whippet story may not be visible")
    
    def when_user_clicks_find_out_more_on_whippet(self):
        """When the user clicks Find out more on Whippet story"""
        print("\nWhen: User clicks 'Find out more' on Whippet story")
        self.customer_success_page.click_whippet_find_out_more()
        self.whippet_story_page = WhippetStoryPage(self.page)
        print("✓ Clicked 'Find out more'")
    
    def then_user_should_be_on_whippet_story_page(self):
        """Then the user should be on the Whippet story page"""
        print("\nThen: User should be on Whippet story page")
        url = self.whippet_story_page.verify_url()
        print(f"✓ On Whippet story page: {url}")
    
    def then_whippet_heading_should_be_visible(self):
        """Then the Whippet heading should be visible"""
        print("\nThen: 'Increasing Whippet's passenger numbers' should be visible")
        self.whippet_story_page.verify_heading_visible()
        print("✓ Heading is visible")
    
    def when_user_clicks_login_button(self):
        """When the user clicks the login button"""
        print("\nWhen: User clicks login button")
        new_page = self.home_page.click_login_button()
        self.login_page = LoginPage(new_page)
        print("✓ Login button clicked, new page opened")
    
    def then_user_should_be_on_identity_domain(self):
        """Then the user should be on the identity domain"""
        print("\nThen: User should be on identity domain")
        url = self.login_page.verify_on_identity_domain()
        print(f"✓ On identity domain: {url}")
    
    def when_user_enters_username(self, username: str):
        """When the user enters username"""
        print(f"\nWhen: User enters '{username}' as username")
        self.login_page.enter_username(username)
        print("✓ Username entered")
    
    def when_user_clicks_login_submit_button(self):
        """When the user clicks the login submit button"""
        print("\nWhen: User clicks 'Log in' button")
        self.login_page.click_login_button()
        print("✓ Login button clicked")
    
    def then_password_required_error_should_appear(self):
        """Then the password required error should appear"""
        print("\nThen: 'The Password field is required.' error should appear")
        self.login_page.verify_password_required_error()
        print("✓ Error message visible")
