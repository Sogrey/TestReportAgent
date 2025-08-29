# 测试自动化智能体项目 (TestReportAgent)

## 📋 项目简介

这是一个基于 Browser Use 和大语言模型的自动化测试项目，使用 AI 智能体来执行浏览器自动化测试任务，并生成详细的测试报告。

## 🌟 主要特性

- **AI 驱动的浏览器自动化**: 使用 Browser Use 框架让 AI 智能体像人类一样操作浏览器
- **自动化测试框架**: 基于 pytest 的测试用例管理和执行
- **可视化测试报告**: 使用 Allure 生成美观的测试报告
- **Excel 测试用例管理**: 支持从 Excel 文件读取测试用例进行批量测试
- **多模型支持**: 支持通过 OpenRouter 使用各种大语言模型

## 🏗️ 项目结构

```
TestReportAgent/
├── agent.py                 # 核心智能体模块
├── test_main.py            # 主测试文件，从Excel读取测试用例
├── main.py                 # 项目启动入口
├── simple-agent.py         # 简单的智能体示例
├── .env                    # 环境变量配置
├── .gitignore              # Git忽略文件配置
├── requirements.txt        # Python依赖包列表
├── LICENSE                 # MIT许可证文件
├── README.md              # 项目说明文档
├── 测试用例.xlsx           # Excel格式的测试用例
├── report/                 # Allure测试报告目录
├── .venv/                  # Python虚拟环境
└── m.md                    # 项目文档和技术说明
```

## 🚀 快速开始

### 1. 环境准备

确保您的系统满足以下要求：
- Python 3.11 或更高版本
- Java 运行环境 (用于 Allure 报告)

### 2. 安装依赖

```bash
# 激活虚拟环境 (如果使用)
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

# 方法一：使用 requirements.txt (推荐)
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt

# 方法二：手动安装
# 安装 Browser Use (使用清华源)
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple browser-use

# 安装测试框架
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple pytest allure-pytest pytest-asyncio pandas python-dotenv

# 安装 Playwright 浏览器
playwright install chromium --with-deps
```

### 3. 配置环境变量

在 `.env` 文件中配置您的 API 密钥：

```env
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

> 📝 获取 OpenRouter API 密钥：访问 [OpenRouter.ai](https://openrouter.ai/) 注册并获取 API 密钥

### 4. 安装 Allure 命令行工具

1. 下载 Allure: [GitHub Releases](https://github.com/allure-framework/allure2/releases)
2. 解压并配置环境变量
3. 安装 Java 运行环境: [Adoptium](https://adoptium.net/zh-CN/temurin/releases/)

## 📖 使用方法

### 运行完整测试流程

```bash
python main.py
```

这个命令会：
1. 执行所有测试用例
2. 生成测试报告
3. 自动打开 Allure 报告页面

### 单独运行测试

```bash
# 运行测试并生成报告数据
pytest -s --alluredir=report --asyncio-mode=auto

# 启动报告服务器
allure serve report
```

### 运行简单示例

```bash
python simple-agent.py
```

## 📊 测试用例管理

项目支持从 Excel 文件 (`测试用例.xlsx`) 读取测试用例。Excel 文件应包含以下列：

| 列名 | 说明 |
|------|------|
| 用例描述 | 测试任务的详细描述，告诉 AI 要执行什么操作 |

### 测试用例示例

```
1. 打开网页 https://top.baidu.com/board?tab=movie&sa=fyb_movie_31065
2. 返回第一个电影名称
结果：如果获取成功返回"通过";如果获取失败，请返回 "失败"
```

## 🔧 核心组件

### 1. Agent 模块 (`agent.py`)

智能体核心模块，负责：
- 初始化大语言模型连接
- 执行浏览器自动化任务
- 返回测试结果

### 2. 测试框架 (`test_main.py`)

基于 pytest 的测试框架：
- 参数化测试用例
- 异步测试支持
- 自动断言验证

### 3. 报告系统

使用 Allure 生成的测试报告包含：
- 测试用例执行情况
- 详细的错误信息
- 执行时间统计
- 可视化图表

## ⚙️ 配置说明

### 模型配置

当前使用的是 OpenRouter 的免费模型：
- 模型：`meta-llama/llama-3.2-3b-instruct:free`
- API 端点：`https://openrouter.ai/api/v1`

### Browser Use 配置

- 使用 Chromium 浏览器
- 支持禁用安全扩展以避免下载超时
- 自动处理浏览器启动和关闭

## 🐛 常见问题

### 1. API 密钥问题

如果遇到 API 相关错误，请检查：
- OpenRouter API 密钥是否正确
- 账户是否有足够的配额
- 网络连接是否正常
- 隐私设置是否允许使用免费模型

### 2. 浏览器启动问题

```bash
# 重新安装 Chromium
playwright install chromium --with-deps
```

### 3. 依赖安装问题

如果下载速度慢，使用清华源：
```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple [package_name]
```

## 📚 技术栈

- **Browser Use**: AI 驱动的浏览器自动化框架
- **Playwright**: 浏览器控制引擎
- **pytest**: Python 测试框架
- **Allure**: 测试报告生成框架
- **OpenRouter**: 大语言模型 API 服务
- **pandas**: Excel 文件处理
- **python-dotenv**: 环境变量管理

## 🔗 相关链接

- [Browser Use 官方文档](https://docs.browser-use.com/introduction)
- [OpenRouter.ai](https://openrouter.ai/)
- [Allure Framework](https://github.com/allure-framework/allure2)
- [Playwright 文档](https://playwright.dev/)

## 📄 许可证

本项目基于 [MIT 许可证](LICENSE) 开源。

## 🤝 贡献

欢迎提交 Issues 和 Pull Requests 来改进这个项目！

---

> 💡 **提示**: 这是一个实验性项目，用于探索 AI 在自动化测试领域的应用。请根据实际需求调整配置和测试用例。