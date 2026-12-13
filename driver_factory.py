import os
from selenium import webdriver

def create_driver():
    browser = os.getenv("BROWSER", "chrome").lower()
    grid_url = os.getenv("GRID_URL", "").strip()
    if browser == "chrome":
        options = webdriver.ChromeOptions()
        if not grid_url:
            return webdriver.Chrome(options=options)
    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        if not grid_url:
            return webdriver.Firefox(options=options)
    else:
        raise ValueError(f"不支持的浏览器：{browser}")
    return webdriver.Remote(command_executor=grid_url,
                            options=options)
