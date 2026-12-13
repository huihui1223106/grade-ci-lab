import os
import unittest
from driver_factory import create_driver
from login_page import LoginPage

class LoginTests(unittest.TestCase):
    def setUp(self):
        self.driver = create_driver()
        self.addCleanup(self.driver.quit)
        self.page = LoginPage(self.driver)
        self.url = os.getenv("BASE_URL", "http://127.0.0.1:8001/")

    def check_login(self, username, password, expected):
        actual = self.page.login(self.url, username, password)
        self.assertEqual(actual, expected)

    def test_01_success(self):
        self.check_login("student", "123456", "登录成功")

    def test_02_wrong_password(self):
        self.check_login("student", "wrong", "用户名或密码错误")

    def test_03_wrong_user(self):
        self.check_login("guest", "123456", "用户名或密码错误")

    def test_04_empty_user(self):
        self.check_login("", "123456", "用户名和密码不能为空")

    def test_05_empty_password(self):
        self.check_login("student", "", "用户名和密码不能为空")

    def test_06_trimmed_user(self):
         self.check_login(" student ", "123456", "登录成功")


if __name__ == "__main__":
    unittest.main(verbosity=2)
