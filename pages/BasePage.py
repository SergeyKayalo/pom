from playwright.sync_api import Page
from components.footer import FooterComponent

class BasePage:
    URL = None # Заглушка, которую переопределим в дочерних классах

    def __init__(self, page: Page):
        self.page = page
        self.footer = FooterComponent(self.page) # подключаем компонент

    def open(self):
        if self.URL is None:
            raise ValueError(f"Укажите атрибут URL в классе {self.__class__.__name__}")
        self.page.goto(self.URL)

