# from xml.dom.xmlbuilder import DOMBuilder

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

browser = webdriver.Chrome()
browser.get("https://demoqa.com/automation-practice-form")
browser.maximize_window()

browser.find_element(By.XPATH,"(//input[@id='firstName'])[1]").send_keys("Dhiraj")
browser.find_element(By.XPATH,"(//input[@id='lastName'])[1]").send_keys("kumar")
browser.find_element(By.XPATH,"(//input[@id='userEmail'])[1]").send_keys('dhirajkumar.ad21@bitsathy.ac.in')

browser.find_element(By.XPATH,"(//input[@id='gender-radio-1'])[1]").click()
browser.find_element(By.XPATH,"(//input[@id='userNumber'])[1]").send_keys('8489403967')

dob = browser.find_element(By.ID,"dateOfBirthInput")
dob.send_keys(Keys.CONTROL+"a")
dob.send_keys(Keys.DELETE)
dob.send_keys("02 Sep 2003")
dob.send_keys(Keys.ENTER)

# browser.find_element(By.XPATH,"(//input[@id='dateOfBirthInput'])[1]").send_keys("02 SEP 2003")

# browser.find_element(By.XPATH,"(//div[@class='subjects-auto-complete__input-container css-19bb58m'])[1]").send_keys("Physics")

browser.find_element(By.XPATH,"(//input[@id='hobbies-checkbox-3'])[1]").click()

browser.find_element(By.ID,"uploadPicture").send_keys("C:\\Users\dhira\Pictures\\Bloom.jpg")

browser.find_element(By.XPATH,"(//textarea[@id='currentAddress'])[1]").send_keys("Tirupathur")

browser.find_element(By.ID,"react-select-3-input").send_keys("NCR")
browser.find_element(By.ID,"react-select-3-input").send_keys(Keys.ENTER)

browser.find_element(By.ID,"react-select-3-input").send_keys("NCR")
browser.find_element(By.ID,"react-select-3-input").send_keys(Keys.ENTER)

browser.find_element(By.ID,"react-select-4-input").send_keys("Delhi")
browser.find_element(By.ID,"react-select-4-input").send_keys(Keys.ENTER)

browser.find_element(By.XPATH,"//button[@id='submit']").click()


input()
browser.quit()