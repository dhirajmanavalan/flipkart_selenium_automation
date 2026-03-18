from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get('https://www.makemytrip.com/')
driver.maximize_window()
# driver.find_element(By.XPATH,"//a['@href='https://www.makemytrip.com/flights/']").click()


input()
driver.quit()