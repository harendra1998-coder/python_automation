# from selenium import webdriver
# driver = webdriver.Chrome("C:/Selenium/driver/chromedriver.exe")
# driver.get("https://opensource-demo.orangehrmlive.com/")

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service = Service("C:/Selenium/driver/chromedriver.exe/chromedriver.exe")
driver = webdriver.Chrome(service = service)
# driver.manage().Window().maximize()
# driver.get("https://www.flipkart.com")
driver.get("https://opensource-demo.orangehrmlive.com/")
# driver.Time.sleep(20)
driver.find_element(By.XPATH,"//input[@name='username']").sendkeys("Admin")
driver.find_element(By.XPATH,"//input[@name='password']").sendkeys("admin123")
driver.find_element(By.XPATH,"//button[text()='login']").click()
act_title = driver.title
exp_title = "OrangeHRM"
if act_title == exp_title:
    print("login page testcase passed")
else:
    print("failed")
driver.close()
print(driver.title)
print(driver.current_url)
driver.quit()