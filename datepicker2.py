
from  selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

service_ = Service("C:/Selenium/driver/chromedriver.exe/chromedriver.exe")
driver = webdriver.Chrome(service = service_)
driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
driver.maximize_window()
driver.find_element(By.XPATH,"//input[@id = 'dob']").click()
dropdown = Select(driver.find_element(By.XPATH,"//select[@class ='ui-datepicker-month']"))
dropdown.select_by_visible_text("Aug")
dropdown = Select(driver.find_element(By.XPATH,"//select[@class ='ui-datepicker-year']"))
dropdown.select_by_visible_text("1998")
date = driver.find_elements(By.XPATH,"//table[@class='ui-datepicker-calendar']/tbody/tr/td/a")
for dt in date:
    if dt.text =="12":
        dt.click()
        break