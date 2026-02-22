from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://money.rediff.com/gainers/bse/daily/groupa")
driver.maximize_window()


#self
# text_msg=driver.find_element(By.XPATH,"//a[contains(text()='India Tourism De')]/self::a").text
# print(text_msg) #India Tourism De

#parent
# text_msg=driver.find_element(By.XPATH,"//a[contains(text()='India Tourism De')]/parent::td").text
# print(text_msg) #India Tourism De

#child
# childs=driver.find_elements(By.XPATH,"//a[contains(text()='India Tourism De')]/ancestor::tr/child::td")
# print(len(childs))  #5

#ancestor
# text_msg=driver.find_element(By.XPATH,"//a[contains(text()='India Tourism De')]/ancestor::tr").text
# print(text_msg) #India Tourism De A 264.60  283.50 +7.14

#Descendant
# descendants=driver.find_elements(By.XPATH,"//a[contains(text()='India Tourism De')]/ancestor::tr/descendant::*")
# print("Number of descendant nodes:",len(descendants)) #7

#Following
# followings=driver.find_elements(By.XPATH,"//a[contains(text()='India Tourism De')]/ancestor::tr/following::*")
#
# print("Number of following nodes:",len(followings)) # 719

#Following-sibling
# followingsiblings=driver.find_elements(By.XPATH,"//a[contains(text()='India Tourism De')]/ancestor::tr/following-sibling::tr")
# print("Number of following sibling nodes:",len(followingsiblings)) # 72

#preceding
precedings=driver.find_elements(By.XPATH,"//a[contains(text()='India Tourism De')]/ancestor::tr/preceding::tr")
print("Number of preceding nodes:",len(precedings)) # 251

#preceding-sibling
precedingsiblings=driver.find_elements(By.XPATH,"//a[contains(text()='India Tourism De')]/ancestor::tr/preceding-sibling::tr")
print("Number of preceding sibling nodes:",len(precedingsiblings)) # 11

