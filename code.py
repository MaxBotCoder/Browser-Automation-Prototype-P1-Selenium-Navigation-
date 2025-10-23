from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.selenium.dev/documentation/webdriver/getting_started/first_script/")

print(driver.title)

driver.implicitly_wait(0.5)

button = driver.find_element(by=By.ID, value="tabs-02-01-tab")

button.click()

print("Button was clicked!")
