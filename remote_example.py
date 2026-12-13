from selenium import webdriver

options = webdriver.ChromeOptions()
driver = webdriver.Remote(
    command_executor="http://localhost:4444",
    options=options
)
try:
    driver.get("http://127.0.0.1:8000/")
    print(driver.title)
finally:
    driver.quit()
