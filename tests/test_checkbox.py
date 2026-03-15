from pages.home_page import HomePage
from pages.views_page import ViewsPage
from pages.controls_page import ControlsPage


def test_checkbox(driver):

    home = HomePage(driver)
    views = ViewsPage(driver)
    controls = ControlsPage(driver)

    home.open_views()

    views.open_controls()

    controls.open_light_theme()

    controls.click_checkbox()

    assert controls.is_checkbox_checked() == "true"