import pytest
from pages.drivers import Drivers
from pages.search_page import SearchPage
from pages.cart_page import CartPage
from utils.logger import LogGenerator

log = LogGenerator.loggen()


@pytest.mark.cart
class TestCart:

    def test_click_on_product(self):

        log.info("Starting Cart Test")

        driver = Drivers.get_chrome_driver()

        log.info("Browser opened successfully")

        search_page = SearchPage(driver)
        cart_page = CartPage(driver)

        log.info("Searching product")

        search_page.search_product("shoe")

        log.info("Clicking product with filters")

        cart_page.click_on_product(filter_1="NOBELITE", filter_2="Premium")

        cart_page.add_to_cart_if_available()

        # log.info("Checking add to cart")
        # cart_page.add_to_cart_if_available()
        # log.info('Added to cart successful')

        input()

        driver.quit()

        log.info("Browser closed")
        log.info("Cart Test Completed Successfully")