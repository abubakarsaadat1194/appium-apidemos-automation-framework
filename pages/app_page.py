from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class AppPage(BasePage):

    APP = (
        AppiumBy.ACCESSIBILITY_ID,
        "App"
    )

    ALERT_DIALOGS = (
        AppiumBy.ACCESSIBILITY_ID,
        "Alert Dialogs"
    )

    def open_app(self):
        self.click(self.APP)

    def open_alert_dialogs(self):
        self.click(self.ALERT_DIALOGS)