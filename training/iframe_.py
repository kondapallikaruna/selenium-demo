import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)
driver.maximize_window()

driver.get('https://www.linkedin.com')
time.sleep(2)

f2=driver.find_element('xpath', '//iframe[@name="microsoft_signin_iframe_1"]')
driver.switch_to.frame(f2)
time.sleep(2)

driver.find_element('xpath', '//div[@role="button"]').click()




note::::
https://docs.google.com/forms/d/e/1FAIpQLSdsNQAF4aKpxvNTg1L5gztsRhKKYxABNXAT8geckxyRQisTWg/viewform?pli=1