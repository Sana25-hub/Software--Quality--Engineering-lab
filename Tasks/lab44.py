
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

driver.get("https://demoqa.com/alerts")
# Click confirmation button
button = wait.until(
    EC.presence_of_element_located(
        (By.ID, "confirmButton")
    )
)
# Click using JavaScript
driver.execute_script(
    "arguments[0].click();", button
)
# Handle confirmation alert
alert = wait.until(EC.alert_is_present())

print("Alert Message:", alert.text)
# Click Cancel
alert.dismiss()
# Verify result on webpage
result = wait.until(
    EC.visibility_of_element_located(
        (By.ID, "confirmResult")
    )
)
print("Page Result:", result.text)
driver.quit()
