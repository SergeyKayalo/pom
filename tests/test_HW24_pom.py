import pytest
from playwright.sync_api import expect, TimeoutError

# ---------------------------input-----------------------------


def test_input_positive(input_page):
    test_email = "test@gmail.com"
    input_page.open()
    input_page.fill_email(test_email)
    input_page.submit()
    expect(input_page.result_text).to_have_text(test_email)


def test_input_negative(input_page):
    input_page.open()
    input_page.fill_email("testgmail.com")
    input_page.submit()
    expect(input_page.error_text).to_have_text("Enter a valid email address.")


#---------------------------button----------------------


def test_button_positive(disable_btn_page):
    disable_btn_page.open()
    expect(disable_btn_page.submit_btn).to_be_disabled()
    disable_btn_page.select_state("Enabled")
    expect(disable_btn_page.submit_btn).to_be_enabled()
    disable_btn_page.submit()
    expect(disable_btn_page.result_text).to_have_text("Submitted")


def test_button_negative(disable_btn_page):
    disable_btn_page.open()
    expect(disable_btn_page.submit_btn).to_be_disabled()
    with pytest.raises(TimeoutError, match="element is not enabled"):
        disable_btn_page.submit_btn.click(timeout=1000)


#------------------------Checkboxes------------------------------------


def test_checkbox_positive(checkbox_page):
    checkbox_page.open()
    expect(checkbox_page.checkbox).not_to_be_checked()
    checkbox_page.checkbox.check()
    expect(checkbox_page.checkbox).to_be_checked()
    checkbox_page.submit()
    expect(checkbox_page.result_text).to_have_text("select me or not")


def test_checkbox_negative(checkbox_page):
    checkbox_page.open()
    expect(checkbox_page.checkbox).not_to_be_checked()
    checkbox_page.submit()
    expect(checkbox_page.result_text).not_to_be_visible()


#--------------------------Select--------------------------------------------


def test_select_positive(multiselect_page):
    multiselect_page.open()
    multiselect_page.select_place("Sea")
    multiselect_page.select_transport("Bus")
    multiselect_page.select_when("Tomorrow")
    multiselect_page.submit()
    expect(multiselect_page.result_text).to_have_text("to go by bus to the sea tomorrow")


def test_select_negative(multiselect_page):
    multiselect_page.open()
    multiselect_page.select_place("Sea")
    # транспорт не выбран
    multiselect_page.select_when("Tomorrow")
    multiselect_page.submit()
    expect(multiselect_page.result_text).not_to_be_visible()


#------------------------------new tab--------------------------------


def test_tab_positive(new_tab_page):
    new_tab_page.open()
    new_tab = new_tab_page.open_new_tab()
    expect(new_tab.locator("#result")).to_have_text("I am a new page in a new tab")


def test_tab_negative(new_tab_page):
    new_tab_page.open()
    with pytest.raises(TimeoutError):
        with new_tab_page.page.context.expect_page(timeout=2000):
            new_tab_page.click_dropdown()  # клик по раскрывающемуся списку, а не ссылке


#----------------------text area-------------------------------


def test_text_positive(text_area_page):
    text_area_page.open()
    text_area_page.fill_text("один\nдва\nтри")
    assert text_area_page.is_valid() is True
    assert text_area_page.validation_message() == ""
    text_area_page.submit()
    expect(text_area_page.result_text).to_have_text("один два три")


def test_text_negative(text_area_page):
    text_area_page.open()
    assert text_area_page.is_valid() is False, "Ошибка: HTML5 валидация не сработала!"
    assert text_area_page.validation_message() != ""


#---------------------Alerts---------------------


def test_alerts_positive(alert_page):
    alert_page.open()
    alert_page.submit_prompt("Test 123")
    expect(alert_page.result_text).to_have_text("Test 123")


def test_alerts_negative(alert_page):
    alert_page.open()
    alert_page.cancel_prompt()
    expect(alert_page.result_text).to_have_text("You canceled the prompt")


#----------------------Drag and Drop----------------------


def test_dragndrop_positive(dragndrop_page):
    dragndrop_page.open()
    dragndrop_page.drag_item_to(dragndrop_page.dropzone)
    expect(dragndrop_page.result_text).to_have_text("Dropped!")


def test_dragndrop_negative(dragndrop_page):
    dragndrop_page.open()
    dragndrop_page.drag_item_to(dragndrop_page.not_dropzone)
    expect(dragndrop_page.result_text).not_to_be_visible()


#-------------------------Iframes--------------------------


def test_iframe_positive(iframe_page):
    iframe_page.open()
    iframe_page.open_burger_menu()
    expect(iframe_page.promo_text).to_be_visible()


def test_iframe_negative(iframe_page):
    iframe_page.open()
    expect(iframe_page.promo_text).not_to_be_visible()


#-------------------------Pop-Up----------------------------


def test_popup_positive(popup_page):
    popup_page.open()
    expect(popup_page.modal).not_to_be_visible()
    popup_page.open_modal()
    expect(popup_page.modal).to_be_visible()
    popup_page.check_option()
    popup_page.send()
    expect(popup_page.result_text).to_have_text("select me or not")


def test_popup_negative(popup_page):
    popup_page.open()
    expect(popup_page.modal).not_to_be_visible()
    popup_page.open_modal()
    expect(popup_page.modal).to_be_visible()
    popup_page.close()
    expect(popup_page.result_text).not_to_be_visible()
