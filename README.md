<div align="center">

# 🏟️ CodeArena

**轻量级交互式编程挑战平台 · 搭载 AI 代码导师**

**Lightweight Interactive Coding Challenge Platform with AI Code Mentor**

[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Version: 1.0.0](https://img.shields.io/badge/Version-1.0.0-orange.svg)](https://github.com/gitstq/CodeArena/releases)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-brightgreen.svg)](https://github.com/gitstq/CodeArena/pulls)

[简体中文](#简体中文) | [繁體中文](#繁體中文) | [English](#english)

</div>

---

## 简体中文

### 🎉 项目介绍

**CodeArena** 是一款完全自主研发的轻量级交互式编程挑战平台，内置 AI 代码导师功能。无论你是编程新手想要系统练习，还是资深开发者希望保持手感，CodeArena 都能为你提供一个干净、高效、无需复杂配置的刷题环境。

#### 核心价值

- **开箱即用** — 克隆仓库、安装依赖、启动服务，三步即可开始刷题，无需注册账号、无需联网认证
- **AI 驱动学习** — 内置基于规则的智能代码分析引擎，无需配置任何 API Key 即可获得代码审查、解题提示和错误诊断
- **多语言支持** — 支持 Python、JavaScript、Go、Rust 四种主流编程语言，一套平台覆盖多个技术栈
- **隐私优先** — 所有数据本地存储，代码在本地沙箱中执行，你的代码始终属于你自己

#### 解决的痛点

| 痛点 | CodeArena 的方案 |
|------|-----------------|
| 在线刷题平台需要注册登录、广告干扰 | 零注册、零广告、纯本地部署 |
| 搭建本地刷题环境配置复杂 | `pip install` + `python run.py`，两行命令搞定 |
| 现有平台 AI 功能依赖付费 API | 内置规则引擎，无需 API Key 即可使用 AI 导师 |
| 刷题平台功能臃肿、加载缓慢 | 轻量架构，SQLite 存储，Vanilla JS 前端，秒级响应 |
| 无法自定义题目 | 支持创建自定义挑战，打造个人题库 |

#### 与其他平台的区别

CodeArena 不是又一个 LeetCode 克隆。它是一个**为个人开发者设计的私有编程练习场**——强调轻量、隐私和可定制性。你可以把它部署在本地、部署在私有服务器上，甚至随身携带在 U 盘里。

---

### ✨ 核心特性

#### 🧩 55+ 内置编程挑战

涵盖 **8 大类别**的 55 道精选题目：

- 🟢 **入门基础** — 变量、循环、条件判断等基础语法练习
- 🟡 **数组与字符串** — 常见数据结构操作与算法
- 🔵 **哈希与集合** — 高效查找与去重技巧
- 🟣 **链表** — 指针操作与链式结构
- 🔴 **栈与队列** — LIFO/FIFO 数据结构应用
- 🟠 **树与图** — 层次遍历、深度优先、广度优先
- 🟤 **动态规划** — 经典 DP 问题与状态转移
- ⚫ **排序与搜索** — 排序算法与二分查找

每道题目均包含：题目描述、示例输入输出、参考解答、难度等级标签。

#### 💻 在线代码编辑器

基于 **Monaco Editor**（VS Code 同款编辑器内核）打造：

- 语法高亮（支持 Python / JavaScript / Go / Rust）
- 智能代码补全与参数提示
- 括号匹配与自动缩进
- 多光标编辑
- 迷你地图导航
- 可调节字体大小

#### 🌐 多语言支持

| 语言 | 运行方式 | 状态 |
|------|---------|------|
| Python 3.8+ | 子进程执行 | ✅ 完全支持 |
| JavaScript (Node.js) | 子进程执行 | ✅ 完全支持 |
| Go | 子进程执行 | ✅ 完全支持 |
| Rust | 子进程编译 + 执行 | ✅ 完全支持 |

#### 🤖 AI 代码导师

内置智能代码分析引擎，**无需配置任何 API Key** 即可使用：

- **代码审查** — 分析代码质量，给出改进建议
- **解题提示** — 根据题目和当前代码提供思路引导（不会直接给出答案）
- **错误诊断** — 解析运行时错误和编译错误，用自然语言解释原因
- **最佳实践** — 推荐更优雅的写法和性能优化方向

> 💡 AI 导师基于规则引擎工作，完全离线可用。如需更强大的 AI 能力，可配置 OpenAI 或 Anthropic API Key。

#### 📊 进度追踪

- 可视化仪表盘，一目了然掌握学习进度
- 按类别统计完成率
- 按难度分布查看薄弱环节
- 历史提交记录与代码回溯

#### 🏆 成就系统

内置 **10 个成就**，让学习更有动力：

- 🌟 初出茅庐 — 完成第一道题目
- 🔥 十步芳草 — 完成 10 道题目
- 💎 百炼成钢 — 完成 50 道题目
- 🎯 精准打击 — 连续 5 题一次通过
- 🚀 速通达人 — 10 分钟内完成一道中等难度题目
- 🌈 多语言战士 — 用 4 种语言各完成至少 1 题
- 🧠 AI 学徒 — 使用 AI 导师 10 次
- 📝 题库建设者 — 创建 5 道自定义题目
- 🏅 全能选手 — 所有类别至少完成 1 题
- 👑 传奇大师 — 完成所有题目

#### 🎨 自定义挑战

- 支持创建自定义编程题目
- 可设置题目描述、测试用例、参考解答
- 自定义题目与内置题目统一管理
- 适合教师出题、团队内部训练

#### 🌙 暗色主题

专为开发者设计的暗色 UI，减少视觉疲劳：
- 深色背景 + 高对比度文字
- 代码编辑器暗色主题
- 平滑的过渡动画
- 响应式布局，适配各种屏幕尺寸

#### ⚡ 零依赖核心

核心功能**不依赖任何外部服务**：
- 无需数据库服务器（SQLite 文件存储）
- 无需 AI API（内置规则引擎）
- 无需前端构建工具（Vanilla JS）
- 无需反向代理（FastAPI 直接服务静态文件）

---

### 🚀 快速开始

#### 环境要求

| 依赖 | 最低版本 | 用途 | 是否必须 |
|------|---------|------|---------|
| Python | 3.8+ | 后端服务 | ✅ 必须 |
| Node.js | 14+ | JavaScript 题目执行 | 可选 |
| Go | 1.16+ | Go 题目执行 | 可选 |
| Rust | 1.56+ | Rust 题目执行 | 可选 |

> 💡 只需安装你想练习的语言运行时即可。例如，如果你只练习 Python，只需安装 Python 3.8+。

#### 安装步骤

```bash
# 1. 克隆仓库
git clone https://github.com/gitstq/CodeArena.git

# 2. 进入项目目录
cd CodeArena

# 3. 安装 Python 依赖
pip install -r requirements.txt
```

#### 启动服务

```bash
# 方式一：使用启动脚本（推荐）
python run.py

# 方式二：直接使用 uvicorn
python -m uvicorn server.app:app --host 0.0.0.0 --port 8080
```

启动成功后，在浏览器中打开：

```
http://localhost:8080
```

🎉 恭喜！你现在可以开始刷题了。

---

### 📖 详细使用指南

#### 浏览与筛选题目

1. 打开首页，你会看到所有内置挑战的列表
2. 使用顶部的**分类筛选器**按类别过滤题目
3. 使用**难度筛选器**选择适合自己水平的题目
4. 点击题目卡片进入答题界面

#### 编写与运行代码

1. 在代码编辑器中编写你的解答
2. 点击 **「运行代码」** 按钮或按 `Ctrl + Enter` 执行代码
3. 查看输出结果和测试用例通过情况
4. 根据反馈调整代码，直到所有测试用例通过

#### 使用 AI 导师

1. 在答题界面，点击 **「AI 导师」** 按钮
2. 选择你需要的服务类型：
   - **代码审查** — 获取代码质量分析
   - **获取提示** — 获取解题思路（不会直接给出答案）
   - **解释错误** — 如果运行失败，AI 会帮你分析原因
3. AI 分析结果会以卡片形式展示在编辑器下方

#### 追踪学习进度

1. 点击导航栏的 **「进度」** 进入仪表盘
2. 查看总体完成率和各类别分布
3. 回顾历史提交记录
4. 查看已解锁的成就

#### 创建自定义题目

1. 点击导航栏的 **「创建题目」**
2. 填写题目信息：
   - 题目标题和描述
   - 难度等级
   - 支持的编程语言
   - 测试用例（输入 + 预期输出）
   - 参考解答（可选）
3. 点击 **「保存」** 即可

#### 键盘快捷键

| 快捷键 | 功能 |
|--------|------|
| `Ctrl + Enter` | 运行代码 |
| `Ctrl + S` | 保存代码（本地缓存） |
| `Ctrl + /` | 切换注释 |
| `Ctrl + D` | 复制当前行 |
| `Ctrl + Z` | 撤销 |
| `Ctrl + Shift + Z` | 重做 |
| `Tab` | 缩进 |
| `Shift + Tab` | 反缩进 |

---

### 💡 设计思路与迭代规划

#### 设计哲学

CodeArena 的设计遵循以下核心原则：

1. **轻量优于臃肿** — 不引入不必要的框架和依赖，保持项目精简。能用标准库解决的就不用第三方库，能用 Vanilla JS 实现的就不上 React/Vue。

2. **本地优先，隐私至上** — 所有数据存储在本地 SQLite 文件中，代码在本地沙箱中执行。你的代码和学习数据永远不会被发送到第三方服务器（除非你主动配置了外部 AI API）。

3. **渐进增强** — 核心功能（刷题、代码执行、进度追踪）完全离线可用。AI 导师使用内置规则引擎，无需 API Key。如果你需要更强的 AI 能力，可以按需配置外部 API。

4. **开发者体验优先** — 从暗色主题到 Monaco 编辑器，从键盘快捷键到即时反馈，每一个细节都围绕开发者的使用体验来设计。

#### 技术选型理由

| 技术 | 选择理由 |
|------|---------|
| **FastAPI** | 异步高性能、自动生成 API 文档、类型提示友好、开发效率高 |
| **Monaco Editor** | VS Code 同款内核，提供专业级代码编辑体验，微软持续维护 |
| **SQLite** | 零配置、无需数据库服务、单文件存储、适合单用户/小团队场景 |
| **Vanilla JS** | 无需构建步骤、加载速度快、依赖少、维护成本低 |
| **Python** | 生态丰富、开发效率高、子进程管理成熟、AI/ML 生态完善 |

#### 迭代规划

| 版本 | 计划功能 | 预计时间 |
|------|---------|---------|
| **v1.1** | 批量题目导入/导出（JSON 格式）、题目收藏功能 | 近期 |
| **v1.2** | 团队模式、排行榜、协作出题 | 中期 |
| **v1.3** | 集成更多 AI 模型（本地 LLM、Ollama 等） | 中期 |
| **v2.0** | 插件系统、主题定制、国际化完善 | 长期 |

---

### 📦 打包与部署

#### Docker 部署（推荐）

```bash
# 1. 克隆仓库
git clone https://github.com/gitstq/CodeArena.git
cd CodeArena

# 2. 构建 Docker 镜像
docker build -t codearena .

# 3. 运行容器
docker run -d \
  --name codearena \
  -p 8080:8080 \
  -v codearena_data:/app/data \
  codearena
```

#### 手动部署

```bash
# 1. 克隆并安装依赖
git clone https://github.com/gitstq/CodeArena.git
cd CodeArena
pip install -r requirements.txt

# 2. 启动服务
python run.py
```

#### 环境变量

| 变量名 | 说明 | 默认值 |
|--------|------|--------|
| `DATABASE_PATH` | SQLite 数据库文件路径 | `./data/codearena.db` |
| `OPENAI_API_KEY` | OpenAI API 密钥（可选，增强 AI 导师能力） | 无 |
| `ANTHROPIC_API_KEY` | Anthropic API 密钥（可选，增强 AI 导师能力） | 无 |
| `HOST` | 服务监听地址 | `0.0.0.0` |
| `PORT` | 服务监听端口 | `8080` |

> 💡 不配置 API Key 的情况下，AI 导师会使用内置的规则引擎，功能依然可用。

---

### 🤝 贡献指南

我们欢迎任何形式的贡献！无论是提交 Bug 报告、改进文档，还是提交代码 PR。

#### 贡献流程

1. **Fork** 本仓库
2. 创建特性分支：`git checkout -b feature/your-feature-name`
3. 提交更改：`git commit -m "feat: add your feature description"`
4. 推送分支：`git push origin feature/your-feature-name`
5. 提交 **Pull Request**

#### 代码规范

- Python 代码遵循 **PEP 8** 规范
- JavaScript 代码使用 **2 空格缩进**
- 提交信息遵循 **Conventional Commits** 格式
- 添加新功能时请同步更新相关文档

#### 报告问题

如果你发现了 Bug 或有功能建议，请通过 [GitHub Issues](https://github.com/gitstq/CodeArena/issues) 提交，并尽量包含以下信息：

- 问题描述
- 复现步骤
- 期望行为
- 实际行为
- 运行环境（操作系统、Python 版本等）

---

### 📄 开源协议

本项目基于 **MIT License** 开源。

```
MIT License

Copyright (c) 2024 LobsterDev (gitstq)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

### 🙏 致谢

- **[Monaco Editor](https://microsoft.github.io/monaco-editor/)** — 微软开源的代码编辑器内核，为 CodeArena 提供专业级编辑体验
- **[FastAPI](https://fastapi.tiangolo.com/)** — 现代高性能 Python Web 框架
- **[LeetCode](https://leetcode.com/)**、**[HackerRank](https://www.hackerrank.com/)**、**[Exercism](https://exercism.org/)** — 灵感来源，致敬这些优秀的编程练习平台

---

<div align="center">

**用代码竞技，在挑战中成长。**

Made with ❤️ by [LobsterDev](https://github.com/gitstq)

</div>

---

## 繁體中文

### 🎉 專案介紹

**CodeArena** 是一款完全自主研發的輕量級互動式程式設計挑戰平台，內建 AI 程式碼導師功能。無論你是程式設計新手想要系統練習，還是資深開發者希望保持手感，CodeArena 都能為你提供一個乾淨、高效、無需複雜配置的刷題環境。

#### 核心價值

- **開箱即用** — 克隆倉庫、安裝依賴、啟動服務，三步即可開始刷題，無需註冊帳號、無需聯網驗證
- **AI 驅動學習** — 內建基於規則的智慧程式碼分析引擎，無需配置任何 API Key 即可獲得程式碼審查、解題提示和錯誤診斷
- **多語言支援** — 支援 Python、JavaScript、Go、Rust 四種主流程式設計語言，一套平台涵蓋多個技術棧
- **隱私優先** — 所有資料本地儲存，程式碼在本地沙箱中執行，你的程式碼始終屬於你自己

#### 解決的痛點

| 痛點 | CodeArena 的方案 |
|------|-----------------|
| 線上刷題平台需要註冊登入、廣告干擾 | 零註冊、零廣告、純本地部署 |
| 搭建本地刷題環境配置複雜 | `pip install` + `python run.py`，兩行指令搞定 |
| 現有平台 AI 功能依賴付費 API | 內建規則引擎，無需 API Key 即可使用 AI 導師 |
| 刷題平台功能臃腫、載入緩慢 | 輕量架構，SQLite 儲存，Vanilla JS 前端，秒級回應 |
| 無法自訂題目 | 支援建立自訂挑戰，打造個人題庫 |

#### 與其他平台的區別

CodeArena 不是又一個 LeetCode 克隆。它是一個**為個人開發者設計的私有程式設計練習場**——強調輕量、隱私和可自訂性。你可以把它部署在本地、部署在私有伺服器上，甚至隨身攜帶在隨身碟裡。

---

### ✨ 核心特性

#### 🧩 55+ 內建程式設計挑戰

涵蓋 **8 大類別**的 55 道精選題目：

- 🟢 **入門基礎** — 變數、迴圈、條件判斷等基礎語法練習
- 🟡 **陣列與字串** — 常見資料結構操作與演算法
- 🔵 **雜湊與集合** — 高效查找與去重技巧
- 🟣 **鏈結串列** — 指標操作與鏈式結構
- 🔴 **堆疊與佇列** — LIFO/FIFO 資料結構應用
- 🟠 **樹與圖** — 層次遍歷、深度優先、廣度優先
- 🟤 **動態規劃** — 經典 DP 問題與狀態轉移
- ⚫ **排序與搜尋** — 排序演算法與二分搜尋

每道題目均包含：題目描述、範例輸入輸出、參考解答、難度等級標籤。

#### 💻 線上程式碼編輯器

基於 **Monaco Editor**（VS Code 同款編輯器核心）打造：

- 語法高亮（支援 Python / JavaScript / Go / Rust）
- 智慧程式碼補全與參數提示
- 括號匹配與自動縮排
- 多游標編輯
- 迷你地圖導航
- 可調節字體大小

#### 🌐 多語言支援

| 語言 | 執行方式 | 狀態 |
|------|---------|------|
| Python 3.8+ | 子程序執行 | ✅ 完全支援 |
| JavaScript (Node.js) | 子程序執行 | ✅ 完全支援 |
| Go | 子程序執行 | ✅ 完全支援 |
| Rust | 子程序編譯 + 執行 | ✅ 完全支援 |

#### 🤖 AI 程式碼導師

內建智慧程式碼分析引擎，**無需配置任何 API Key** 即可使用：

- **程式碼審查** — 分析程式碼品質，給出改進建議
- **解題提示** — 根據題目和當前程式碼提供思路引導（不會直接給出答案）
- **錯誤診斷** — 解析執行時錯誤和編譯錯誤，用自然語言解釋原因
- **最佳實踐** — 推薦更優雅的寫法和效能優化方向

> 💡 AI 導師基於規則引擎運作，完全離線可用。如需更強大的 AI 能力，可配置 OpenAI 或 Anthropic API Key。

#### 📊 進度追蹤

- 視覺化儀表板，一目了然掌握學習進度
- 按類別統計完成率
- 按難度分佈查看薄弱環節
- 歷史提交記錄與程式碼回溯

#### 🏆 成就系統

內建 **10 個成就**，讓學習更有動力：

- 🌟 初出茅廬 — 完成第一道題目
- 🔥 十步芳草 — 完成 10 道題目
- 💎 百鍊成鋼 — 完成 50 道題目
- 🎯 精準打擊 — 連續 5 題一次通過
- 🚀 速通達人 — 10 分鐘內完成一道中等難度題目
- 🌈 多語言戰士 — 用 4 種語言各完成至少 1 題
- 🧠 AI 學徒 — 使用 AI 導師 10 次
- 📝 題庫建設者 — 建立 5 道自訂題目
- 🏅 全能選手 — 所有類別至少完成 1 題
- 👑 傳奇大師 — 完成所有題目

#### 🎨 自訂挑戰

- 支援建立自訂程式設計題目
- 可設定題目描述、測試案例、參考解答
- 自訂題目與內建題目統一管理
- 適合教師出題、團隊內部訓練

#### 🌙 暗色主題

專為開發者設計的暗色 UI，減少視覺疲勞：
- 深色背景 + 高對比度文字
- 程式碼編輯器暗色主題
- 平滑的過渡動畫
- 響應式佈局，適配各種螢幕尺寸

#### ⚡ 零依賴核心

核心功能**不依賴任何外部服務**：
- 無需資料庫伺服器（SQLite 檔案儲存）
- 無需 AI API（內建規則引擎）
- 無需前端建置工具（Vanilla JS）
- 無需反向代理（FastAPI 直接服務靜態檔案）

---

### 🚀 快速開始

#### 環境要求

| 依賴 | 最低版本 | 用途 | 是否必須 |
|------|---------|------|---------|
| Python | 3.8+ | 後端服務 | ✅ 必須 |
| Node.js | 14+ | JavaScript 題目執行 | 可選 |
| Go | 1.16+ | Go 題目執行 | 可選 |
| Rust | 1.56+ | Rust 題目執行 | 可選 |

> 💡 只需安裝你想練習的語言執行環境即可。例如，如果你只練習 Python，只需安裝 Python 3.8+。

#### 安裝步驟

```bash
# 1. 克隆倉庫
git clone https://github.com/gitstq/CodeArena.git

# 2. 進入專案目錄
cd CodeArena

# 3. 安裝 Python 依賴
pip install -r requirements.txt
```

#### 啟動服務

```bash
# 方式一：使用啟動腳本（推薦）
python run.py

# 方式二：直接使用 uvicorn
python -m uvicorn server.app:app --host 0.0.0.0 --port 8080
```

啟動成功後，在瀏覽器中開啟：

```
http://localhost:8080
```

🎉 恭喜！你現在可以開始刷題了。

---

### 📖 詳細使用指南

#### 瀏覽與篩選題目

1. 開啟首頁，你會看到所有內建挑戰的列表
2. 使用頂部的**分類篩選器**按類別過濾題目
3. 使用**難度篩選器**選擇適合自己水平的題目
4. 點擊題目卡片進入答題介面

#### 編寫與執行程式碼

1. 在程式碼編輯器中編寫你的解答
2. 點擊 **「執行程式碼」** 按鈕或按 `Ctrl + Enter` 執行程式碼
3. 查看輸出結果和測試案例通過情況
4. 根據回饋調整程式碼，直到所有測試案例通過

#### 使用 AI 導師

1. 在答題介面，點擊 **「AI 導師」** 按鈕
2. 選擇你需要的服務類型：
   - **程式碼審查** — 取得程式碼品質分析
   - **取得提示** — 取得解題思路（不會直接給出答案）
   - **解釋錯誤** — 如果執行失敗，AI 會幫你分析原因
3. AI 分析結果會以卡片形式展示在編輯器下方

#### 追蹤學習進度

1. 點擊導覽列的 **「進度」** 進入儀表板
2. 查看總體完成率和各類別分佈
3. 回顧歷史提交記錄
4. 查看已解鎖的成就

#### 建立自訂題目

1. 點擊導覽列的 **「建立題目」**
2. 填寫題目資訊：
   - 題目標題和描述
   - 難度等級
   - 支援的程式設計語言
   - 測試案例（輸入 + 預期輸出）
   - 參考解答（可選）
3. 點擊 **「儲存」** 即可

#### 鍵盤快捷鍵

| 快捷鍵 | 功能 |
|--------|------|
| `Ctrl + Enter` | 執行程式碼 |
| `Ctrl + S` | 儲存程式碼（本地快取） |
| `Ctrl + /` | 切換註解 |
| `Ctrl + D` | 複製當前行 |
| `Ctrl + Z` | 復原 |
| `Ctrl + Shift + Z` | 重做 |
| `Tab` | 縮排 |
| `Shift + Tab` | 反縮排 |

---

### 💡 設計思路與迭代規劃

#### 設計哲學

CodeArena 的設計遵循以下核心原則：

1. **輕量優於臃腫** — 不引入不必要的框架和依賴，保持專案精簡。能用標準函式庫解決的就不用第三方函式庫，能用 Vanilla JS 實現的就不上 React/Vue。

2. **本地優先，隱私至上** — 所有資料儲存在本地 SQLite 檔案中，程式碼在本地沙箱中執行。你的程式碼和學習資料永遠不會被傳送到第三方伺服器（除非你主動配置了外部 AI API）。

3. **漸進增強** — 核心功能（刷題、程式碼執行、進度追蹤）完全離線可用。AI 導師使用內建規則引擎，無需 API Key。如果你需要更強的 AI 能力，可以按需配置外部 API。

4. **開發者體驗優先** — 從暗色主題到 Monaco 編輯器，從鍵盤快捷鍵到即時回饋，每一個細節都圍繞開發者的使用體驗來設計。

#### 技術選型理由

| 技術 | 選擇理由 |
|------|---------|
| **FastAPI** | 非同步高效能、自動產生 API 文件、型別提示友善、開發效率高 |
| **Monaco Editor** | VS Code 同款核心，提供專業級程式碼編輯體驗，微軟持續維護 |
| **SQLite** | 零配置、無需資料庫服務、單檔案儲存、適合單使用者/小團隊場景 |
| **Vanilla JS** | 無需建置步驟、載入速度快、依賴少、維護成本低 |
| **Python** | 生態豐富、開發效率高、子程序管理成熟、AI/ML 生態完善 |

#### 迭代規劃

| 版本 | 計劃功能 | 預計時間 |
|------|---------|---------|
| **v1.1** | 批次題目匯入/匯出（JSON 格式）、題目收藏功能 | 近期 |
| **v1.2** | 團隊模式、排行榜、協作出題 | 中期 |
| **v1.3** | 整合更多 AI 模型（本地 LLM、Ollama 等） | 中期 |
| **v2.0** | 外掛系統、主題自訂、國際化完善 | 長期 |

---

### 📦 打包與部署

#### Docker 部署（推薦）

```bash
# 1. 克隆倉庫
git clone https://github.com/gitstq/CodeArena.git
cd CodeArena

# 2. 建置 Docker 映像檔
docker build -t codearena .

# 3. 執行容器
docker run -d \
  --name codearena \
  -p 8080:8080 \
  -v codearena_data:/app/data \
  codearena
```

#### 手動部署

```bash
# 1. 克隆並安裝依賴
git clone https://github.com/gitstq/CodeArena.git
cd CodeArena
pip install -r requirements.txt

# 2. 啟動服務
python run.py
```

#### 環境變數

| 變數名 | 說明 | 預設值 |
|--------|------|--------|
| `DATABASE_PATH` | SQLite 資料庫檔案路徑 | `./data/codearena.db` |
| `OPENAI_API_KEY` | OpenAI API 金鑰（可選，增強 AI 導師能力） | 無 |
| `ANTHROPIC_API_KEY` | Anthropic API 金鑰（可選，增強 AI 導師能力） | 無 |
| `HOST` | 服務監聽位址 | `0.0.0.0` |
| `PORT` | 服務監聽連接埠 | `8080` |

> 💡 不配置 API Key 的情況下，AI 導師會使用內建的規則引擎，功能依然可用。

---

### 🤝 貢獻指南

我們歡迎任何形式的貢獻！無論是提交 Bug 回報、改進文件，還是提交程式碼 PR。

#### 貢獻流程

1. **Fork** 本倉庫
2. 建立特性分支：`git checkout -b feature/your-feature-name`
3. 提交變更：`git commit -m "feat: add your feature description"`
4. 推送分支：`git push origin feature/your-feature-name`
5. 提交 **Pull Request**

#### 程式碼規範

- Python 程式碼遵循 **PEP 8** 規範
- JavaScript 程式碼使用 **2 空格縮排**
- 提交資訊遵循 **Conventional Commits** 格式
- 新增功能時請同步更新相關文件

#### 回報問題

如果你發現了 Bug 或有功能建議，請透過 [GitHub Issues](https://github.com/gitstq/CodeArena/issues) 提交，並盡量包含以下資訊：

- 問題描述
- 重現步驟
- 預期行為
- 實際行為
- 執行環境（作業系統、Python 版本等）

---

### 📄 開源協議

本專案基於 **MIT License** 開源。

```
MIT License

Copyright (c) 2024 LobsterDev (gitstq)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

### 🙏 致謝

- **[Monaco Editor](https://microsoft.github.io/monaco-editor/)** — 微軟開源的程式碼編輯器核心，為 CodeArena 提供專業級編輯體驗
- **[FastAPI](https://fastapi.tiangolo.com/)** — 現代高效能 Python Web 框架
- **[LeetCode](https://leetcode.com/)**、**[HackerRank](https://www.hackerrank.com/)**、**[Exercism](https://exercism.org/)** — 靈感來源，致敬這些優秀的程式設計練習平台

---

<div align="center">

**用程式碼競技，在挑戰中成長。**

Made with ❤️ by [LobsterDev](https://github.com/gitstq)

</div>

---

## English

### 🎉 Project Introduction

**CodeArena** is a fully self-developed, lightweight interactive coding challenge platform with a built-in AI Code Mentor. Whether you are a beginner looking to practice systematically or an experienced developer wanting to stay sharp, CodeArena provides a clean, efficient, zero-config environment for solving coding problems.

#### Core Value Proposition

- **Ready to Use** — Clone the repo, install dependencies, start the server, and you are good to go. No sign-up, no online authentication required.
- **AI-Powered Learning** — Built-in rule-based intelligent code analysis engine provides code reviews, hints, and error diagnostics without requiring any API Key.
- **Multi-Language Support** — Supports Python, JavaScript, Go, and Rust, covering multiple tech stacks in a single platform.
- **Privacy First** — All data is stored locally, and code runs in a local sandbox. Your code always belongs to you.

#### Pain Points Solved

| Pain Point | CodeArena's Solution |
|------------|---------------------|
| Online platforms require sign-up and serve ads | Zero registration, zero ads, fully local deployment |
| Setting up a local practice environment is complex | `pip install` + `python run.py`, two commands and you are done |
| Existing platforms' AI features require paid APIs | Built-in rule engine, AI Mentor works without any API Key |
| Popular platforms are bloated and slow to load | Lightweight architecture, SQLite storage, Vanilla JS frontend, instant response |
| No way to create custom problems | Supports custom challenge creation, build your own problem set |

#### What Makes It Different

CodeArena is not just another LeetCode clone. It is a **private coding practice ground designed for individual developers** — emphasizing lightweight design, privacy, and customizability. Deploy it locally, on a private server, or even carry it on a USB drive.

---

### ✨ Core Features

#### 🧩 55+ Built-in Coding Challenges

Covering **8 categories** with 55 carefully curated problems:

- 🟢 **Beginner Basics** — Variables, loops, conditionals, and fundamental syntax practice
- 🟡 **Arrays & Strings** — Common data structure operations and algorithms
- 🔵 **Hash & Sets** — Efficient lookups and deduplication techniques
- 🟣 **Linked Lists** — Pointer manipulation and chain structures
- 🔴 **Stacks & Queues** — LIFO/FIFO data structure applications
- 🟠 **Trees & Graphs** — Level-order traversal, DFS, BFS
- 🟤 **Dynamic Programming** — Classic DP problems and state transitions
- ⚫ **Sorting & Searching** — Sorting algorithms and binary search

Every problem includes: problem description, example input/output, reference solution, and difficulty level tags.

#### 💻 Online Code Editor

Powered by **Monaco Editor** (the same engine behind VS Code):

- Syntax highlighting (Python / JavaScript / Go / Rust)
- Intelligent code completion and parameter hints
- Bracket matching and auto-indentation
- Multi-cursor editing
- Minimap navigation
- Adjustable font size

#### 🌐 Multi-Language Support

| Language | Execution Method | Status |
|----------|-----------------|--------|
| Python 3.8+ | Subprocess execution | ✅ Fully Supported |
| JavaScript (Node.js) | Subprocess execution | ✅ Fully Supported |
| Go | Subprocess execution | ✅ Fully Supported |
| Rust | Subprocess compile + execution | ✅ Fully Supported |

#### 🤖 AI Code Mentor

Built-in intelligent code analysis engine that works **without any API Key configuration**:

- **Code Review** — Analyzes code quality and provides improvement suggestions
- **Hints** — Offers guided problem-solving approaches based on the challenge and your current code (without giving away the answer)
- **Error Diagnosis** — Parses runtime and compilation errors, explaining them in natural language
- **Best Practices** — Recommends more elegant patterns and performance optimizations

> 💡 The AI Mentor runs on a rule-based engine and works completely offline. For more powerful AI capabilities, you can optionally configure an OpenAI or Anthropic API Key.

#### 📊 Progress Tracking

- Visual dashboard to monitor your learning progress at a glance
- Completion rate statistics by category
- Difficulty distribution analysis to identify weak areas
- Historical submission records with code rollback

#### 🏆 Achievement System

**10 built-in achievements** to keep you motivated:

- 🌟 **First Steps** — Complete your first challenge
- 🔥 **Getting Warmed Up** — Complete 10 challenges
- 💎 **Battle-Hardened** — Complete 50 challenges
- 🎯 **Precision Striker** — Pass 5 challenges in a row on the first attempt
- 🚀 **Speed Runner** — Complete a medium challenge within 10 minutes
- 🌈 **Polyglot Warrior** — Complete at least 1 challenge in all 4 languages
- 🧠 **AI Apprentice** — Use the AI Mentor 10 times
- 📝 **Problem Architect** — Create 5 custom challenges
- 🏅 **Well-Rounded** — Complete at least 1 challenge in every category
- 👑 **Legendary Master** — Complete all challenges

#### 🎨 Custom Challenges

- Create your own custom coding problems
- Set problem descriptions, test cases, and reference solutions
- Custom challenges are managed alongside built-in challenges
- Perfect for teachers creating assignments or internal team training

#### 🌙 Dark Theme

Developer-friendly dark UI designed to reduce eye strain:
- Dark background with high-contrast text
- Dark theme for the code editor
- Smooth transition animations
- Responsive layout that adapts to any screen size

#### ⚡ Zero External Dependencies

Core functionality requires **no external services**:
- No database server needed (SQLite file storage)
- No AI API needed (built-in rule engine)
- No frontend build tools needed (Vanilla JS)
- No reverse proxy needed (FastAPI serves static files directly)

---

### 🚀 Quick Start

#### Prerequisites

| Dependency | Minimum Version | Purpose | Required |
|------------|----------------|---------|----------|
| Python | 3.8+ | Backend server | ✅ Yes |
| Node.js | 14+ | JavaScript challenge execution | Optional |
| Go | 1.16+ | Go challenge execution | Optional |
| Rust | 1.56+ | Rust challenge execution | Optional |

> 💡 You only need to install the runtime for the language(s) you want to practice. For example, if you only plan to practice Python, just install Python 3.8+.

#### Installation

```bash
# 1. Clone the repository
git clone https://github.com/gitstq/CodeArena.git

# 2. Navigate to the project directory
cd CodeArena

# 3. Install Python dependencies
pip install -r requirements.txt
```

#### Start the Server

```bash
# Option 1: Using the startup script (recommended)
python run.py

# Option 2: Using uvicorn directly
python -m uvicorn server.app:app --host 0.0.0.0 --port 8080
```

Once the server is running, open your browser and navigate to:

```
http://localhost:8080
```

🎉 Congratulations! You are ready to start solving challenges.

---

### 📖 Usage Guide

#### Browsing and Filtering Challenges

1. On the homepage, you will see a list of all built-in challenges
2. Use the **category filter** at the top to filter by category
3. Use the **difficulty filter** to select challenges matching your skill level
4. Click on a challenge card to enter the coding interface

#### Writing and Running Code

1. Write your solution in the code editor
2. Click the **"Run Code"** button or press `Ctrl + Enter` to execute your code
3. Review the output and test case results
4. Adjust your code based on the feedback until all test cases pass

#### Using the AI Mentor

1. In the challenge interface, click the **"AI Mentor"** button
2. Choose the service you need:
   - **Code Review** — Get a code quality analysis
   - **Get Hints** — Receive guided problem-solving approaches (without revealing the answer)
   - **Explain Errors** — If your code fails, the AI will analyze the cause
3. AI analysis results are displayed as cards below the editor

#### Tracking Your Progress

1. Click **"Progress"** in the navigation bar to open the dashboard
2. View your overall completion rate and category breakdown
3. Review historical submission records
4. Check your unlocked achievements

#### Creating Custom Challenges

1. Click **"Create Challenge"** in the navigation bar
2. Fill in the challenge details:
   - Title and description
   - Difficulty level
   - Supported programming languages
   - Test cases (input + expected output)
   - Reference solution (optional)
3. Click **"Save"** to create the challenge

#### Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl + Enter` | Run code |
| `Ctrl + S` | Save code (local cache) |
| `Ctrl + /` | Toggle comment |
| `Ctrl + D` | Duplicate current line |
| `Ctrl + Z` | Undo |
| `Ctrl + Shift + Z` | Redo |
| `Tab` | Indent |
| `Shift + Tab` | Outdent |

---

### 💡 Design Philosophy & Roadmap

#### Design Philosophy

CodeArena is built on the following core principles:

1. **Lightweight Over Bloated** — No unnecessary frameworks or dependencies. If the standard library can do it, we skip the third-party package. If Vanilla JS can handle it, we skip React/Vue.

2. **Local-First, Privacy-Respecting** — All data is stored in a local SQLite file, and code runs in a local sandbox. Your code and learning data are never sent to third-party servers (unless you explicitly configure an external AI API).

3. **Progressive Enhancement** — Core features (challenges, code execution, progress tracking) work fully offline. The AI Mentor uses a built-in rule engine that requires no API Key. If you need more powerful AI capabilities, you can configure external APIs on demand.

4. **Developer Experience First** — From the dark theme to the Monaco Editor, from keyboard shortcuts to instant feedback, every detail is designed around the developer experience.

#### Tech Stack Choices

| Technology | Why We Chose It |
|------------|----------------|
| **FastAPI** | Async and high-performance, auto-generated API docs, type-hint friendly, high development velocity |
| **Monaco Editor** | VS Code's editor engine, professional-grade editing experience, actively maintained by Microsoft |
| **SQLite** | Zero-config, no database server needed, single-file storage, ideal for single-user/small-team scenarios |
| **Vanilla JS** | No build step, fast loading, minimal dependencies, low maintenance cost |
| **Python** | Rich ecosystem, high development efficiency, mature subprocess management, comprehensive AI/ML ecosystem |

#### Roadmap

| Version | Planned Features | Timeline |
|---------|-----------------|----------|
| **v1.1** | Batch challenge import/export (JSON format), challenge bookmarks | Near-term |
| **v1.2** | Team mode, leaderboards, collaborative problem creation | Mid-term |
| **v1.3** | Integration with more AI models (local LLMs, Ollama, etc.) | Mid-term |
| **v2.0** | Plugin system, theme customization, full i18n support | Long-term |

---

### 📦 Deployment

#### Docker Deployment (Recommended)

```bash
# 1. Clone the repository
git clone https://github.com/gitstq/CodeArena.git
cd CodeArena

# 2. Build the Docker image
docker build -t codearena .

# 3. Run the container
docker run -d \
  --name codearena \
  -p 8080:8080 \
  -v codearena_data:/app/data \
  codearena
```

#### Manual Deployment

```bash
# 1. Clone and install dependencies
git clone https://github.com/gitstq/CodeArena.git
cd CodeArena
pip install -r requirements.txt

# 2. Start the server
python run.py
```

#### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_PATH` | SQLite database file path | `./data/codearena.db` |
| `OPENAI_API_KEY` | OpenAI API key (optional, enhances AI Mentor) | None |
| `ANTHROPIC_API_KEY` | Anthropic API key (optional, enhances AI Mentor) | None |
| `HOST` | Server listen address | `0.0.0.0` |
| `PORT` | Server listen port | `8080` |

> 💡 Without configuring an API Key, the AI Mentor will use the built-in rule engine and remain fully functional.

---

### 🤝 Contributing

We welcome contributions of all kinds! Whether it is a bug report, documentation improvement, or a code pull request.

#### Contribution Workflow

1. **Fork** this repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Commit your changes: `git commit -m "feat: add your feature description"`
4. Push the branch: `git push origin feature/your-feature-name`
5. Submit a **Pull Request**

#### Code Style Guidelines

- Python code follows **PEP 8** conventions
- JavaScript code uses **2-space indentation**
- Commit messages follow the **Conventional Commits** format
- Please update relevant documentation when adding new features

#### Reporting Issues

If you find a bug or have a feature suggestion, please file it via [GitHub Issues](https://github.com/gitstq/CodeArena/issues) and include the following information when possible:

- Problem description
- Steps to reproduce
- Expected behavior
- Actual behavior
- Runtime environment (OS, Python version, etc.)

---

### 📄 License

This project is licensed under the **MIT License**.

```
MIT License

Copyright (c) 2024 LobsterDev (gitstq)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

### 🙏 Acknowledgements

- **[Monaco Editor](https://microsoft.github.io/monaco-editor/)** — Microsoft's open-source code editor engine, powering CodeArena's professional editing experience
- **[FastAPI](https://fastapi.tiangolo.com/)** — Modern high-performance Python web framework
- **[LeetCode](https://leetcode.com/)**, **[HackerRank](https://www.hackerrank.com/)**, **[Exercism](https://exercism.org/)** — Sources of inspiration, paying tribute to these excellent coding practice platforms

---

<div align="center">

**Compete with code. Grow through challenges.**

Made with ❤️ by [LobsterDev](https://github.com/gitstq)

</div>
