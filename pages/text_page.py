from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class TextPage(BasePage):

    TEXT = (
        AppiumBy.ACCESSIBILITY_ID,
        "Text"
    )

    LOG_TEXT_BOX = (
        AppiumBy.ACCESSIBILITY_ID,
        "LogTextBox"
    )

    def open_text(self):
        self.click(self.TEXT)

    def open_log_textbox(self):
        self.click(self.LOG_TEXT_BOX)