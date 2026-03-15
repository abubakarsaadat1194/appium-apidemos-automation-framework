from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from appium.webdriver.common.appiumby import AppiumBy


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    def wait(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def click(self, locator):
        self.wait(locator).click()

    def type(self, locator, text):
        el = self.wait(locator)
        el.clear()
        el.send_keys(text)

    def get_text(self, locator):
        return self.wait(locator).text

    def is_visible(self, locator):
        return self.wait(locator)
    
    def allow_permission_if_present(self):

        try:

            allow = self.driver.find_element(
                AppiumBy.ID,
                "com.android.permissioncontroller:id/permission_allow_button"
            )

            allow.click()

        except:
            pass