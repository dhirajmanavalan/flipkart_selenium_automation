import pytest
from pages.drivers import Drivers
from pages.Profile_Page import ProfilePage
from utils.logger import LogGenerator

log = LogGenerator.loggen()


@pytest.mark.orders
def test_open_orders():

    log.info("Starting Orders Test")

    driver = Drivers.get_chrome_driver()

    profile = ProfilePage(driver)

    log.info("Clicking profile icon")

    profile.click_profile()

    log.info("Opening Orders page")

    profile.click_orders()

    input()

    driver.quit()

    log.info("Orders Test Completed")