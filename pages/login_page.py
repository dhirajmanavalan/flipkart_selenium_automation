from selenium.webdriver.support.wait import WebDriverWait


class LoginPage:
      def __init__(self,driver):
          self.driver =driver
          self.wait = WebDriverWait(self.driver,10)
