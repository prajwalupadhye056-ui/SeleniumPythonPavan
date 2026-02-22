from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()
driver.implicitly_wait(10) #seconds
driver.get("https://www.google.com")
driver.maximize_window()

searchbox=driver.find_element(By.NAME,"q")
searchbox.send_keys("Selenium")
searchbox.submit()

#time.sleep(20)

driver.find_element(By.XPATH, "//h3[normalize-space()='Selenium']").click()
driver.quit()


