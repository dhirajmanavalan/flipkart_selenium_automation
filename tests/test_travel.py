import pytest
from pages.drivers import Drivers
from pages.travels_page import TravelPage
from utils.logger import LogGenerator

log = LogGenerator.loggen()


@pytest.mark.travel
def test_open_flights():

    log.info("Starting Travel Test")

    driver = Drivers.get_chrome_driver()
    log.info("Browser opened successfully")

    travel_page = TravelPage(driver)

    log.info("Clicking Flights section")

    travel_page.click_travel()

    log.info("Flights page opened successfully")

    log.info("Clicking my trips")
    travel_page.click_my_trips()

    log.info("Clicking plan a trip")
    travel_page.click_plan_trip()

    log.info("CLicked round trip")
    travel_page.click_round_trip()
    #
    # log.info("Entering from city")
    # travel_page.enter_from_city("Madurai")
    #
    # log.info("Entering to city")
    # travel_page.enter_from_city("Coimbatore")

    input()

    driver.quit()

    log.info("Browser closed")