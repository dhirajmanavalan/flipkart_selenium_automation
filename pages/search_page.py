from tkinter.font import names

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SearchPage:

    search_box = (By.NAME, "q")
    # product_names = (By.XPATH,'//*[@id="container"]/div/div[3]/div[1]/div[2]/div[2]/div/div/div/a/div[2]/div[1]')
    # product_price = (By.XPATH,'//*[@id="container"]/div/div[3]/div[1]/div[2]/div[2]/div/div/div/a/div[2]/div[2]/div[1]')


    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def search_product(self, product_name):

        search_input = self.wait.until(
            EC.visibility_of_element_located(self.search_box))

        search_input.send_keys(product_name)
        search_input.submit()


    # def get_products(self):
    #     names = self.wait.until(EC.presence_of_all_elements_located(self.product_names))
    #     prices = self.wait.until(EC.presence_of_all_elements_located(self.product_price))
    #
    #     for name,price in zip(names,prices):
    #         print(name.text)
    #         print(price.text)
    #         print('============')
