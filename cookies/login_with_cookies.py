import pickle

class CookieConfig:
    def __init__(self,driver):
        self.driver = driver


    def load_cookie(self):

        self.driver.get("https://www.flipkart.com")
        self.driver.maximize_window()
        cookies = pickle.load(open(r"C:\Users\dhira\PycharmProjects\Selenium\cookies\flipkart_cookies.pkl", "rb"))

        for cookie in cookies:
            self.driver.add_cookie(cookie)

        self.driver.refresh()
        self.driver.implicitly_wait(10)

        print("Logged in with Cookies")
