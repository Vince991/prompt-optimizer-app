# Product Requirement Document (PRD): Prompt Alchemist

| Version | Date       | Status | Author |
| :--- | :--- | :--- | :--- |
| 1.0     | 2025-11-28 | Draft  | Antigravity |

## 1. 项目概述 (Project Overview)

### 1.1 产品名称
**Prompt Alchemist (提示词炼金术师)**

### 1.2 产品定位
Prompt Alchemist 是一款基于 Python 和 Streamlit 的交互式 Prompt Engineering 辅助工具。它旨在帮助用户（从初学者到开发者）利用专业的 Prompt Engineering 理论（如 CoT, Role Prompting 等），将模糊、简单的自然语言需求转化为高质量、结构化、可复用的 Prompt。
*   **核心驱动**: 系统默认内置 **Google Gemini** 模型提供服务。
*   **扩展性**: 支持用户配置任意兼容 OpenAI 格式的 LLM API (如 OpenAI, Anthropic, DeepSeek 等)。

### 1.3 核心价值
-   **降低门槛**：让不懂 Prompt Engineering 的用户也能写出专家级的 Prompt。
-   **提高效率**：自动化优化流程，减少反复试错的时间。
-   **结构化输出**：生成的 Prompt 易于阅读、维护和集成到 LLM 应用中。

## 2. 用户流程 (User Flow)

1.  **配置 (Configuration)**:
    *   **默认模式 (Default)**: 使用系统内置的 Google Gemini API，用户无需配置即可直接使用。
    *   **自定义模式 (Custom)**: 用户可在设置中填入任意第三方 LLM API Key (支持 OpenAI, Claude, DeepSeek 等) 及 Base URL，以使用特定模型或消耗自有配额。
2.  **输入 (Input)**: 用户输入原始需求（例如：“帮我写个周报”）。
3.  **策略选择 (Strategy Selection)**:
    -   用户手动选择优化策略（支持多选），如 Zero-shot + Chain of Thought。
    -   若不选择任何策略，系统将直接使用原始输入进行模拟运行。
4.  **生成与优化 (Generation & Optimization)**: 系统根据选定策略，利用 Meta-Prompt 技术生成优化后的 Prompt。
5.  **对比与微调 (Comparison & Refinement)**:
    -   界面并排展示 [原始 Prompt] vs [优化后 Prompt]。
    -   用户可手动编辑优化后的结果。
6.  **测试运行 (Test Run)**: 用户可以直接在界面上使用优化后的 Prompt 跑一次测试，查看 LLM 的实际回复效果。

## 3. 功能模块详述 (Feature Specifications)

### 3.1 模块 A: 策略引擎 (The Brain)
核心后台逻辑，负责将用户需求转化为结构化 Prompt。

*   **策略库 (Strategy Library)**:
    *   **Basic & Role**:
        *   **Zero-shot Optimization**: 基础润色，清晰化指令，修正语法，规范格式。
        *   **Role Prompting (角色扮演)**: 自动为 Prompt 添加合适的角色设定（Persona）。
        *   **System Prompting (系统提示)**: 明确分离系统指令与用户指令。
    *   **Reasoning & Logic**:
        *   **Chain of Thought (CoT, 思维链)**: 强制模型在输出结果前展示推理过程。
        *   **Self-Consistency (自洽性)**: 生成多个推理路径并选择最一致的答案。
        *   **Tree of Thoughts (ToT, 思维树)**: 模拟多路径探索和回溯。
        *   **ReAct (Reason + Act)**: 结合推理和行动描述。
        *   **Step-back Prompting (后退一步)**: 引导模型先进行宏观思考。
    *   **Context & Structure**:
        *   **Few-Shot (少样本学习)**: 允许用户提供示例，或系统自动生成示例对。
        *   **Chain of Density (CoD, 密度链)**: 逐步增加摘要或内容的实体密度。
        *   **Structured Output (结构化输出)**: 强制模型以 JSON, Markdown 表格等特定格式输出。
        *   **Contextual Prompting (上下文提示)**: 补充缺失的背景信息。

### 3.2 模块 B: 交互式 UI (Streamlit Interface)

*   **侧边栏 (Sidebar)**:
    *   **API 设置**: 模式切换 (默认/自定义)，API Key 配置。
    *   **模型选择**: 支持 Gemini-2.5-Flash (默认) 及自定义模型。
    *   **参数设置 (Parameter Split)**:
        *   **Optimization Params**: 用于生成 Prompt 的参数 (默认 Temp 0.3)。
        *   **Simulation Params**: 用于测试运行的参数 (默认 Temp 0.7)。

*   **主工作区 (Main Area)**:
    *   **原始输入区**: 多行文本框。
    *   **策略选择器**:
        *   **分类展示**: 使用折叠面板 (Expander) 将策略分为三类。
        *   **多选支持**: 允许用户勾选多个策略进行组合优化。
    *   **优化结果区 (双栏布局)**:
        *   左栏：**优化后的 Prompt** (支持编辑、复制、导出)。
        *   右栏：**模拟运行结果** (展示该 Prompt 发送给 LLM 后的实际响应)。

### 3.3 模块 C: 数据管理 (Data Management)
*   **会话记录**: 使用 `st.session_state` 记录当前会话的操作历史。
*   **导出功能**: 支持将优化后的 Prompt 导出为 `.txt` 文件。

## 4. 技术架构 (Technical Architecture)

*   **前端框架**: Streamlit (快速构建数据应用 UI)。
*   **后端逻辑**: Python 3.10+。
*   **LLM 交互**:
    *   默认: Google Gemini API (`google-generativeai`)。
    *   自定义: OpenAI SDK (用于兼容所有支持 OpenAI 接口协议的模型)。
*   **依赖库**:
    *   `streamlit`
    *   `google-generativeai`
    *   `openai`
    *   `python-dotenv`

## 5. 开发计划 (Roadmap)

### Phase 1: MVP (已完成)
- [x] 基础 UI 搭建 (侧边栏配置 + 输入框)。
- [x] 实现 12 个核心策略 (Zero-shot, CoT, Role, System, Contextual, Step-back 等)。
- [x] 接入 Google Gemini API 进行 Prompt 优化和测试运行。
- [x] 双栏展示结果，支持多选策略。
- [x] 参数分离 (Optimization vs Simulation)。
- [x] 部署文档与多语言支持。

### Phase 2: 交互增强
- [ ] 实现“智能策略推荐”功能。
- [ ] 添加“交互式补全”对话框，处理信息缺失。

### Phase 3: 高级功能
- [ ] Prompt 版本管理 (历史记录回溯)。
- [ ] 批量测试 (Batch Testing): 用多个不同的 Input 测试同一个 Prompt。
- [ ] 导出为 LangChain/Semantic Kernel 兼容格式。
