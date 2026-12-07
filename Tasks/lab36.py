from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/javascript_alerts")

# First time: Accept confirmation dialog
driver.find_element(By.XPATH, "//button[text()='Click for JS Confirm']").click()

time.sleep(2)

alert = driver.switch_to.alert
print("Accept Message:", alert.text)

alert.accept()

time.sleep(2)

print("After Accept:", driver.find_element(By.ID, "result").text)

# Second time: Dismiss confirmation dialog
driver.find_element(By.XPATH, "//button[text()='Click for JS Confirm']").click()

time.sleep(2)

alert = driver.switch_to.alert
print("Dismiss Message:", alert.text)

alert.dismiss()

time.sleep(2)

print("After Dismiss:", driver.find_element(By.ID, "result").text)

driver.quit()