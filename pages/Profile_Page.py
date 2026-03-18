from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ProfilePage:

    profile_icon = (By.XPATH, "(//div[contains(@class,'wszdrO')])[1]")
    orders_option = (By.XPATH, "(//div[contains(text(),'Orders')])[1]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def click_profile(self):

        profile = self.wait.until(
            EC.element_to_be_clickable(self.profile_icon)
        )

        profile.click()

    def click_orders(self):

        orders = self.wait.until(
            EC.element_to_be_clickable(self.orders_option)
        )

        orders.click()