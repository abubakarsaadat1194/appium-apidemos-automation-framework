from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class AlertPage(BasePage):

    OK_CANCEL = (
        AppiumBy.ACCESSIBILITY_ID,
        "OK Cancel dialog with a message"
    )

    OK_BTN = (
        AppiumBy.ID,
        "android:id/button1"
    )

    CANCEL_BTN = (
        AppiumBy.ID,
        "android:id/button2"
    )

    def open_ok_cancel(self):
        self.click(self.OK_CANCEL)

    def click_ok(self):
        self.click(self.OK_BTN)

    def click_cancel(self):
        self.click(self.CANCEL_BTN)