from pages.home_page import HomePage
from pages.views_page import ViewsPage
from pages.controls_page import ControlsPage


def test_checkbox_state(driver):

    home = HomePage(driver)
    views = ViewsPage(driver)
    controls = ControlsPage(driver)

    home.open_views()

    views.open_controls()

    controls.open_light_theme()

    # before click
    assert controls.is_checkbox_enabled() == "true"
    assert controls.is_checkbox_displayed() is True

    controls.click_checkbox()

    # after click
    assert controls.is_checkbox_checked() == "true"