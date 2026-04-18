
from  selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service_ = Service("C:/Selenium/driver/chromedriver.exe/chromedriver.exe")
driver = webdriver.Chrome(service = service_)
# driver.get("https://www.flipkart.com")
driver.get("https://demo.nopcommerce.com/register")
driver.maximize_window()


'''        Find_element()  '''


### locate single web element  #####

element =  driver.find_element(By.XPATH,"//input[@id = 'small-searchterms']")
element.send_keys('apple_book_pro')

### locate multiple webelements  #####

element = driver.find_element(By.XPATH,"//footer[@class = 'footer']//a")
print(element.text)

element = driver.find_element(By.XPATH,"(//footer[@class = 'footer']//a)[5]")
print(element.text)

element = driver.find_element(By.XPATH,"(//footer[@class = 'footer']//a)[13]")
print(element.text)

elements = driver.find_elements(By.XPATH,"//footer[@class = 'footer']//a")
for ele in elements:
    print(ele.text)


###### element not available in page (no such element Exception)  #######

element = driver.find_element(By.LINK_TEXT,"log on")
element.click()


'''    Find_elements()      '''


#####  locate find_elements return webelements

elements = driver.find_elements(By.XPATH,"//input[@id = 'small-searchterms']")
print(len(elements))
# print(elements[0].send_keys("bikes"))
print(elements[0].send_keys("mobiles"))
