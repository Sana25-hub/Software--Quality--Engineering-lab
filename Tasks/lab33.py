from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

driver.get("https://demoqa.com/automation-practice-form")

driver.find_element(By.ID, "firstName").send_keys("Ali")
driver.find_element(By.ID, "lastName").send_keys("Khan")
driver.find_element(By.ID, "userEmail").send_keys("ali@example.com")
# Select gender
driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']").click()

# Enter mobile number
driver.find_element(By.ID, "userNumber").send_keys("03001234567")

# Verify entered values
print("First Name:", driver.find_element(By.ID, "firstName").get_attribute("value"))
print("Last Name:", driver.find_element(By.ID, "lastName").get_attribute("value"))
print("Email:", driver.find_element(By.ID, "userEmail").get_attribute("value"))
print("Gender Selected:",
      driver.find_element(By.ID, "gender-radio-1").is_selected())
print("Mobile:", driver.find_element(By.ID, "userNumber").get_attribute("value"))

driver.quit()