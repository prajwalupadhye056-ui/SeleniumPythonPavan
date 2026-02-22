#Test 1:
# 1] Open the browser(Chrome/firefox/edge)
# 2]Open URL (https://opensource-demo.orangehrmlive.com/ )
# 3]Provide Email(Admin)
# 4]Provide password(admin123)
# 5]Click on Login
# 6] Capture the title of this home page(actual title)
# 7]Verify title of the page : OrangeHRM (Expected)
#  8]Close browser

from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

driver=webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/")

WebDriverWait(driver, timeout=10).until(EC.visibility_of_element_located((By.XPATH, "//input[@name='username']")))
username = driver.find_element(By.XPATH, "//input[@name='username']")
username.send_keys("Admin")

WebDriverWait(driver, timeout=10).until(EC.visibility_of_element_located((By.XPATH, "//input[@name='password']")))
password = driver.find_element(By.XPATH, "//input[@name='password']")
password.send_keys("admin123")

WebDriverWait(driver, timeout=10).until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']")))
submit_button = driver.find_element(By.XPATH, "//button[@type='submit']")
submit_button.click()

act_title=driver.title
exp_title="OrangeHRM"

if act_title==exp_title:
    print("Login test passed")
else:
    print("Login test failed")

time.sleep(5)
driver.close()
