import pickle
from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.flipkart.com")

print("Login manually and enter OTP")

input("After login press ENTER here...")

cookies = driver.get_cookies()

with open(r"C:\Users\dhira\PycharmProjects\Selenium\cookies\flipkart_cookies.pkl", "wb") as file:
    pickle.dump(cookies, file)

print("Cookies saved successfully")

driver.quit()