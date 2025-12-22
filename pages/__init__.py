"""
Page Objects Package
"""

from .base_page import BasePage
from .home_page import HomePage
from .customer_success_page import CustomerSuccessPage
from .whippet_story_page import WhippetStoryPage
from .login_page import LoginPage

__all__ = [
    'BasePage',
    'HomePage',
    'CustomerSuccessPage',
    'WhippetStoryPage',
    'LoginPage'
]
