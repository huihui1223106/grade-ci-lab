from selenium.webdriver.remote.server import Server

# 自动拉取对应版本 selenium-server，启动 standalone
grid = Server(port=4444)
grid.start()
input("Grid 正在运行，回车关闭……")
grid.stop()
