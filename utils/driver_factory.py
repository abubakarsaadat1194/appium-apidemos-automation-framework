from appium import webdriver
from appium.options.android import UiAutomator2Options

from config.config import *


def create_driver():

    options = UiAutomator2Options()

    options.platform_name = PLATFORM_NAME
    options.device_name = DEVICE_NAME
    options.automation_name = AUTOMATION_NAME

    options.udid = UDID

    options.app = APP_PATH
    options.auto_grant_permissions = True
    options.new_command_timeout = 300

    driver = webdriver.Remote(
        command_executor=APPIUM_URL,
        options=options
    )
    print("APP PATH =", APP_PATH)
    return driver