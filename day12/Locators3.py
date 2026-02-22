import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.facebook.com")
driver.maximize_window() #maximize the browser window

#tag and id
# driver.find_element(By.CSS_SELECTOR,"input#email").send_keys("abc")
# driver.find_element(By.CSS_SELECTOR,"#email").send_keys("abc")

#tag and class
# driver.find_element(By.CSS_SELECTOR,"input.inputtext").send_keys("abc@gmail.com")
# driver.find_element(By.CSS_SELECTOR,".inputtext").send_keys("abc@gmail.com")


#tag and attribute
#
# driver.find_element(By.CSS_SELECTOR,"input[data-testid=royal-email]").send_keys("abc@gmail.com")
# driver.find_element(By.CSS_SELECTOR,"[data-testid=royal-email]").send_keys("abc@gmail.com")

#tag, class and attribute
driver.find_element(By.CSS_SELECTOR,'input.inputtext[data-testid="royal-pass"]').send_keys("xyz")