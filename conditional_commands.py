'''
is_diplayed()
is_enabled()
is_selected()
'''
from idlelib.undo import CommandSequence

from  selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service_ = Service("C:/Selenium/driver/chromedriver.exe/chromedriver.exe")
driver = webdriver.Chrome(service = service_)
# driver.get("https://www.flipkart.com")
driver.get("https://demo.nopcommerce.com/register")
driver.maximize_window()
search = driver.find_element(By.XPATH,"//input[@id = 'small-searchterms']")
print("search option displayed:",search.is_displayed())   #### is_displayed()
print("enabled:",search.is_enabled())                     ####  is_enabled()



radio_button_male = driver.find_element(By.XPATH,"//input[@id = 'gender-male']")
radio_button_female = driver.find_element(By.XPATH,"//input[@id = 'gender-male']")
print(radio_button_male.is_selected())                          ####  is_selected()
print(radio_button_female.is_selected())


radio_button_male.click()
print("after redio  button selected")
print(radio_button_male.is_selected())

###########################################################################################################################################################
'''
Browser Commands

close()     ### close the present window
quit()      ### close the complete browser

'''

driver.find_element(By.XPATH,"//a[text() = 'Electronics']").click()
driver.close()
driver.quit()

##############################################################################################################################
'''
Navigation commands

backward()
forward()
refresh()

'''
driver.backward()     #### means present page navigate to before page
driver.forward()      #### means present page to navigate to after page
