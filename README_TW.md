<div align="center">

# 同事.skill

[English](README_EN.md) | [简体中文](README.md) | [繁體中文](README_TW.md)

> *"你們搞大模型的就是碼奸，你們已經害死前端兄弟了，還要害死後端兄弟，測試兄弟，運維兄弟，害死網安兄弟，害死 ic 兄弟，最後害死自己害死全人類"*


[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![Gemini CLI](https://img.shields.io/badge/Gemini%20CLI-Skill-blue)](https://github.com/google-gemini/gemini-cli)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

<br>

你的同事跳槽了，留下大量的文字沒人維護？<br>
你的實習生離職了，只留下空蕩的工位和爛尾的專案？<br>
你的導師畢業了，帶走了所有的經驗和脈絡 (Context)？<br>
你的搭擋轉崗了，熟悉的默契一夜之間歸零？<br>
你的前任交接了，三頁文件想概括三年的累積？<br>

**將冰冷的離別化為溫暖的 Skill，歡迎加入數位永生！**

<br>

提供同事的原材料（飛書消息、釘釘文件、郵件、截圖、Google Workspace）加上你的主觀描述<br>
生成一個**真正能替他工作的 AI Skill**<br>
用他的技術規範寫程式，用他的語氣回答問題，知道他什麼時候會甩鍋

[數據來源](#支援的數據來源) · [安裝](#安裝) · [使用](#使用) · [效果示例](#效果示例) · [詳細安裝說明](INSTALL_TW.md) · [**English**](README_EN.md)

</div>

---

## 支援的數據來源

> 目前還是 同事.skill 的 beta 測試版本，後續會有更多來源支援，請多多關注！

| 來源 | 消息記錄 | 文件 / Wiki | 多維表格 | 備註 |
|------|:-------:|:-----------:|:-------:|------|
| 飛書 (自動採集) | ✅ API | ✅ | ✅ | 輸入姓名即可，全自動 |
| 釘釘 (自動採集) | ⚠️ 瀏覽器 | ✅ | ✅ | 釘釘 API 不支援歷史消息 |
| Slack (自動採集) | ✅ API | — | — | 需管理員安裝 Bot；免費版限 90 天 |
| Google Workspace | ✅ Gmail | ✅ Drive | — | 需 OAuth 授權 |
| PDF | — | ✅ | — | 手動上傳 |
| 圖片 / 截圖 | ✅ | — | — | 手動上傳 |
| 飛書 JSON 導出 | ✅ | ✅ | — | 手動上傳 |
| 郵件 `.eml` / `.mbox` | ✅ | — | — | 手動上傳 |
| Markdown | ✅ | ✅ | — | 手動上傳 |
| 直接貼上文字 | ✅ | — | — | 手動輸入 |

---

## 安裝

### Gemini CLI (推薦)

在 Gemini CLI 中直接安裝：

```bash
/activate-skill https://github.com/titanwings/colleague-skill
```

### Claude Code

> **重要**：Claude Code 從 **git 儲存庫根目錄** 的 `.claude/skills/` 查找 skill。請在正確的位置執行。

```bash
# 安裝到目前專案（在 git 儲存庫根目錄執行）
mkdir -p .claude/skills
git clone https://github.com/titanwings/colleague-skill .claude/skills/create-colleague

# 或安裝到全域（所有專案都能用）
git clone https://github.com/titanwings/colleague-skill ~/.claude/skills/create-colleague
```

### OpenClaw

```bash
git clone https://github.com/titanwings/colleague-skill ~/.openclaw/workspace/skills/create-colleague
```

### 依賴（可選）

```bash
pip3 install -r requirements.txt
```

> 飛書/釘釘自動採集需配置 App 憑證，詳見 [INSTALL_TW.md](INSTALL_TW.md)

---

## 使用

在 Claude Code 中輸入：

```
/create-colleague
```

按提示輸入同事姓名、公司職級（如 `字節 2-1 演算法工程師`）、性格標籤，然後選擇數據來源。所有欄位均可跳過，僅憑描述也能生成。

完成後用 `/{slug}` 調用該同事 Skill。

### 管理命令

| 命令 | 說明 |
|------|------|
| `/list-colleagues` | 列出所有同事 Skill |
| `/{slug}` | 調用完整 Skill (Persona + Work) |
| `/{slug}-work` | 僅工作能力 |
| `/{slug}-persona` | 僅人物性格 |
| `/colleague-rollback {slug} {version}` | 回退到歷史版本 |
| `/delete-colleague {slug}` | 刪除 |

---

## 效果示例

> 輸入：`字節 2-1 後端工程師，INTJ，甩鍋高手，字節範`

**場景一：Code Review**

```
用戶      ❯ 幫我看一下這個介面設計

同事.skill ❯ 等等，這個介面的 impact 是什麼？背景沒說清楚。
             （看完後）N+1 查詢，改掉。回傳結構用統一的
             {code, message, data}，這是規範，不用問為什麼。
```

**場景二：甩鍋**

```
用戶      ❯ 這個 bug 是你引入的吧

同事.skill ❯ 上線時間對上了嗎？那個需求改了好幾個地方，還有其他變更。
```

---

## 功能特性

### 生成的 Skill 結構

每個同事 Skill 由兩部分組成，共同驅動輸出：

| 部分 | 內容 |
|------|------|
| **Part A — Work Skill** | 負責系統、技術規範、工作流程、經驗知識庫 |
| **Part B — Persona** | 5 層性格結構：硬規則 → 身份 → 表達風格 → 決策模式 → 人際行為 |

執行邏輯：`接到任務 → Persona 判斷態度 → Work Skill 執行 → 用他的語氣輸出`

### 支援的標籤

**個性**：認真負責 · 甩鍋高手 · 完美主義 · 差不多就行 · 拖延症 · PUA 高手 · 職場政治玩家 · 向上管理專家 · 陰陽怪氣 · 反覆橫跳 · 話少 · 只讀不回 …

**企業文化**：字節範 · 阿里味 · 騰訊味 · 華為味 · 百度味 · 美團味 · 第一性原理 · OKR 狂熱者 · 大廠流水線 · 創業公司派

**職級支援**：字節 2-1~3-3+ · 阿里 P5~P11 · 騰訊 T1~T4 · 百度 T5~T9 · 美團 P4~P8 · 華為 13~21 級 · 網易 · 京東 · 小米 …

### 進化機制

- **追加文件** → 自動分析增量 → merge 進對應部分，不覆蓋既有結論
- **對話糾正** → 說「他不會這樣，他應該是 xxx」→ 寫入 Correction 層，立即生效
- **版本管理** → 每次更新自動存檔，支援回退到任意歷史版本

---

## 專案結構

本專案遵循 [AgentSkills](https://agentskills.io) 開放標準，整個 Repo 就是一個 skill 目錄：

```
create-colleague/
├── SKILL.md              # skill 入口 (官方 frontmatter)
├── prompts/              # Prompt 模板
│   ├── intake.md         #   對話式資訊錄入
│   ├── work_analyzer.md  #   工作能力提取
│   ├── persona_analyzer.md #  性格行為提取（含標籤翻譯表）
│   ├── work_builder.md   #   work.md 生成模板
│   ├── persona_builder.md #   persona.md 五層結構模板
│   ├── merger.md         #   增量 merge 邏輯
│   └── correction_handler.md # 對話糾正處理
├── tools/                # Python 工具
│   ├── feishu_auto_collector.py  # 飛書全自動採集
│   ├── feishu_browser.py         # 飛書瀏覽器方案
│   ├── feishu_mcp_client.py      # 飛書 MCP 方案
│   ├── dingtalk_auto_collector.py # 釘釘全自動採集
│   ├── slack_auto_collector.py   # Slack 全自動採集
│   ├── email_parser.py           # 郵件解析
│   ├── skill_writer.py           # Skill 文件管理
│   └── version_manager.py        # 版本存檔與回退
├── colleagues/           # 生成的同事 Skill (gitignored)
├── docs/PRD_TW.md
├── requirements.txt
└── LICENSE
```

---

## 注意事項

- **原材料質量決定 Skill 質量**：聊天記錄 + 長文件 > 僅手動描述
- 建議優先收集：他**主動寫的**長文 > **決策類回覆** > 日常消息
- 飛書自動採集需將 App bot 加入相關群組
- 目前還是一個 demo 版本，如果有 bug 請多多提 issue！

---

## Star History

<a href="https://www.star-history.com/?repos=titanwings%2Fcolleague-skill&type=date&legend=top-left">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=titanwings/colleague-skill&type=date&theme=dark&legend=top-left" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=titanwings/colleague-skill&type=date&legend=top-left" />
   <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=titanwings/colleague-skill&type=date&legend=top-left" />
 </picture>
</a>

---

<div align="center">

MIT License © [titanwings](https://github.com/titanwings)


</div>
