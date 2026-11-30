from playwright.sync_api import Page
from pages.BasePage import BasePage


class AlertPromptPage(BasePage):
    URL = "https://www.qa-practice.com/elements/alert/prompt"

    def __init__(self, page: Page):
        super().__init__(page)
        self.button = page.locator(".a-button")
        self.result_text = page.locator("#result-text")

    def submit_prompt(self, text: str):
        self.page.once("dialog", lambda dialog: dialog.accept(text))
        self.button.click()

    def cancel_prompt(self):
        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.button.click()
