from playwright.sync_api import Locator, Page
from pages.BasePage import BasePage


class DragDropPage(BasePage):
    URL = "https://www.qa-practice.com/elements/dragndrop/images"

    def __init__(self, page: Page):
        super().__init__(page)
        self.item = page.locator(".rect-draggable")
        self.dropzone = page.locator("#rect-droppable2")
        self.result_text = page.locator("#rect-droppable2 > p:nth-child(1)")
        self.not_dropzone = page.locator("#req_header")  # дропзона для негативного теста

    def drag_item_to(self, target: Locator):
        self.item.hover()
        self.page.mouse.down()
        target.hover()
        self.page.mouse.up()
