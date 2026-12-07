from selenium import webdriver
import time

driver = webdriver.Chrome()

# Open first website
driver.get("https://www.google.com")
time.sleep(2)

# Open second website
driver.get("https://www.pinterest.com")
time.sleep(2)

# Open third website
driver.get("https://chatgpt.com")
time.sleep(2)

# Go back twice
driver.back()
time.sleep(2)

driver.back()
time.sleep(2)

print("After Back Twice:", driver.title)

# Go forward once
driver.forward()
time.sleep(2)

print("After Forward Once:", driver.title)

# Close browser
driver.quit()