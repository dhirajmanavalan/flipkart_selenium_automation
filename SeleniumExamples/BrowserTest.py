from selenium import webdriver

driver = webdriver.Edge()
driver.get("http://way2automation.com")
driver.maximize_window()
title = driver.title
print(title)

assert 'Selenium' in title



input()
driver.quit()