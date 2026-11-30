from playwright.sync_api import expect

def test_contact_us_available_on_disabled_btn_page(disable_btn_page):
    disable_btn_page.open()
    contact_page = disable_btn_page.footer.open_contact_form()
    expect(contact_page.email_input_field).to_be_visible()

def test_press_click_button_after_enabling(disable_btn_page):
    disable_btn_page.open()
    disable_btn_page.select_state("Enabled")
    disable_btn_page.submit()
    expect(disable_btn_page.result_text).to_have_text("Submitted")

def test_click_button_is_disabled_by_default(disable_btn_page):
    disable_btn_page.open()
    expect(disable_btn_page.submit_btn).to_be_disabled()