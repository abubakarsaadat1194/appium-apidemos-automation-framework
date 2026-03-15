from pages.home_page import HomePage
from pages.views_page import ViewsPage


def test_scroll_to_webview(driver):

    home = HomePage(driver)
    views = ViewsPage(driver)

    home.open_views()

    views.scroll_to_webview()