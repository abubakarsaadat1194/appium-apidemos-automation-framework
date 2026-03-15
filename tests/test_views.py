from pages.home_page import HomePage
from pages.views_page import ViewsPage


def test_open_views(driver):

    home = HomePage(driver)
    views = ViewsPage(driver)

    home.open_views()

    views.open_controls()

    assert views.is_controls_open()