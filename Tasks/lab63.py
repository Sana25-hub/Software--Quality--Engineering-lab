
from selenium import webdriver
import time

driver = webdriver.Chrome()
try:
    websites = {
        "Google": "https://www.google.com",
        "Wikipedia": "https://www.wikipedia.org",
        "YouTube": "https://www.youtube.com"
    }
    driver.maximize_window()

    for name, url in websites.items():
        driver.get(url)
        time.sleep(3)

        filename = name.lower() + "_screenshot.png"
        driver.save_screenshot(filename)

        print(filename, "saved successfully!")
finally:
    driver.quit()
