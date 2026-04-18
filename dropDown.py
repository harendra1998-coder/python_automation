
from  selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
#
# service_ = Service("C:/Selenium/driver/chromedriver.exe/chromedriver.exe")
# driver = webdriver.Chrome(service = service_)
# # driver.get("https://www.amazon.in")
# driver.get("https://demoqa.com/select-menu")
# driver.maximize_window()
# colors =driver.find_element(By.XPATH,"//select[@id='oldSelectMenu']")
# select=Select(colors)
# select.select_by_visible_text("Green")
# select.select_by_index(6)
# select.select_by_value(value='10')
#
# ##################################################################################################
# service_ = Service("C:/Selenium/driver/chromedriver.exe/chromedriver.exe")
# driver = webdriver.Chrome(service = service_)
# # driver.get("https://www.amazon.in")
# driver.get("https://www.openchart.com/index.php?route=account/register")
# driver.maximize_window()
# ######### using select method ######### Select() ####
# country = driver.find_element(By.XPATH,"//select[@id = 'input-country']")
# dropdown_country = Select(country)
# dropdown_country.select_by_value("4")
# dropdown_country.select_by_index(6)
# dropdown_country.deselect_by_visible_text("india")
#
# ######### capture all options and print them ########
#
# all_options = Select(driver.find_element(By.XPATH,"//select[@id = 'input-country']")).options
# print(len(all_options))
#
# for opt in all_options:
#    print(opt.text)
#
# ######## using dropdown without inbuilt methods #########
#
# for options in all_options:
#     if options.text=="india":
#         options.click()
#         break
#
#



########## bootsramp dropdown #########


service_ = Service("C:/Selenium/driver/chromedriver.exe/chromedriver.exe")
driver = webdriver.Chrome(service = service_)
driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
driver.maximize_window()

country = driver.find_elements(By.XPATH,"//select[@id='billing_country']/option")

for cnty in country:
   if cnty.text == "india":
    cnty.click()
    break