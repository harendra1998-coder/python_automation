from  selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

service_ = Service("C:/Selenium/driver/chromedriver.exe/chromedriver.exe")
driver = webdriver.Chrome(service = service_)
driver.get("https://www.amazon.in/")
driver.maximize_window()
driver.implicitly_wait(10)  # waits 10 seconds
#
# wait = WebDriverWait(driver, 10)
#
# # Step 1: Search for product
# search = wait.until(EC.visibility_of_element_located((By.ID, "twotabsearchtextbox")))
# search.send_keys("iphone")
# driver.find_element(By.XPATH,"//input[@id='nav-search-submit-button']").click()
#
# wait = WebDriverWait(driver,10)
# element = driver.find_element(By.XPATH,"//span[@id='a-autoid-0-announce']")
# dropdown = wait.until(EC.element_to_be_clickable(element))
# dropdown.click()
#
#
# driver.find_element(By.XPATH,"//a[@id='s-result-sort-select_2']").click()
# wait = WebDriverWait(driver,10)
# scr_element = wait.until(EC.visibility_of_element_located((By.XPATH,"//h2[normalize-space()='Need help?']")))
# driver.execute_script("arguments[0].scrollIntoView();",scr_element)


################# mouseover #################
action = ActionChains(driver)
element = driver.find_element(By.XPATH,"//a[@id='nav-hamburger-menu']")
element2 = driver.find_element(By.XPATH,"//a[normalize-space()='MX Player']")
element3 = driver.find_element(By.XPATH,"//a[contains(@id,'nav-hamburger-menu')]")
action.move_to_element(element).perform()
action.context_click(element2).perform()
driver.implicitly_wait(10)  # waits 10 seconds
action.move_to_element(element3).click().perform()
# driver.find_element(By.XPATH,"//div[normalize-space()='Mobiles, Computers']")
# driver.find_element(By.XPATH,"//a[normalize-space()='All Mobile Phones']")