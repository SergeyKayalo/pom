from playwright.sync_api import Page
from pages.BasePage import BasePage


class TextAreaPage(BasePage):
    URL = "https://www.qa-practice.com/elements/textarea/single"

    def __init__(self, page: Page):
        super().__init__(page)
        self.text_area = page.locator("#id_text_area")
        self.submit_btn = page.locator("#submit-id-submit")
        self.result_text = page.locator("#result-text")

    def fill_text(self, text: str):
        self.text_area.fill(text)

    def submit(self):
        self.submit_btn.click()

    # Состояние HTML5-валидации проверяем через evaluate — это не атрибут DOM
    def is_valid(self) -> bool:
        return self.text_area.evaluate("el => el.checkValidity()")

    def validation_message(self) -> str:
        return self.text_area.evaluate("el => el.validationMessage")
