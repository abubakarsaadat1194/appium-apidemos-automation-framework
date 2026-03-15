from pages.text_page import TextPage
from pages.log_text_page import LogTextPage


def test_log_textbox(driver):

    text = TextPage(driver)
    log = LogTextPage(driver)

    text.open_text()

    text.open_log_textbox()

    # first click
    log.click_add()

    first = log.get_log_text()

    # second click
    log.click_add()

    second = log.get_log_text()

    assert len(second) > len(first)