# Find element in dropdown
from ctypes.wintypes import tagRECT

# from selenium import  webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.select import Select
#
# driver = webdriver.Chrome()
# driver.implicitly_wait(20)
#
# driver.get('https://wikipedia.org')
# dropdown = driver.find_element(By.ID,'searchLanguage')
# select = Select(dropdown)
# select.select_by_value('ta')
#
# input()
# driver.quit()




# =======================================================================


# Find elements

# from selenium import  webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.select import Select
#
# driver = webdriver.Chrome()
# driver.get('https://wikipedia.org')
# dropdown = driver.find_element(By.ID,'searchLanguage')
#
# select = Select(dropdown)
# select.select_by_value('ta')
#
# options = driver.find_elements(By.TAG_NAME,'option')
#
# for option in options:
#     print('Languages are : ', option.text , ' lang is : ', option.get_attribute('lang'))
#
# print('Total languages are: ', len(options))
#
# input()
# driver.quit()

# =======================================================================================================

# from selenium import  webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.select import Select
#
# driver = webdriver.Chrome()
# driver.get('https://wikipedia.org')
#
# options = driver.find_elements(By.TAG_NAME,'a')
#
# for option in options:
#     print('Link tag names are: ', option.text, ' url is : ' , option.get_attribute('href'))
#
# print(len(options))
#
# input()
# driver.quit()

# # ========================================================================================================
# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# driver = webdriver.Chrome()
# driver.get('https://wikipedia.org')
# block = driver.find_element(By.XPATH,'//*[@id="www-wikipedia-org"]/footer/nav')
# tag = block.find_elements(By.TAG_NAME,'a')
#
# for block in tag:
#     print('the names are: ', block.text , " links are ", block.get_attribute('href'))
#
# print(len(tag))

# # ========================================================================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Chrome()
driver.implicitly_wait(10)

driver.get('https://wikipedia.org')
driver.maximize_window()

driver.find_element(By.ID,'js-lang-list-button').click()


wait = WebDriverWait(driver,10)
e = wait.until(EC.element_to_be_clickable((By.XPATH,'//*[@id="js-lang-lists"]/div[6]/a')))
e.click()

# driver.find_element(By.ID,'vector-page-titlebar-toc-checkbox').click()


blocks = driver.find_element(By.XPATH,'//*[@id="mw-content-text"]/div[1]/div[2]')
# blocks = driver.find_element(By.XPATH,'//*[@id="mw-panel-toc-list"]')
links = blocks.find_elements(By.TAG_NAME,'a')

# for link in links:
#     print('Names are: ', link.text , '//Links are: ', link.get_attribute('href'))

print(blocks.find_element(By.TAG_NAME,'a'.__getitem__(0)).text)
print(len(links))
input()
driver.quit()
