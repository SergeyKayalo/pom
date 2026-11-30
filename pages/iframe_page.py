from playwright.sync_api import Page
from pages.BasePage import BasePage


class IframePage(BasePage):
    URL = "https://www.qa-practice.com/elements/iframe/iframe_page"

    def __init__(self, page: Page):
        super().__init__(page)
        self.frame = page.frame_locator("iframe")
        self.burger_btn = self.frame.locator(".navbar-toggler-icon")
        self.promo_text = self.frame.locator(".col-sm-4 > h4:nth-child(1)")

    def open_burger_menu(self):
        self.burger_btn.click()
