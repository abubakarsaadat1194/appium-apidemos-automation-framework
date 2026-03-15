from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class HomePage(BasePage):

    VIEWS = (
        AppiumBy.ACCESSIBILITY_ID,
        "Views"
    )

    def open_views(self):
        self.click(self.VIEWS)