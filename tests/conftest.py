import pytest
from playwright.sync_api import Page
import time
from selenium import webdriver


from pages.button_disabled_page import DisableButtonPage

@pytest.fixture
def disable_btn_page(page: Page):
    return DisableButtonPage(page)

