import pytest
from pages.drivers import Drivers
from pages.search_page import SearchPage
from utils.logger import LogGenerator

log = LogGenerator.loggen()


@pytest.mark.search
class TestSearch:

    def test_search_product(self):

        log.info("Starting Search Test")

        driver = Drivers.get_chrome_driver()

        search_page = SearchPage(driver)

        log.info("Searching product")

        search_page.search_product("waterbottle")



        driver.quit()

        log.info("Search Test Completed")