"""
Customer Success Page Object - Carousel and story navigation
"""

from .base_page import BasePage
import time


class CustomerSuccessPage(BasePage):
    """Page object for customer success stories carousel"""
    
    # Selectors
    CAROUSEL_ACTIVE_ITEMS = ".slick-active, .active, .slick-current, [aria-hidden='false']"
    NEXT_BUTTON = "button.slick-next, button[aria-label*='next' i], button[class*='next'], .slick-next"
    
    def navigate_to_whippet_story(self, max_clicks: int = 15):
        """Navigate through carousel until Whippet story is visible"""
        for i in range(max_clicks):
            if self._is_whippet_visible():
                return True
            
            # Click next arrow
            try:
                next_button = self.page.locator(self.NEXT_BUTTON).first
                if next_button.is_visible() and next_button.is_enabled():
                    next_button.click(timeout=3000)
                    time.sleep(1.5)
                else:
                    break
            except Exception as e:
                print(f"Error clicking next: {str(e)}")
                break
        
        return self._is_whippet_visible()
    
    def _is_whippet_visible(self) -> bool:
        """Check if Whippet story is in the active carousel slide"""
        try:
            active_items = self.page.locator(self.CAROUSEL_ACTIVE_ITEMS)
            for i in range(active_items.count()):
                item = active_items.nth(i)
                item_text = item.inner_text()
                if "whippet" in item_text.lower():
                    return True
        except:
            pass
        return False
    
    def click_whippet_find_out_more(self):
        """Click the 'Find out more' link for the Whippet story"""
        time.sleep(1)
        
        # Find in active slide containing Whippet
        active_slides = self.page.locator(self.CAROUSEL_ACTIVE_ITEMS)
        
        for i in range(active_slides.count()):
            slide = active_slides.nth(i)
            try:
                slide_text = slide.inner_text()
                if "whippet" in slide_text.lower():
                    whippet_link = slide.locator("a:has-text('Find out more'), a:has-text('find out more')").first
                    if whippet_link.is_visible():
                        whippet_link.click(timeout=5000)
                        self.wait_for_load()
                        return
            except:
                continue
        
        # Fallback: find by href
        whippet_link = self.page.locator("a[href*='whippet']").first
        if whippet_link.is_visible(timeout=2000):
            whippet_link.click(timeout=5000)
            self.wait_for_load()
            return
        
        raise Exception("Could not find Whippet 'Find out more' link")
