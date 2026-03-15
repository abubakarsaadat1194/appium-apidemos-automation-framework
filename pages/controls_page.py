from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class ControlsPage(BasePage):

    LIGHT_THEME = (
        AppiumBy.ACCESSIBILITY_ID,
        "1. Light Theme"
    )

    CHECKBOX = (
        AppiumBy.CLASS_NAME,
        "android.widget.CheckBox"
    )

    def open_light_theme(self):
        self.click(self.LIGHT_THEME)

    def click_checkbox(self):
        self.click(self.CHECKBOX)

    def is_checkbox_checked(self):
        el = self.wait(self.CHECKBOX)
        return el.get_attribute("checked")
    def is_checkbox_enabled(self):

        el = self.wait(self.CHECKBOX)

        return el.get_attribute("enabled")

    def is_checkbox_displayed(self):

        el = self.wait(self.CHECKBOX)

        return el.is_displayed()