# 测试自动化智能体测试

## Browser Use

定义:

2025年初开源的 A1驱动浏览器自动化平台，它核心目标是让智能体能够像人类一样与网页进行交互，例如导航、点击、填表、抓取数据等。在开源后迅速获得了开发者社区的广泛关注，成为了诸如 Manus 等知名 AI智能体项目的核心技术组件。

官网:https://docs.browser-use.com/introduction

安装:

1. 创建大于等于Python 3.11的运行环境
2. 安装 Playwright 的 Chromium 浏览器，并包含其所有系统依赖
3. 生成大模型秘钥 https://openrouter.ai/

[Human Quickstart - Browser Use](https://docs.browser-use.com/quickstart)

``` bash
uv venv --python 3.12

# For Mac/Linux:
source .venv/bin/activate

# For Windows:
.venv\Scripts\activate

uv pip install browser-use

uvx playwright install chromium --with-deps
```

如果下载太慢使用国内源： `-i https://pypi.tuna.tsinghua.edu.cn/simple`

## 测试框架与测试报告

- pytest:

√ 定义:一个非常流行和强大的 Python 测试框架。可以用来编写、组织和运行测试用例。

√ 安装:
```
pip install pytest
```

√ 启动命令:
```
pytest -s --alluredir=report --asyncio-mode=auto
```
√ 效果:pytest会查找当前目录及其子目录中所有以`test_`开头或`_test.py` 结尾的文件，并运行这些文件中的以 `test_` 开头的函数，并将测试结果写入测试报告中。


- allure :

√ 定义:由 Java 开发的测试报告框架。能够生成非常详细、美观、交互性强的可视化测试报告。

√ 安装:
```
pip install allure-pytest pytest-asyncio
```
Java运行环境:https://adoptium.net/zh-CN/temurin/releases/

下载allure命令行工具:https://github.com/allure-framework/allure2/releases

并配置allure的环境变量

√ 生成测试报告命令: `allure serve report`

