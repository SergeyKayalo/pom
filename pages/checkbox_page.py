from playwright.sync_api import Page
from pages.BasePage import BasePage


class CheckboxPage(BasePage):
    URL = "https://www.qa-practice.com/elements/checkbox/single_checkbox"

    def __init__(self, page: Page):
        super().__init__(page)
        self.checkbox = page.locator("#id_checkbox_0")
        self.submit_btn = page.locator("#submit-id-submit")
        self.result_text = page.locator("#result-text")

    def submit(self):
        self.submit_btn.click()
