# Selenium 4 登录实验

解压整个项目，在包含 `test_login.py` 的文件夹中打开 PowerShell。基础实验需要 Python 和 Chrome。下列命令按讲义推荐使用 Python 3.12；已配置其他兼容解释器时，可用其路径替换第一行的 `py -3.12`。

## 本机实验

终端 A 创建环境、安装依赖并启动页面。首次自动下载驱动也需要网络。

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m http.server 8000 --bind 127.0.0.1 --directory demo
```

在浏览器打开 <http://127.0.0.1:8000/>。用 `student` 和 `123456` 登录，稍候应出现“登录成功”。保持终端 A 运行，在同一项目目录打开终端 B。

```powershell
.\.venv\Scripts\python.exe first_test.py
.\.venv\Scripts\python.exe wait_example.py
.\.venv\Scripts\python.exe -m unittest -v test_login
```

三个入口依次检查成功登录、空表单提示、五个独立用例。预期分别看到“TC01 通过”、“用户名和密码不能为空”、`Ran 5 tests` 与 `OK`。单独调试错误密码可运行 `.\.venv\Scripts\python.exe -m unittest -v test_login.LoginTests.test_02_wrong_password`。

## IDE 实验

保持页面服务运行，在 Selenium IDE 桌面应用中打开已有项目 `LoginLab.side`，确认 Base URL 与页面地址相同，选择 `LoginRegression` 套件运行。套件包含 TC01–TC05。TC01 用 store 保存输入，TC04、TC05 分别跳过空字段的输入。每条用例都重新打开首页，等待结果可见并检查文字。练习录制时另建空项目，完成后可对照此参考套件。

## Grid 实验

按讲义准备 Java 21 和 Selenium Server 4.53.0，将官方 JAR 放入本目录。终端 A 保持运行，在同机另开终端 C。

```powershell
java -jar selenium-server-4.53.0.jar standalone --host 127.0.0.1 --selenium-manager true
```

查看 <http://127.0.0.1:4444/status> 的 `value.ready` 和节点的浏览器类型。在终端 B 执行：

```powershell
.\.venv\Scripts\python.exe remote_example.py
$env:GRID_URL = "http://127.0.0.1:4444"
$env:BROWSER = "chrome"
.\.venv\Scripts\python.exe -m unittest -v test_login
```

首条命令预计打印“登录实验”，后面的回归测试应报告五项通过。若节点也安装了 Firefox，打开第二个测试终端，在其中分别设置相同的 GRID_URL 和 `$env:BROWSER = "firefox"`，与 Chrome 终端同时运行回归命令，各检查一份结果。

多机部署时先停止同机 Standalone。以下每个角色分别运行；将示例 IP 换成 A 的实际局域网地址。A 的两个服务各占一个终端，页面服务须先停掉原先绑定回环地址的实例。只在可信实验局域网运行。

```powershell
# A：Hub
java -jar selenium-server-4.53.0.jar hub
# A：页面服务（另开终端）
.\.venv\Scripts\python.exe -m http.server 8000 --bind 192.168.1.10 --directory demo
# B、C：各自的 Node
java -jar selenium-server-4.53.0.jar node --hub http://192.168.1.10:4444 --selenium-manager true
# 客户端：在项目目录执行
$env:GRID_URL = "http://192.168.1.10:4444"
$env:BASE_URL = "http://192.168.1.10:8000/"
$env:BROWSER = "chrome"
.\.venv\Scripts\python.exe -m unittest -v test_login
```

结束后在各服务终端按 Ctrl+C，在测试终端执行 `Remove-Item Env:GRID_URL,Env:BASE_URL,Env:BROWSER -ErrorAction SilentlyContinue`。如服务换端口，请同步修改 IDE 的 Base URL、两个写死本机页面地址的入门脚本及远程示例中的地址。回归套件通过 BASE_URL 切换页面。

## 文件与讲义对应关系

| 文件 | 章节 | 内容来源 |
| --- | --- | --- |
| demo/index.html | 2.2 | 原文页面，含 350 毫秒异步更新 |
| LoginLab.side | 3.2、4.2–4.3 | 根据命令表与五条用例构建的参考项目 |
| first_test.py | 5.2 | 原文成功登录示例 |
| wait_example.py | 6.2 | 保留四行等待片段，补入会话、打开页面、空表单断言与清理 |
| driver_factory.py、login_page.py | 7.3–7.4 | 原文驱动工厂和页面对象 |
| test_login.py | 8.1 | 原文五条独立回归用例 |
| remote_example.py | 10.2 | 原文同机 Standalone 连接示例，仅打印页面标题 |
| requirements.txt | 2.1 | 为复现实验固定 Python Selenium 版本 |

第 12 节的 TC06 是扩展练习。在 LoginTests 中新增一个名称以 test_ 开头的方法，传入用户名 `" student "`、密码 `"123456"` 和预期值 `"登录成功"`。完成后重新运行同一模块，应发现六条测试。
