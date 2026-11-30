from playwright.sync_api import Page
from pages.BasePage import BasePage

class DisableButtonPage(BasePage):
    URL = "https://www.qa-practice.com/elements/button/disabled"

    def __init__(self, page: Page):
        super().__init__(page)
        # Инициализация локаторов
        self.submit_btn = page.locator("#click-id-submit")
        self.state_select = page.locator("#id_select_state")
        self.result_text = page.locator("#result-text")

    # Методы действий (шаги пользователя)
    def submit(self):
        self.submit_btn.click()

    def select_click_btn_state(self, state: str):
        self.state_select.select_option(state)

