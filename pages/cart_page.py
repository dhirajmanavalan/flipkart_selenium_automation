from selenium.common import TimeoutException, ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from  selenium.webdriver import ActionChains

class CartPage:

    Add_To_Cart = (By.XPATH, "//body/div[@id='container']/div/div[@class='HaReuk']/div[@class='cDeXU9']/div[@class='uBUBH6']/div/div[@class='css-g5y9jx r-13awgt0']/div[@class='css-g5y9jx']/div[@class='css-g5y9jx']/div[@class='css-g5y9jx']/div[@class='css-g5y9jx r-13awgt0 r-1iqfa7g r-60vfwk']/div[@class='css-g5y9jx r-13awgt0 r-1iqfa7g r-60vfwk']/div[@class='BOoM4k PrxSXh']/div[@id='slot-list-container']/div[@class='lQLKCP']/div[@class='fWi7J_']/div/div[@class='yiQOTv']/div[@class='CTTtEa']/div[@class='OmE16y']/div[@class='CTTtEa']/div[@class='OmE16y']/div[@class='CTTtEa']/div[@class='OmE16y']/div[@class='asbjxx A02XR3 lV7ANv Yd5OMU']/div/div[@class='css-g5y9jx r-13awgt0 r-eqz5dr']/div/div/div/div[@class='_1psv1zeb9 _1psv1ze0']/div[@class='css-g5y9jx']/div[@class='_1psv1zeb9 _1psv1ze0 _7dzyg20 _1psv1ze9l _1psv1ze7o _1psv1ze2u _1psv1ze53']/div[@class='css-g5y9jx']/div[1]/div[1]/div[1]/div[1]/div[2]")

    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)


    def click_on_product(self, filter_1,filter_2,filter_3=" "):

       try:
           PRODUCT_NAME = (By.XPATH,
                           f"//div[contains(text(), '{filter_1}') and contains(text(), '{filter_2}')  and contains(normalize-space(), '{filter_3}')]")

           elements = WebDriverWait(driver=self.driver, timeout=10).until(
               EC.presence_of_all_elements_located(PRODUCT_NAME)
           )

           elements[0].click()

       except Exception as e:
            print("product Not Found")



    def add_to_cart_if_available(self):


        element = self.wait.until(EC.element_to_be_clickable(self.Add_To_Cart))

        element.click()








    #     self.driver.execute_script(
    #         "arguments[0].scrollIntoView({block:'center'});",element
    #     )
    #     try:
    #         element.click()
    #     except ElementClickInterceptedException:
    #         self.driver.execute_script("arguments[0].click();",element)

        # # try:
        # Add_TO_CART = (By.XPATH,"//button[contains(text(),'Add to cart')]")
        # add_button = self.wait.until(EC.element_to_be_clickable(Add_TO_CART))
        # add_button.click()
        # print('Product added to cart')
        #
        # # except Exception as e:
        # #     print("Add to cart for product not available")
