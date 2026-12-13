from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
try:
    driver.get("http://127.0.0.1:8000/")
    wait = WebDriverWait(driver, 5)
    button = wait.until(EC.element_to_be_clickable((By.ID, "login")))
    button.click()
    result = wait.until(EC.visibility_of_element_located((By.ID, "result")))
    if result.text != "用户名和密码不能为空":
        raise AssertionError(f"实际结果：{result.text}")
    print(result.text)
finally:
    driver.quit()
