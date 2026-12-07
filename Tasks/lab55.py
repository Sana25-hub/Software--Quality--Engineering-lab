from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/javascript_alerts")

# Accept Confirmation
driver.find_element("xpath", "//button[text()='Click for JS Confirm']").click()

time.sleep(2)

alert = driver.switch_to.alert
alert.accept()

print("Accept:", driver.find_element("id", "result").text)

time.sleep(2)

# Dismiss Confirmation
driver.find_element("xpath", "//button[text()='Click for JS Confirm']").click()

time.sleep(2)

alert = driver.switch_to.alert
alert.dismiss()

print("Dismiss:", driver.find_element("id", "result").text)

time.sleep(2)

driver.quit()