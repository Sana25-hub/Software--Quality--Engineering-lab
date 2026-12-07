
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Open Chrome browser
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

# Open DemoQA practice form
driver.get("https://demoqa.com/automation-practice-form")

# Locate the checkbox and its clickable label
checkbox = driver.find_element(By.ID, "hobbies-checkbox-1")
label = driver.find_element(
    By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']"
)

# Check initial state
initial_state = checkbox.is_selected()
print("Initial State:", initial_state)

# First click
wait.until(EC.element_to_be_clickable(
    (By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']")
))
label.click()

# Verify first click
wait.until(lambda d: checkbox.is_selected() != initial_state)
print("After First Click:", checkbox.is_selected())

# Second click
label.click()

# Verify second click
wait.until(lambda d: checkbox.is_selected() == initial_state)
print("After Second Click:", checkbox.is_selected())

# Close browser
driver.quit()