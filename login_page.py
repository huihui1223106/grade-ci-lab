from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    USER = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN = (By.ID, "login")
    RESULT = (By.ID, "result")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    def login(self, url, username, password):
        self.driver.get(url)
        user = self.wait.until(EC.visibility_of_element_located(self.USER))
        pwd = self.wait.until(EC.visibility_of_element_located(self.PASSWORD))
        user.clear()
        pwd.clear()
        if username:
            user.send_keys(username)
        if password:
            pwd.send_keys(password)
        self.wait.until(EC.element_to_be_clickable(self.LOGIN)).click()
        return self.wait.until(
            EC.visibility_of_element_located(self.RESULT)
        ).text
