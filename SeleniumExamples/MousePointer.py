from idlelib.mainmenu import menudefs

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver= webdriver.Chrome()
driver.get('https://www.way2automation.com/')
driver.maximize_window()
driver.implicitly_wait(5)

menu = driver.find_element(By.XPATH,'//*[@id="menu-item-27617"]/a')
actions = ActionChains(driver)
actions.move_to_element(menu).perform()
driver.find_element(By.XPATH,'//*[@id="menu-item-27618"]/a/span[2]').click()

input()
driver.quit()