from playwright.sync_api import Page
from pages.BasePage import BasePage


class MultiSelectPage(BasePage):
    URL = "https://www.qa-practice.com/elements/select/mult_select"

    def __init__(self, page: Page):
        super().__init__(page)
        self.place_select = page.locator("#id_choose_the_place_you_want_to_go")
        self.transport_select = page.locator("#id_choose_how_you_want_to_get_there")
        self.when_select = page.locator("#id_choose_when_you_want_to_go")
        self.submit_btn = page.locator("#submit-id-submit")
        self.result_text = page.locator("#result-text")

    def select_place(self, value: str):
        self.place_select.select_option(value)

    def select_transport(self, value: str):
        self.transport_select.select_option(value)

    def select_when(self, value: str):
        self.when_select.select_option(value)

    def submit(self):
        self.submit_btn.click()
