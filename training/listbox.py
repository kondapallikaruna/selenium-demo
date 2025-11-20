# import time
# from selenium import webdriver
# from selenium.webdriver.support.select import Select

# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver= webdriver.Chrome(opts)
# driver.maximize_window()
# #
# driver.get(r'C:\Users\Karun\PycharmProjects\selenium_training\ramya_notes\demo.html')
# time.sleep(2)
#
# singleselect_listbox = driver.find_element('xpath','//select[@id="standard_cars"]')
# select_obj= Select(singleselect_listbox)

# select_obj.select_by_index(5)
# time.sleep(2)
# select_obj.select_by_index(8)
# time.sleep(2)

# select_obj.select_by_value("bmw")
# time.sleep(2)
# select_obj.select_by_value("hda")
# time.sleep(2)

# select_obj.select_by_visible_text('BMW')
# time.sleep(3)
#
# select_obj.select_by_visible_text('Nissan')
# time.sleep(3)

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# #
# opts.add_argument('--disable-notifications')
# driver=webdriver.Chrome(options=opts)
# driver.maximize_window()
#
# driver.get('https://www.irctc.co.in/nget/train-search')
# time.sleep(2)
# driver.find_element('xpath','(//button[@type="submit"])[1]').click()
# # #
# driver.find_element("xpath",'(//div[@role="button"])[1]').click()
# time.sleep(3)
#
# # driver.find_element("xpath",'(//span[text()="AC 2 Tier (2A)"]').click()
# #
# # time.sleep(3)
# driver.find_element("xpath",'(//div[@role="button"])[2]').click()
# time.sleep(3)
#
# driver.find_element("xpath",'(//span[text()="TATKAL"])').click()
#
#


'''
single select listbox
Eg2.    Selecting the date from https://www.facebook.com/r.php?entry_point=login
'''
import time
from selenium import webdriver
from selenium.webdriver.support.select import Select

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.get('https://www.facebook.com/r.php?entry_point=login')
time.sleep(2)

date_listbox = driver.find_element('xpath', '//select[@id="day"]')
month_listbox = driver.find_element('xpath', '//select[@aria-label="Month"]')
year_listbox = driver.find_element('xpath', '//select[@aria-label="Year"]')


select_obj = Select(date_listbox)
select_obj1 = Select(month_listbox)
select_obj2 = Select(year_listbox)

##------------------------------------------------------------------------------------
#
# ## select_by_index
select_obj.select_by_index(10)
time.sleep(2)
# select_obj.select_by_index(15)
# time.sleep(2)
# select_obj.select_by_index(3)
# time.sleep(2)

#
# ## select_by_value
# select_obj.select_by_value('4')
# time.sleep(2)
# select_obj.select_by_value('10')
# time.sleep(2)
# select_obj.select_by_value('12')
# time.sleep(2)
# select_obj.select_by_value('14')
# time.sleep(2)
# select_obj.select_by_value('26')
# time.sleep(2)
# select_obj.select_by_value('15')

# #------------------------------------------------------------------------------------
#
# ## select_by_visible_text
#
# select_obj.select_by_visible_text('16')
# time.sleep(2)
# select_obj.select_by_visible_text('24')
# time.sleep(2)
# select_obj.select_by_visible_text('31')
# time.sleep(2)
# select_obj.select_by_visible_text('9')

# for month

select_obj1.select_by_index(10)
# for year
select_obj2.select_by_index(20)


#
# ########################################################################################################
#
# '''
# wap to select all the elements of the dropdown one by one
# '''

# from selenium import webdriver
# from selenium.webdriver.support.select import Select
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get(r'C:\Users\Karun\PycharmProjects\selenium_training\ramya_notes\demo.html')
# time.sleep(2)
#
# singleselect_listbox = driver.find_element('xpath', '//select[@id="standard_cars"]')
# select_obj = Select(singleselect_listbox)
#
# all_cars = driver.find_elements('xpath', '//select[@id="standard_cars"]/option')
# print(all_cars)

## select_by_index
# for i in range(0, len(all_cars)):
#     select_obj.select_by_index(i)
#     time.sleep(1)

#
# ## select_by_value
# for car in all_cars:
#     value = car.get_attribute('value')
#     select_obj.select_by_value(value)
#     time.sleep(0.75)

#
# ## select_by_visible_text
# for car in all_cars:
#     visible_text = car.text
#     select_obj.select_by_visible_text(visible_text)
#     time.sleep(1)
#




