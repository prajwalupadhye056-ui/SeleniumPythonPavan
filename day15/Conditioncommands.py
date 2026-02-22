from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://demo.nopcommerce.com/register")
driver.maximize_window()

#is_displayed() method is_enabled() method
searchbox=driver.find_element(By.XPATH, "//input[@id='small-searchterms']")
print("Display status :",searchbox.is_displayed())
print("Enable status :",searchbox.is_enabled())

#is_selected() method-for radio button and check box
rd_male=driver.find_element(By.XPATH, "//input[@id='gender-male']")
rd_female=driver.find_element(By.XPATH, "//input[@id='gender-female']")

print("default radio button status....")
print(rd_male.is_selected()) #False
print(rd_female.is_selected()) #False

rd_male.click() #select male radio button
print("After selecting male radio button....")
print(rd_male.is_selected()) #True
print(rd_female.is_selected()) #False

rd_female.click() #select male radio button
print("After selecting female radio button....")
print(rd_male.is_selected()) #False
print(rd_female.is_selected()) #True

driver.quit()
