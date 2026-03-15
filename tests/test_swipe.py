from pages.home_page import HomePage
from pages.views_page import ViewsPage
from pages.gallery_page import GalleryPage


def test_swipe_gallery(driver):

    home = HomePage(driver)
    views = ViewsPage(driver)
    gallery = GalleryPage(driver)

    home.open_views()

    views.open_gallery()

    gallery.open_photos()

    gallery.swipe_left_from_image()

    gallery.swipe_left_from_image()