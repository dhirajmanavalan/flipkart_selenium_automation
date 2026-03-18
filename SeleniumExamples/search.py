import pickle
from selenium import webdriver
import time

from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.flipkart.com")
driver.maximize_window()

cookies = pickle.load(open(r"C:\Users\dhira\PycharmProjects\Selenium\cookies\flipkart_cookies.pkl", "rb"))

for cookie in cookies:
    driver.add_cookie(cookie)

driver.refresh()

time.sleep(5)

search_box = driver.find_element(By.NAME,'q')

search_box.send_keys("iphone")

# press search
search_box.submit()

time.sleep(5)

driver.quit()