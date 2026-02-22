from selenium import webdriver


driver=webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/")
print(driver.title)
print(driver.current_url)
print(driver.page_source)
driver.quit()