from selenium import webdriver
from selenium.webdriver.common.by import By

# Open Chrome
driver = webdriver.Chrome()
# Open a page containing a form
driver.get("https://www.w3schools.com/html/html_forms.asp")

# Find all text input elements using CSS Selector
text_inputs = driver.find_elements(
    By.CSS_SELECTOR, 'input[type="text"]'
)
# Print number of matching elements
print("Number of text inputs:", len(text_inputs))
# Print identifying attribute of each input
for i, element in enumerate(text_inputs, start=1):
    print(
        "Input", i,
        "- Name:", element.get_attribute("name"),
        "- ID:", element.get_attribute("id")
    )
# Close browser
driver.quit()