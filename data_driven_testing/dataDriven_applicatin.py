
from  selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from data_driven_testing import XLUtils

service_ = Service("C:/Selenium/driver/chromedriver.exe/chromedriver.exe")
driver = webdriver.Chrome(service = service_)
driver.get("https://www.moneycontrol.com/fixed-income/calculator/state-bank-of-india-sbi/fixed-deposit-calculator-SBI-BSB001.html?classic=true")
driver.maximize_window()

file = "C:\\Users\\prasu\\PycharmProjects\\PythonProject2\\data_driven_testing.xlsx"

############ reading data from excl ###############

rows = XLUtils.get_rowcount(file,"Sheet1")

for r in range(2,rows+1):
    princ = XLUtils.read_exl(file,"Sheet1",r,1)
    roi = XLUtils.read_exl(file,"Sheet1",r,2)
    per1 = XLUtils.read_exl(file,"Sheet1",r,3)
    perd2 = XLUtils.read_exl(file,"Sheet1",r,4)
    fre = XLUtils.read_exl(file,"Sheet1",r,5)
    expect_maturty_value = XLUtils.read_exl(file,"Sheet1",r,6)

##### passing data to the  application  ########

    driver.find_element(By.XPATH,"//input[@id='principal']").send_keys("princ")
    driver.find_element(By.XPATH,"//input[@id='interest']").send_keys("roi")
    driver.find_element(By.XPATH,"//input[@id='tenure']").send_keys("per1")


    dropdown = Select(driver.find_element(By.XPATH,"//select[@id='tenurePeriod']"))
    dropdown.select_by_visible_text(perd2)

    dropdown2 = Select(driver.find_element(By.XPATH,"//select[@id='frequency']"))
    dropdown2.select_by_visible_text("fre")

    driver.find_element(By.XPATH,"//img[@src='https://images.moneycontrol.com/images/mf_revamp/btn_calcutate.gif']").click()







    actul_maturty_value = driver.find_element(By.XPATH,"//span[@id ='resp_matval']//strong")


    if float(expect_maturty_value) == float(actul_maturty_value):
        XLUtils.write_exl(file,sheetname,row_num=r,column_num=)

