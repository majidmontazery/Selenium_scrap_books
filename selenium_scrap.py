from selenium import webdriver
from selenium.webdriver.common.by import By

url = 'https://books.toscrape.com/'

options = webdriver.ChromeOptions()
options.add_argument('--headless')

driver = webdriver.Chrome(options=options)

#Select elements using tag name
#All elements
driver.get(url)
list_items = driver.find_elements(By.CSS_SELECTOR, 'li')
print(len(list_items))
print(100*'#')

#First_element
driver.get(url)
list_item = driver.find_element(By.CSS_SELECTOR, 'li').text
print(list_item)
print(100*'#')

#Select element using classname
#All elements
driver.get(url)
prices = driver.find_elements(By.CSS_SELECTOR, 'p.price_color')
for price in prices:
    print(price.text)
print(100*'#')

#First element
driver.get(url)
price = driver.find_element(By.CSS_SELECTOR, 'p.price_color')
print(price.text)
print(100*'#')

#Select element using ID
driver.get(url)
body = driver.find_element(By.CSS_SELECTOR, 'body#default')
body_ = driver.find_element(By.ID, 'default')
print(body.text)
print(100*'#')

#Select element using the attribute
driver.get(url)
alert = driver.find_element(By.CSS_SELECTOR, 'div[role="alert"]')
print(alert.text)
print(100*'#')

#Select nested elements
driver.get(url)
img_src = driver.find_element(By.CSS_SELECTOR, 'article.product_pod div a img').get_attribute('src')
print(img_src)
print(100*'#')

#Get the text inside of the element
driver.get(url)
the_first_book = driver.find_element(By.CSS_SELECTOR, 'article.product_pod')
print(the_first_book.text)
print(100*'#')

#Get values of the attributes of the element
driver.get(url)
warining_div_attribute = driver.find_element(By.CSS_SELECTOR, 'div.alert-warning').get_attribute('role')
print(warining_div_attribute)
print(100*'#')

driver.get(url)
name_of_first_element_from_all_attribute = driver.find_element(By.CSS_SELECTOR, 'article.product_pod  img').get_attribute('alt')
print(name_of_first_element_from_all_attribute)