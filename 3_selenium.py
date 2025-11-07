#Use selenium when javascript rendering is required to load the content of the webpage
#whenever page source code does not contain the data we are looking for

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver=webdriver.Chrome()
driver.get("https://www.python.org/")
assert "Python" in driver.title  #for verification/test purpose
element=driver.find_element(By.NAME,"q")
element.clear()
element.send_keys("pandas")
element.send_keys(Keys.RETURN)
assert "No results found." not in driver.page_source
# driver.quit()
a=input()

#scrapy is a framework that used for large scale web scraping projects involving multiple webpages and complex data extraction tasks