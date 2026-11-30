import pytest
from playwright.sync_api import Page

from pages.button_disabled_page import DisableButtonPage
from pages.checkbox_page import CheckboxPage
from pages.input_page import InputPage
from pages.multiselect_page import MultiSelectPage
from pages.new_tab_page import NewTabPage
from pages.textarea_page import TextAreaPage
from pages.alert_prompt_page import AlertPromptPage
from pages.dragndrop_page import DragDropPage
from pages.iframe_page import IframePage
from pages.popup_page import PopupPage


@pytest.fixture
def disable_btn_page(page: Page):
    return DisableButtonPage(page)

@pytest.fixture
def input_page(page: Page):
    return InputPage(page)

@pytest.fixture
def checkbox_page(page: Page):
    return CheckboxPage(page)

@pytest.fixture
def multiselect_page(page: Page):
    return MultiSelectPage(page)

@pytest.fixture
def new_tab_page(page: Page):
    return NewTabPage(page)

@pytest.fixture
def text_area_page(page: Page):
    return TextAreaPage(page)

@pytest.fixture
def alert_page(page: Page):
    return AlertPromptPage(page)

@pytest.fixture
def dragndrop_page(page: Page):
    return DragDropPage(page)

@pytest.fixture
def iframe_page(page: Page):
    return IframePage(page)

@pytest.fixture
def popup_page(page: Page):
    return PopupPage(page)
