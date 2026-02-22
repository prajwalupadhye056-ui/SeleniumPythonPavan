import time
from selenium.webdriver.support import expected_conditions as EC

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

driver=webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/")
driver.maximize_window()


wait = WebDriverWait(driver, 30)

# Wait until link is clickable, then click
orangehrm_link = wait.until(
    EC.element_to_be_clickable((By.LINK_TEXT, "OrangeHRM, Inc")))

orangehrm_link.click()


#driver.close()
driver.quit()
