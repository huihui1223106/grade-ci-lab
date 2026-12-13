from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
try:
    driver.get("http://127.0.0.1:8000/")
    driver.find_element(By.ID, "username").send_keys("student")
    driver.find_element(By.ID, "password").send_keys("123456")
    driver.find_element(By.ID, "login").click()
    result = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.ID, "result"))
    )
    if result.text != "登录成功":
        raise AssertionError(f"实际结果：{result.text}")
    print("TC01 通过")
finally:
    driver.quit()
