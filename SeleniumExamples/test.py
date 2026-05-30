import sys
from selenium import webdriver

browser = sys.argv[1].lower()

if browser == "chrome":
    driver = webdriver.Chrome()

elif browser == "firefox":
    driver = webdriver.Firefox()

elif browser == "edge":
    driver = webdriver.Edge()

else:
    print("Invalid Browser")
    exit()

driver.get("https://www.google.com")

print("Title:", driver.title)

driver.quit()