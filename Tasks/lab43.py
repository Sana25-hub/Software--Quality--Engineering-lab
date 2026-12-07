from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

driver.get("https://demoqa.com/alerts")

button = wait.until(
    EC.presence_of_element_located(
        (By.ID, "confirmButton")
    )
)
driver.execute_script("arguments[0].click();", button)

alert = wait.until(EC.alert_is_present())

print("Alert Message:", alert.text)

alert.dismiss()
driver.quit()