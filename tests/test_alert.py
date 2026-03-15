from pages.app_page import AppPage
from pages.alert_page import AlertPage


def test_alert_ok(driver):

    app = AppPage(driver)
    alert = AlertPage(driver)

    app.open_app()

    app.open_alert_dialogs()

    alert.open_ok_cancel()

    alert.click_ok()