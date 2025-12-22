"""
BDD-Style Automated Test for Ticketer Website
Clean architecture with Page Object Model and Step Definitions
"""

from playwright.sync_api import sync_playwright
from steps import TicketerSteps
import time


def test_ticketer_website_bdd():
    """
    Feature: Ticketer Website Navigation and Login
    
    Scenario: User navigates through Ticketer website to Whippet story and attempts login
    """
    
    with sync_playwright() as playwright:
        # Setup
        browser = playwright.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()
        steps = TicketerSteps(page)
        
        try:
            print("=" * 70)
            print("Feature: Ticketer Website Navigation and Login")
            print("Scenario: Navigate to Whippet story and verify login validation")
            print("=" * 70)
            
            # Scenario steps
            steps.given_user_is_on_ticketer_homepage()
            steps.when_user_accepts_cookies()
            steps.then_ticketer_logo_should_be_visible()
            
            steps.when_user_scrolls_to_customer_success_section()
            steps.when_user_navigates_to_whippet_story()
            steps.when_user_clicks_find_out_more_on_whippet()
            
            steps.then_user_should_be_on_whippet_story_page()
            steps.then_whippet_heading_should_be_visible()
            
            steps.when_user_clicks_login_button()
            steps.then_user_should_be_on_identity_domain()
            
            steps.when_user_enters_username("Test")
            steps.when_user_clicks_login_submit_button()
            steps.then_password_required_error_should_appear()
            
            # Success
            print("\n" + "=" * 70)
            print("✓ ALL TESTS PASSED SUCCESSFULLY!")
            print("=" * 70)
            
            time.sleep(3)
            
        except Exception as e:
            print(f"\n✗ TEST FAILED: {str(e)}")
            page.screenshot(path="test_failure_screenshot.png")
            print("Screenshot saved: test_failure_screenshot.png")
            raise
        
        finally:
            browser.close()


if __name__ == "__main__":
    print("Starting Ticketer Website BDD Test")
    test_ticketer_website_bdd()
