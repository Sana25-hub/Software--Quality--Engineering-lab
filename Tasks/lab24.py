from selenium import webdriver
from selenium.webdriver.common.by import By

# Open Chrome
driver = webdriver.Chrome()

# Open login page
driver.get("https://the-internet.herokuapp.com/login")

# 1. Locate username using ID
username1 = driver.find_element(By.ID, "username")
print("Username found using ID")

# 2. Locate username using Name
username2 = driver.find_element(By.NAME, "username")
print("Username found using Name")

# 3. Locate username using CSS Selector
username3 = driver.find_element(By.CSS_SELECTOR, "#username")
print("Username found using CSS Selector")

# Close browser
driver.quit()