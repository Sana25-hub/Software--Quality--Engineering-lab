
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

driver.get("https://demoqa.com/alerts")

# Enter your name
name = "Ali"

# Click prompt button
button = wait.until(
    EC.presence_of_element_located(
        (By.ID, "promtButton")
    )
)

driver.execute_script(
    "arguments[0].click();", button
)

# Handle prompt alert
alert = wait.until(EC.alert_is_present())

print("Prompt Message:", alert.text)

# Enter name in prompt
alert.send_keys(name)

# Accept prompt
alert.accept()

# Verify result
result = wait.until(
    EC.visibility_of_element_located(
        (By.ID, "promptResult")
    )
)

print("Page Result:", result.text)

# Check entered name
if name in result.text:
    print("Verification Passed")
else:
    print("Verification Failed")
driver.quit()
