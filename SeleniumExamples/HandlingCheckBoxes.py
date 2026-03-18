from selenium import  webdriver
from selenium.webdriver.common.by import By

driver= webdriver.Chrome()
driver.implicitly_wait(20)
driver.get('http://www.tizag.com/htmlT/htmlcheckboxes.php')
driver.maximize_window()

driver.find_element(By.XPATH,'//div[4]/input[1]').click()
driver.find_element(By.XPATH,'//div[4]/input[2]').click()
driver.find_element(By.XPATH,'//div[4]/input[3]').click()
driver.find_element(By.XPATH,'/html/body/table[3]/tbody/tr[1]/td[2]/table/tbody/tr/td/div[4]/input[4]').click()

input()
driver.quit()