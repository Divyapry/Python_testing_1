import time
from selenium import webdriver
driver = webdriver.Chrome()
#this checks chrome version first and then downloads chrome driver service , which helps to
#invoke/triger commands on chrome browser
#due to some strict comapny policies sometimes these driver services cant be downloaded.
#when older version of chrome driver exists , then we see error also.
#instead we can do it manually also , as in manually downloaed driver class.
#take version of chrome - Version 140.0.7339.80
#then download manually
# service_obj = Service("path of the driver")
# webdriver.Chrome(service_obj)

driver.get("https://rahulshettyacademy.com")




time.sleep(200)