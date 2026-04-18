

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.devtools.v143.dom import scroll_into_view_if_needed
from selenium.webdriver.support.expected_conditions import presence_of_element_located
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

service_ = Service("C:/Selenium/driver/chromedriver.exe/chromedriver.exe")
driver = webdriver.Chrome(service = service_)
driver.get("https://www.amazon.in/")
driver.maximize_window()
wait = WebDriverWait(driver,10)
element =wait.until(EC.presence_of_element_located((By.XPATH,"//div[normalize-space()='Make Money with Us']")))
driver.execute_script("arguments[0].scrollIntoView();",element)
