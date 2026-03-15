from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class GalleryPage(BasePage):

    PHOTOS = (
        AppiumBy.ACCESSIBILITY_ID,
        "1. Photos"
    )

    IMAGE = (
        AppiumBy.CLASS_NAME,
        "android.widget.ImageView"
    )

    FIRST_IMAGE = (
        AppiumBy.XPATH,
        '//android.widget.Gallery[@resource-id="io.appium.android.apis:id/gallery"]/android.widget.ImageView[1]'
    )

    def open_photos(self):
        self.click(self.PHOTOS)

    def swipe_left_from_image(self):

        el = self.wait(self.FIRST_IMAGE)

        location = el.location
        size = el.size

        start_x = location["x"] + size["width"] - 10
        end_x = location["x"] + 10

        y = location["y"] + size["height"] // 2

        self.driver.swipe(
            start_x,
            y,
            end_x,
            y,
            500
        )