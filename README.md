# Prompt Alchemist (提示词炼金术师)

Prompt Alchemist 是一个基于 Python 和 Streamlit 的交互式 Prompt Engineering 辅助工具，旨在帮助用户将简单的自然语言需求转化为高质量、结构化的 Prompt。

## ✅ Phase 1 (MVP) 完成情况确认
**Phase 1 所有核心需求均已完成：**
- [x] **基础 UI**: 侧边栏配置、主工作区、多语言支持 (中/英)。
- [x] **策略引擎**: 支持 Zero-shot, CoT, Role Prompting 等 9 种优化策略。
- [x] **LLM 接入**: 集成 Google Gemini (内置) 和 OpenAI 格式接口 (自定义)。
- [x] **核心功能**: Prompt 优化生成、双栏对比展示。
- [x] **闭环验证**: **测试运行 (Test Run)** 功能已上线，可直接验证优化效果。
- [x] **数据管理**: 会话历史记录、结果导出下载。

---

## 📖 使用说明 (User Guide)

### 1. API 配置
软件支持两种模式，在左侧侧边栏的 **"API Mode"** 中切换：

*   **系统默认 (System Default - Gemini)**:
    *   **原理**: 使用开发者预设在后台 (`.env` 文件中) 的 Google Gemini API Key。
    *   **适用场景**: 用户无需任何配置，开箱即用（前提是开发者已配置好环境）。
    *   **配置方法**: 
        1. 在项目根目录创建 `.env` 文件，写入 `GOOGLE_API_KEY=your_api_key`。
        2. 或者，在系统环境变量中配置 `GEMINI_API_KEY` (或 `GOOGLE_API_KEY`)。

*   **自定义 API (Custom API)**:
    *   **原理**: 用户在界面上手动输入自己的 API Key 和 Base URL。
    *   **适用场景**: 用户希望使用自己的 OpenAI/Claude/DeepSeek 账号，或者使用特定的模型。
    *   **支持模型**: 任何兼容 OpenAI 接口格式的模型。

### 2. 功能操作
1.  **输入**: 在主输入框填入你的原始需求（如“写个贪吃蛇游戏”）。
2.  **选择策略**: 选择一个优化策略（如 "Chain of Thought"）。
3.  **优化**: 点击 **"✨ Optimize Prompt"**。
4.  **验证**: 在右侧结果栏，点击 **"▶️ Test Run"** 查看实际运行效果。
5.  **保存**: 点击 **"📥 Download Prompt"** 下载结果，或在底部查看历史记录。

---

## 💻 本地运行 (Local Run)

### 前置要求
- Python 3.10 或更高版本
- 能够访问 Google Gemini API 的网络环境 (如果使用默认模式)

### 步骤
1.  **安装依赖**:
    ```bash
    pip install -r requirements.txt
    ```
2.  **配置环境变量 (可选)**:
    如果想使用“系统默认”模式，请在项目根目录创建一个 `.env` 文件，并填入：
    ```env
    GOOGLE_API_KEY=你的_Gemini_API_Key
    ```
3.  **启动应用**:
    ```bash
    streamlit run app.py
    ```
    终端会显示一个本地网址 (通常是 `http://localhost:8501`)，在浏览器打开即可。

---
1.  创建一个启动脚本 `run_app.py`:
    ```python
    import streamlit.web.cli as stcli
    import os, sys

    def resolve_path(path):
        if getattr(sys, "frozen", False):
            basedir = sys._MEIPASS
        else:
            basedir = os.path.dirname(__file__)
        return os.path.join(basedir, path)

    if __name__ == "__main__":
        sys.argv = [
            "streamlit",
            "run",
            resolve_path("app.py"),
            "--global.developmentMode=false",
        ]
        sys.exit(stcli.main())
    ```
# Prompt Alchemist (提示词炼金术师)

Prompt Alchemist 是一个基于 Python 和 Streamlit 的交互式 Prompt Engineering 辅助工具，旨在帮助用户将简单的自然语言需求转化为高质量、结构化的 Prompt。

## ✅ Phase 1 (MVP) 完成情况确认
**Phase 1 所有核心需求均已完成：**
- [x] **基础 UI**: 侧边栏配置、主工作区、多语言支持 (中/英)。
- [x] **策略引擎**: 支持 Zero-shot, CoT, Role Prompting 等 9 种优化策略。
- [x] **LLM 接入**: 集成 Google Gemini (内置) 和 OpenAI 格式接口 (自定义)。
- [x] **核心功能**: Prompt 优化生成、双栏对比展示。
- [x] **闭环验证**: **测试运行 (Test Run)** 功能已上线，可直接验证优化效果。
- [x] **数据管理**: 会话历史记录、结果导出下载。

---

## 📖 使用说明 (User Guide)

### 1. API 配置
软件支持两种模式，在左侧侧边栏的 **"API Mode"** 中切换：

*   **系统默认 (System Default - Gemini)**:
    *   **原理**: 使用开发者预设在后台 (`.env` 文件中) 的 Google Gemini API Key。
    *   **适用场景**: 用户无需任何配置，开箱即用（前提是开发者已配置好环境）。
    *   **配置方法**: 
        1. 在项目根目录创建 `.env` 文件，写入 `GOOGLE_API_KEY=your_api_key`。
        2. 或者，在系统环境变量中配置 `GEMINI_API_KEY` (或 `GOOGLE_API_KEY`)。

*   **自定义 API (Custom API)**:
    *   **原理**: 用户在界面上手动输入自己的 API Key 和 Base URL。
    *   **适用场景**: 用户希望使用自己的 OpenAI/Claude/DeepSeek 账号，或者使用特定的模型。
    *   **支持模型**: 任何兼容 OpenAI 接口格式的模型。

### 2. 功能操作
1.  **输入**: 在主输入框填入你的原始需求（如“写个贪吃蛇游戏”）。
2.  **选择策略**: 选择一个优化策略（如 "Chain of Thought"）。
3.  **优化**: 点击 **"✨ Optimize Prompt"**。
4.  **验证**: 在右侧结果栏，点击 **"▶️ Test Run"** 查看实际运行效果。
5.  **保存**: 点击 **"📥 Download Prompt"** 下载结果，或在底部查看历史记录。

---

## 💻 本地运行 (Local Run)

### 前置要求
- Python 3.10 或更高版本
- 能够访问 Google Gemini API 的网络环境 (如果使用默认模式)

### 步骤
1.  **安装依赖**:
    ```bash
    pip install -r requirements.txt
    ```
2.  **配置环境变量 (可选)**:
    如果想使用“系统默认”模式，请在项目根目录创建一个 `.env` 文件，并填入：
    ```env
    GOOGLE_API_KEY=你的_Gemini_API_Key
    ```
3.  **启动应用**:
    ```bash
    streamlit run app.py
    ```
    终端会显示一个本地网址 (通常是 `http://localhost:8501`)，在浏览器打开即可。

---
1.  创建一个启动脚本 `run_app.py`:
    ```python
    import streamlit.web.cli as stcli
    import os, sys

    def resolve_path(path):
        if getattr(sys, "frozen", False):
            basedir = sys._MEIPASS
        else:
            basedir = os.path.dirname(__file__)
        return os.path.join(basedir, path)

    if __name__ == "__main__":
        sys.argv = [
            "streamlit",
            "run",
            resolve_path("app.py"),
            "--global.developmentMode=false",
        ]
        sys.exit(stcli.main())
    ```
2.  使用 PyInstaller 打包:
    ```bash
    pyinstaller --onefile --additional-hooks-dir=. --add-data "ui;ui" --add-data "engine;engine" --add-data ".env;." --hidden-import=streamlit --hidden-import=google.generativeai run_app.py
    ```
    *(注：这只是一个简化的命令，实际打包 Streamlit 往往需要处理很多隐藏导入和路径问题，**不建议初学者首选此方式**。)*

## 🚀 部署指南 (Deployment Guide)

### ❓ 常见问题：用户需要翻墙吗？
*   **服务器端**: Streamlit Cloud 的服务器位于海外，它可以直接访问 Google Gemini API，**不需要**你在代码里做任何代理配置。
*   **用户端**:
    *   **如果你在中国大陆**: 由于 `streamlit.app` 域名在中国大陆通常无法直接访问，**用户需要翻墙**才能打开你部署好的网页。
    *   **如果在海外**: 用户可以直接访问，无需任何特殊网络环境。

### 📝 详细部署步骤 (保姆级教程)

#### 第一阶段：上传代码到 GitHub
如果你已经是 Git 老手，直接 Push 到远程仓库即可。如果是第一次：

1.  **注册 GitHub**: 访问 [github.com](https://github.com/) 注册一个账号。
2.  **安装 Git**: 确保你电脑上安装了 Git (在终端输入 `git --version` 检查)。
3.  **初始化仓库**:
    在你的项目文件夹 (`prompt optimizer`) 打开终端 (CMD 或 PowerShell)，依次运行：
    ```bash
    git init
    git add .
    git commit -m "Initial commit"
    ```
4.  **创建远程仓库**:
    *   登录 GitHub，点击右上角 `+` -> `New repository`。
    *   Repository name 填 `prompt-alchemist` (或你喜欢的名字)。
    *   选择 **Public** (公开) 或 **Private** (私有) 均可。
    *   点击 **Create repository**。
5.  **推送代码**:
    *   在 GitHub 创建完成的页面上，找到 "...or push an existing repository from the command line" 这一栏。
    *   复制那三行代码 (通常是 `git remote add...`, `git branch...`, `git push...`)。
    *   在你的本地终端粘贴并运行。

#### 第二阶段：在 Streamlit Cloud 创建应用
1.  访问 [share.streamlit.io](https://share.streamlit.io/)。
2.  点击 **"Sign up with GitHub"** (使用 GitHub 账号登录)。
3.  登录后，点击右上角的 **"New app"** 按钮。
4.  **授权**: 如果是第一次，它会跳出 GitHub 授权页面，点击 "Authorize streamlit"。
5.  **填写配置**:
    *   **Repository**: 点击下拉菜单，搜索并选择你刚才创建的 `prompt-alchemist`。
    *   **Branch**: 默认 `main` 或 `master`。
    *   **Main file path**: 填写 `app.py`。
    *   点击 **"Deploy!"**。

#### 第三阶段：配置 Secrets (最关键！)
应用部署过程中可能会报错，因为还没配置 API Key。别慌，按以下步骤操作：

1.  在部署进度页（或者应用主页），点击右下角的 **"Manage app"** (或者右上角的三个点 `⋮` -> **Settings**)。
2.  找到 **"Secrets"** 选项卡。
3.  在黑色的编辑框中，严格按照以下格式粘贴你的 Key：
    ```toml
    GOOGLE_API_KEY = "这里换成你的Gemini_API_Key"
    ADMIN_KEY = "设置一个你的管理员密码"
    ```
    *(注意：等号两边有空格，Key 用英文双引号包起来)*
4.  点击 **"Save"**。
5.  如果应用之前报错了，点击右上角的 **"Reboot app"** 重启应用。

等待几十秒，看到 "Your app is live!"，恭喜你，部署成功！🎉

### 🔑 管理员功能 (Admin Features)
为了防止 API 被滥用，系统默认限制每个用户每日只能使用 100 次。
如果你是开发者或管理员，可以通过在 URL 后添加参数来跳过限制：
*   **格式**: `https://你的应用网址.streamlit.app/?admin_key=你的密码`
*   **示例**: `https://prompt-alchemist.streamlit.app/?admin_key=admin123`

