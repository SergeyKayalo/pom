from playwright.sync_api import Page

class FooterComponent:
    def __init__(self, page: Page):
        self.page = page
        self.whats_new_link = page.locator('a[href="/whats_new/"]') # Элемент футера
        self.contact_link = page.locator('a[href="/contact/"]') # Элемент футера

    # Методы компонента
    def open_contact_form(self):
        from pages.contact_page import ContactPage # импорт тут чтоб не было замкнутого импорта

        self.contact_link.click()
        return ContactPage(self.page) # При нажатии открывается новая страница в той же вкладке

    def open_whats_new_link(self):
        self.whats_new_link.click()

