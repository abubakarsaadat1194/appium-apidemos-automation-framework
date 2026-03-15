from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class LogTextPage(BasePage):

    ADD_BTN = (
        AppiumBy.ACCESSIBILITY_ID,
        "Add"
    )

    LOG_TEXT = (
        AppiumBy.ID,
        "io.appium.android.apis:id/text"
    )

    def click_add(self):
        self.click(self.ADD_BTN)

    def get_log_text(self):
        return self.get_text(self.LOG_TEXT)