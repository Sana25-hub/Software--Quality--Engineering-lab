from selenium import webdriver
from selenium.webdriver.common.by import By

# Open Chrome
driver = webdriver.Chrome()

# Open a page containing an HTML table
driver.get("https://www.w3schools.com/html/html_tables.asp")

# Locate the 2nd <td> inside the 3rd <tr>
cell = driver.find_element(
    By.XPATH,
    "//table[@id='customers']//tr[3]/td[2]"
)

# Print the cell text
print("Table cell text:", cell.text)

# Close browser
driver.quit()