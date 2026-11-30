from playwright.sync_api import Page
from pages.BasePage import BasePage

class InputPage(BasePage):
    URL = "https://www.qa-practice.com/elements/input/email"

    def __init__(self, page: Page):
        super().__init__(page)
        # Инициализация локаторов
        self.email_input_field = self.page.locator("input[id='id_email']")
        self.result_text = self.page.locator("#result-text")
        self.error_text = self.page.locator("#error_1_id_email > strong:nth-child(1)")

    def fill_email(self, email: str):
        self.email_input_field.clear()
        self.email_input_field.fill(email)

    def submit(self):
        self.page.keyboard.press("Enter")


