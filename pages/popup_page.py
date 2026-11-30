from playwright.sync_api import Page
from pages.BasePage import BasePage


class PopupPage(BasePage):
    URL = "https://www.qa-practice.com/elements/popup/modal"

    def __init__(self, page: Page):
        super().__init__(page)
        self.modal = page.locator("#exampleModal")
        self.open_modal_btn = page.locator("button.btn:nth-child(3)")
        self.send_btn = page.locator("button.btn:nth-child(2)")
        self.close_btn = page.locator("button.btn:nth-child(1)")
        self.checkbox = page.locator("#id_checkbox_0")
        self.result_text = page.locator("#result-text")

    def open_modal(self):
        self.open_modal_btn.click()

    def check_option(self):
        self.checkbox.check()

    def send(self):
        self.send_btn.click()

    def close(self):
        self.close_btn.click()
