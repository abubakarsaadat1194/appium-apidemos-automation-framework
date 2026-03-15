from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class ViewsPage(BasePage):

    CONTROLS = (
        AppiumBy.ACCESSIBILITY_ID,
        "Controls"
    )

    LIGHT_THEME = (
        AppiumBy.ACCESSIBILITY_ID,
        "1. Light Theme"
    )
    GALLERY = (
        AppiumBy.ACCESSIBILITY_ID,
        "Gallery"
    )
    WEBVIEW = (
        AppiumBy.ACCESSIBILITY_ID,
        "WebView"
    )

    def open_controls(self):
        self.click(self.CONTROLS)

    def is_controls_open(self):
        return self.is_visible(self.LIGHT_THEME)
    
    def open_gallery(self):
        self.click(self.GALLERY)
    def scroll_to_webview(self):

        self.driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiScrollable(new UiSelector().scrollable(true))'
            '.scrollIntoView(new UiSelector().text("WebView"))'
        )