
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")
driver.find_element(By.ID , "confirmButton").click()
time.sleep(4)

alert = driver.switch_to.alert

alert_text = alert.text

print("alert text;" , alert_text)

alert.accept()
driver.quit()
