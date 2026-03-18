from selenium import webdriver
from cookies.login_with_cookies import CookieConfig

class Drivers:

    @staticmethod
    def get_chrome_driver():
        driver_instance = webdriver.Chrome()
        cookie_cnf = CookieConfig(driver=driver_instance)
        cookie_cnf.load_cookie()

        driver_instance.maximize_window()
        driver_instance.implicitly_wait(10)

        return driver_instance
