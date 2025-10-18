from selenium import webdriver

driver = webdriver.Chrome()  # no path needed if in PATH
driver.get("https://www.google.com")
print("Selenium Automation with Python setup successful!")
driver.quit()
