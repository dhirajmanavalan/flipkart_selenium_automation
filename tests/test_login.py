import pytest
from pages.drivers import Drivers
from pages.login_page import LoginPage
from utils.logger import LogGenerator

log = LogGenerator.loggen()


@pytest.mark.login
class TestLogin:

    def test_login_with_cookies(self):

        log.info("Starting Login Test")

        driver = Drivers.get_chrome_driver()

        log.info("Flipkart opened successfully")

        login_page = LoginPage(driver)

        log.info("Login completed using cookies")

        input()

        driver.quit()

        log.info("Browser closed")