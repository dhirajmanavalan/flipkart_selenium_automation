# import time
#
# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# driver = webdriver.Chrome()
# driver.implicitly_wait(20)
#
# driver.get('https://amazon.in')
# driver.maximize_window()
# driver.find_element(By.ID,"nav-link-accountList").click()
# driver.find_element(By.ID,"ap_email_login").send_keys("kumardhiraj7720@gmail.com")
# driver.find_element(By.XPATH,"//*[@id='continue']/span/input").click()
# driver.find_element(By.ID,"ap_password").send_keys("Dhiraj@1234")
# driver.find_element(By.ID,"signInSubmit").click()
# error_msg=driver.find_element(By.XPATH,"//*[@id='auth-error-message-box']/div").text
#
# print(error_msg)
#
#
#
#
# input()
# driver.quit()
# ==============================================================================================
#Implicit

# from selenium import  webdriver
# from selenium.webdriver.common.by import By
#
# driver = webdriver.Chrome()
#
# driver.implicitly_wait(20)
# driver.get('https://www.amazon.in/')
# driver.maximize_window()
# driver.find_element(By.ID,'nav-link-accountList').click()
# driver.find_element(By.ID,'ap_email_login').send_keys('kumardhiraj7720@gmail.com')
# driver.find_element(By.XPATH,'//*[@id="continue"]/span/input').click()
# driver.find_element(By.ID,'ap_password').send_keys('Dhiraj@321')
# driver.find_element(By.ID,'signInSubmit').click()
#
# input()
# driver.quit()

# ==================================================================================================
# Explicit
from selenium import  webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import  expected_conditions as EC


driver = webdriver.Chrome()
driver.implicitly_wait(20)
driver.get('https://www.amazon.in/')
driver.maximize_window()

wait = WebDriverWait(driver,10)
element = wait.until(EC.element_to_be_clickable((By.ID,'nav-link-accountList')))
element.click()

driver.find_element(By.ID,'ap_email_login').send_keys('kumardhiraj7720@gmail.com')
driver.find_element(By.XPATH,'//*[@id="continue"]/span/input').click()
driver.find_element(By.ID,'ap_password').send_keys('Dhiraj@321')
driver.find_element(By.ID,'signInSubmit').click()

input()
driver.quit()






























