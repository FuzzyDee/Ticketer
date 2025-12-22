"""
Whippet Story Page Object
"""

from .base_page import BasePage


class WhippetStoryPage(BasePage):
    """Page object for the Whippet customer success story page"""
    
    EXPECTED_URL_PARTS = ["whippet", "customer-success"]
    EXPECTED_HEADING = "Increasing Whippet's passenger numbers"
    
    def verify_url(self):
        """Verify we're on the Whippet story page"""
        current_url = self.get_current_url()
        
        url_match = all(part in current_url.lower() for part in self.EXPECTED_URL_PARTS)
        
        if not url_match:
            expected_urls = [
                "https://ticketer.com/customer-success-stories/whippet-bus-and-ticketer/",
                "https://ticketer.com/customer-success-stories/whippet-bus-and-ticketer",
                "https://www.ticketer.com/customer-success-stories/whippet-bus-and-ticketer/",
                "https://www.ticketer.com/customer-success-stories/whippet-bus-and-ticketer"
            ]
            url_match = any(expected in current_url for expected in expected_urls)
        
        assert url_match, f"Expected Whippet success story URL, but got: {current_url}"
        return current_url
    
    def verify_heading_visible(self):
        """Verify the main heading is visible"""
        self.assert_text_visible(self.EXPECTED_HEADING)
