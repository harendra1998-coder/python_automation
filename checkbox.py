
from  selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service_ = Service("C:/Selenium/driver/chromedriver.exe/chromedriver.exe")
driver = webdriver.Chrome(service = service_)
# driver.get("https://www.flipkart.com")
driver.get("https://itera-qa.azurewebsites.net/home/automation")
driver.maximize_window()

######### select one special checkbox #############
# driver.find_element(By.XPATH,"//input[@id = 'monday']").click()


########## selct all checkbox ###########
checkboxes = driver.find_element(By.XPATH,"//input[@type='checkbox' and contains(@id,'day')]")
print(len(checkboxes))


######## Approch 1 #########
for i in range(checkboxes):
    checkboxes(i).click()

#########  Approch 2 ##############
for checkbox in checkboxes:
    checkbox.click()

########## select multiple checkboxes ##########
for checkbox in checkboxes:
     weekname = checkbox.get_attribute('id')
     if weekname =="monday" or weekname == "friday":
         checkbox.click()

######### select last 2 checkboxes #############

for i in range(len(checkboxes)-2,len(checkboxes)):  ####range(5,7)
    checkboxes[i].click()


############ select first 2 checkboxes #######

for i in range(len(checkboxes)):
    if i < 2:
        checkboxes[i].click()

############## clear the all checkboxes #######

for i in checkboxes:
    if i.is_selected():
       i.click()