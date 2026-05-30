from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

driver.maximize_window()

time.sleep(3)

# Login
driver.find_element(By.NAME, "username").send_keys("Admin")
driver.find_element(By.NAME, "password").send_keys("admin123")
driver.find_element(By.XPATH, "//button[@type='submit']").click()

time.sleep(3)

# Click PIM
driver.find_element(By.XPATH, "//span[text()='PIM']").click()

time.sleep(3)

# Open Employement Status dropdown
driver.find_element(
    By.XPATH,
    "(//div[contains(@class,'oxd-select-text')])[2]"
).click()

time.sleep(2)

# Get all Employeement Titles
job_titles = driver.find_elements(
    By.XPATH,
    "//div[@role='listbox']//span"
)

print("Job Titles:")

for job in job_titles:
    print(job.text)

driver.quit()