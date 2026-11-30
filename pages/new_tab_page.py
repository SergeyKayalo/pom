from playwright.sync_api import Page
from pages.BasePage import BasePage


class NewTabPage(BasePage):
    URL = "https://www.qa-practice.com/elements/new_tab/link"

    def __init__(self, page: Page):
        super().__init__(page)
        self.new_tab_link = page.locator("#new-page-link")
        self.dropdown = page.locator("#req_header")  # элемент рядом, который новую вкладку НЕ открывает

    def open_new_tab(self) -> Page:
        with self.page.context.expect_page() as new_page_info:
            self.new_tab_link.click()
        return new_page_info.value

    def click_dropdown(self):
        self.dropdown.click()
