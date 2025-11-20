import time

# ## Eg1
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://demowebshop.tricentis.com/')
# time.sleep(2)
#
# footer_elements = driver.find_elements('xpath', '//div[@class="footer-menu-wrapper"]//a')
# # print(footer_elements)      ## list of web-elements         ## [wb1, wb2, wb3, wb4, wb5, wb6, wb7,...wb22]
#
# for ele in footer_elements:
#     print(ele.text)
#
# ##############################################################################################################
#
# ## Eg2
#
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://demowebshop.tricentis.com/')
# time.sleep(2)
#
# categories = driver.find_elements('xpath', '//div[@class="block block-category-navigation"]//a')
# print(categories)       ## list of web-elements         ## [wb1, wb2, wb3, wb4, wb5, wb6, wb7]
#
# for ele in categories:
#     print(ele.text)

##############################################################################################################

# ## Eg3
#
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.myntra.com/')
# time.sleep(2)
#
# popular_searches = driver.find_elements('xpath', '//div[@class="desktop-pSearchlinks"]//a')
# # print(popular_searches)         ## list of web-elements         ## [wb1, wb2, wb3, wb4, wb5, wb6,...wb47]
#
# for ele in popular_searches:
#     print(ele.text)


##############################################################################################################

## Eg4

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.get('https://www.python.org/')
time.sleep(2)

'''
all links --> href --> anchor tags
'''

all_links = driver.find_elements('tag name', 'a')
# print(all_links)       ## list of web-elements      ## [a1, a2, a3, a4, a5,...]

for link in all_links:
    print(link.get_attribute('href'))

##############################################################################################################

## Eg5

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.get(r'C:\Users\Ramya\PycharmProjects\Sel-E19-7PM-Aug28-2025\files\demo.html')
time.sleep(2)

all_textboxes = driver.find_elements('xpath', '//input[@name="fname"]')
print(all_textboxes)            ## list of web-elements         ## [tb1, tb2, tb3, tb4, tb5, tb6, tb7, tb8, tb9]

data_list = ['GOT', 'tmkoc', 'RRR', 'Money heist', 'Biggboss', 'Wednesday', 'Vampire  diaries', 'Court', 'KGF']

index = 0
for textbox in all_textboxes:
    textbox.send_keys(data_list[index])
    index += 1



















