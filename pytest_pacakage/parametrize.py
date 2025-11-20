# import pytest
#
# @pytest.mark.parametrize("a,b",[(10,20)])
# def  test_login(a,b):
#     print(a+b)
#
#
# @pytest.mark.parametrize("a,b", [(10, 20),(30,90),(20,70)])
# def test_login(a, b):
#     print(a + b)
#
#
# @pytest.mark.parametrize("a,b", [(10, 20,90)])
# def test_login(a, b):
#     print(a + b)
from time import sleep

# import pytest
# import time
# from selenium import webdriver
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
#
# @pytest.mark.parametrize("un,pwd",[
#     ['admin','admin123'],
#     ['swathi','swathi@123'],
#     ['kondapalli','komdapalli123'],
#     ['chaithra','chaitra@123'],
#     ['mounika1432@gmail.com','mounika@1234']
# ])
#
# def test_demo(un,pwd):
#     driver=webdriver.Chrome(opts)
#     driver.get("https://demowebshop.tricentis.com/")
#     driver.maximize_window()
#     sleep(3)
#     driver.find_element("xpath","//a[text()='Log in']").click()
#     sleep(3)
#     driver.find_element("id","Email").send_keys(un)
#     sleep(2)
#     driver.find_element("id","Password").send_keys(pwd)
#     sleep(2)
#     driver.find_element("xpath","//input[@value='Log in']").click()
#
#     logout_btn=driver.find_element("xpath","//a[text()='Logout']")
#     if logout_btn.is_displayed():
#         print(driver.title)
#         logout_btn.click()
#     else:
#         print(driver.title)
#     driver.close()



from time import sleep

import pytest
import time
from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)

driver=webdriver.Chrome(opts)
driver.get("https://www.redbus.in/")
driver.maximize_window()
sleep(3)

driver.find_element('xpath',"//div[text()='From']").send_keys("bangalore")
