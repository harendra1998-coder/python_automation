
from  selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

service_ = Service("C:/Selenium/driver/chromedriver.exe/chromedriver.exe")
driver = webdriver.Chrome(service = service_)
# driver.get("https://www.amazon.in")
driver.get("https://jqueryui.com/datepicker/")
driver.maximize_window()
frame1 = driver.find_element(By.XPATH,"//iframe[@class='demo-frame']")
driver.switch_to.frame(frame1)

year = "2027"
month = "April"
date =  "15"
driver.find_element(By.XPATH,"//input[@id='datepicker']").click()

while True:
     ex_month = driver.find_element(By.XPATH,"//span[@class ='ui-datepicker-month']").text
     ex_year = driver.find_element(By.XPATH,"//span[@class ='ui-datepicker-year']").text

     if year == ex_year and month == ex_month:
         break
     else:
         driver.find_element(By.XPATH,"//*[@id='ui-datepicker-div']/div/a[2]/span").click()


######## incase we want to go past date and month we should take previous button like next button  ####

all_dates =driver.find_elements(By.XPATH,"//table[@class='ui-datepicker-calendar']/tbody/tr/td/a")
for ex_date in all_dates:

    if date==ex_date:
        ex_date.click()
        break


######## without loop this expath only for date ### dayanamic xpath
driver.find_element(By.XPATH, f"//a[text()='{date}']").click()






