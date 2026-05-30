from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://testautomationpractice.blogspot.com/ ")

options = driver.find_elements(By.XPATH,"//select[@id='animals']/option")

original_list = []

for option in options:
    original_list.append(option.text)

sorted_list = original_list.copy()
sorted_list.sort()

if original_list == sorted_list:
    print("Dropdown is sorted")
else:
    print("Dropdown is not sorted")

