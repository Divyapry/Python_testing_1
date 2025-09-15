import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver=webdriver.Chrome()
driver.get("http://www.rahulshettyacademy.com/angularpractice/")

#ID,Xpath,name
driver.find_element(By.NAME,"email").send_keys("contact@rahulshettyacademy.com")
driver.find_element(By.ID,"exampleInputPassword1").send_keys("123456")
driver.find_element(By.ID,"exampleCheck1").click()
driver.find_element(By.CSS_SELECTOR,"input[name = 'name']").send_keys("Rahul")
driver.find_element(By.XPATH,"//input[@type='submit']").click()
driver.find_element(By.CSS_SELECTOR,"#inlineRadio1").click()

#handling static dropdown- first we need to get the tag or id of the element and use
#select -> this class stores the options and helps to select by index or visible text

dropdrown= Select(driver.find_element(By.ID,"exampleFormControlSelect1"))
dropdrown.select_by_visible_text("Female")
dropdrown.select_by_index(0)


message = driver.find_element(By.CLASS_NAME,"alert-success").text
print(message)
assert "Success" in message

driver.find_element(By.XPATH,"(//input[@type='text'])[3]").send_keys("hello again")





time.sleep(1000)