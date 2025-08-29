import os

os.system("pytest -s --alluredir=report --asyncio-mode=auto")
os.system("allure serve report")