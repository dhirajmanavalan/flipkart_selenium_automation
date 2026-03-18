from pydoc import plainpager
from tokenize import triple_quoted

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TravelPage:

    flights_tab = (By.XPATH, "//a[contains(@href,'flights-travel')]")
    my_trips = (By.XPATH, "//img[contains(@src,'d9a361b1deed1aa7')]")
    plan_trip = (By.XPATH, "//a[contains(text(),'PLAN A TRIP')]")
    trip_click = (By.XPATH, "//label[contains(@class,'H3i0Id') and contains(@class,'HGcA5W')]")

    from_input = (By.XPATH, "//input[contains(@class, 'afiehA') and contains(@class,'ZvxNMK') and contains(@class,'dIPldQ ') ]")
    to_input = (By.XPATH, "//input[contains(@class, 'afiehA') and contains(@class,'ZvxNMK') and contains(@class,'rPbh97 ') ]")

    # //*[@id="container"]/div/div[1]/div/div/div/div/div/div/div/div/div/div[1]/div/div/div[1]/div/div[1]/div/div/div/div/div/div/div/div/div[2]/a

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def click_travel(self):

        flight = self.wait.until(
            EC.element_to_be_clickable(self.flights_tab)
        )

        flight.click()

    def click_my_trips(self):

        trip = self.wait.until(EC.element_to_be_clickable(self.my_trips))
        trip.click()

    def click_plan_trip(self):

        plan = self.wait.until(EC.element_to_be_clickable(self.plan_trip))
        plan.click()

    def click_round_trip(self):

        round_tr = self.wait.until(EC.element_to_be_clickable(self.trip_click))
        round_tr.click()

    # def enter_from_city(self, city):
    #     from_field = self.wait.until(
    #         EC.element_to_be_clickable(self.from_input))
    #
    #     from_field.clear()
    #     from_field.send_keys(city)
    #
    # def enter_to_city(self, city):
    #     to_field = self.wait.until(
    #         EC.element_to_be_clickable(self.to_input))
    #
    #     to_field.clear()
    #     to_field.send_keys(city)