from selenium import webdriver
import time

driver = webdriver.Chrome()

# Website 1 - Google
driver.get("https://www.google.com")
print("Website 1 Title:", driver.title)
print("Website 1 URL:", driver.current_url)
time.sleep(2)

# Website 2 - Pinterest
driver.get("https://www.pinterest.com")
print("Website 2 Title:", driver.title)
print("Website 2 URL:", driver.current_url)
time.sleep(2)

# Website 3 - ChatGPT
driver.get("https://chatgpt.com")
print("Website 3 Title:", driver.title)
print("Website 3 URL:", driver.current_url)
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

print("After Forward:", driver.title)

# Close browser
driver.quit()