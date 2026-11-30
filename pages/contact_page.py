from playwright.sync_api import Page
from pages.BasePage import BasePage

class ContactPage(BasePage):
    URL = "https://www.qa-practice.com/contact/"

    def __init__(self, page: Page):
        super().__init__(page)
        # Инициализация локаторов
        self.name_input_field = self.page.locator("#id_name")
        self.email_input_field = self.page.locator("#id_email")
        self.message_input_field = self.page.locator("#id_message")
        self.submit_btn = self.page.locator("#submit-id-submit")

    def fill_name(self, name: str):
        self.name_input_field.clear()
        self.name_input_field.fill(name)

    def fill_email(self, email: str):
        self.email_input_field.clear()
        self.email_input_field.fill(email)

    def fill_message(self, message: str):
        self.message_input_field.clear()
        self.message_input_field.fill(message)

    def submit(self):
        self.submit_btn.click()
