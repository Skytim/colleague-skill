# 同事.skill 安裝說明

---

## 選擇你的平台

### A. Claude Code（推薦）

本專案遵循官方 [AgentSkills](https://agentskills.io) 標準，整個 Repo 就是 skill 目錄。複製到 Claude skills 目錄即可：

```bash
# ⚠️ 必須在 git 儲存庫根目錄執行！
cd $(git rev-parse --show-toplevel)

# 方式 1：安裝到目前專案
mkdir -p .claude/skills
git clone https://github.com/titanwings/colleague-skill .claude/skills/create-colleague

# 方式 2：安裝到全域（所有專案都能用）
git clone https://github.com/titanwings/colleague-skill ~/.claude/skills/create-colleague
```

然後在 Claude Code 中說 `/create-colleague` 即可啟動。

生成的同事 Skill 預設寫入 `./colleagues/` 目錄。

---

### B. OpenClaw

```bash
# 複製到 OpenClaw 的 skills 目錄
git clone https://github.com/titanwings/colleague-skill ~/.openclaw/workspace/skills/create-colleague
```

重啟 OpenClaw session，說 `/create-colleague` 啟動。

---

## 依賴安裝

```bash
# 基礎（Python 3.9+）
pip3 install pypinyin        # 中文姓名轉拼音 slug（可選但推薦）

# 飛書瀏覽器方案（內部文件/需要登入權限的文件）
pip3 install playwright
playwright install chromium  # 僅需安裝 chromium，不需要完整 Chrome

# 飛書 MCP 方案（公司授權文件，透過 App Token 讀取）
npm install -g feishu-mcp    # 需要 Node.js 16+

# 其他格式支援（可選）
pip3 install python-docx     # Word .docx 轉文本
pip3 install openpyxl        # Excel .xlsx 轉 CSV
```

### 平台方案選擇指南

| 場景 | 推薦方案 |
|------|---------|
| 飛書用戶，有 App 權限 | `feishu_auto_collector.py` |
| 飛書內部文件（無 App 權限）| `feishu_browser.py` |
| 飛書手動指定連結 | `feishu_mcp_client.py` |
| 釘釘用戶 | `dingtalk_auto_collector.py` |
| 釘釘消息採集失敗 | 手動截圖 → 上傳圖片 |
| Slack 用戶 | `slack_auto_collector.py` |

**飛書自動採集初始化**：
```bash
python3 tools/feishu_auto_collector.py --setup
# 輸入飛書開放平台的 App ID 和 App Secret
```

**釘釘自動採集初始化**：
```bash
python3 tools/dingtalk_auto_collector.py --setup
# 輸入釘釘開放平台的 AppKey 和 AppSecret
# 首次執行加 --show-browser 參數以完成釘釘登入
```

**飛書 MCP 初始化**（手動指定連結時使用）：
```bash
python3 tools/feishu_mcp_client.py --setup
```

**飛書瀏覽器方案**（首次使用會彈窗登入，之後自動復用登入態）：
```bash
python3 tools/feishu_browser.py \
  --url "https://xxx.feishu.cn/wiki/xxx" \
  --show-browser    # 首次使用加這個參數，登入後不再需要
```

**Slack 自動採集初始化**：
```bash
pip3 install slack-sdk
python3 tools/slack_auto_collector.py --setup
# 按提示輸入 Bot User OAuth Token（xoxb-...）
```

> Slack 詳細配置見下方「[Slack 自動採集配置](#slack-自動採集配置)」章節

---

## Slack 自動採集配置

### 前置條件

- Python 3.9+
- Slack Workspace（需要**管理員權限**安裝 App，或聯繫管理員幫你安裝）
- `pip3 install slack-sdk`

> **免費版 Workspace 限制**：只能訪問最近 **90 天**的消息記錄。付費版（Pro / Business+ / Enterprise）無此限制。

---

### 步驟 1：建立 Slack App

1. 前往 [https://api.slack.com/apps](https://api.slack.com/apps) → **Create New App**
2. 選擇 **From scratch**
3. 填寫 App Name（如 `colleague-skill-bot`），選擇目標 Workspace → **Create App**

---

### 步驟 2：配置 Bot Token Scopes

進入 **OAuth & Permissions** → **Bot Token Scopes** → **Add an OAuth Scope**，添加以下權限：

| Scope | 用途 |
|-------|------|
| `users:read` | 搜索用戶列表（必需） |
| `channels:read` | 列出 public channels（必需） |
| `channels:history` | 讀取 public channel 歷史消息（必需） |
| `groups:read` | 列出 private channels（必需） |
| `groups:history` | 讀取 private channel 歷史消息（必需） |
| `mpim:read` | 列出群組 DM（可選） |
| `mpim:history` | 讀取群組 DM 歷史消息（可選） |
| `im:read` | 列出 DM（可選，需用戶授權） |
| `im:history` | 讀取 DM 歷史消息（可選，需用戶授權） |

---

### 步驟 3：安裝 App 到 Workspace

1. 仍在 **OAuth & Permissions** 頁面，點擊 **Install to Workspace**
2. Workspace 管理員審批後，複製 **Bot User OAuth Token**（格式：`xoxb-...`）

---

### 步驟 4：將 Bot 加入目標頻道

Bot 只能讀取**它已加入**的頻道。在 Slack 中，進入每個目標頻道，輸入：

```
/invite @your-bot-name
```

> 提示：如果你不知道目標同事在哪些頻道，可以先不邀請，執行採集時腳本會告知 Bot 加入了哪些頻道，再補充邀請。

---

### 步驟 5：執行配置精靈

```bash
python3 tools/slack_auto_collector.py --setup
```

按提示貼上 Bot Token，腳本會自動驗證並保存到 `~/.colleague-skill/slack_config.json`。

配置成功後你會看到：
```
驗證 Token ... OK
  Workspace：Your Company，Bot：colleague-skill-bot

✅ 配置已保存到 /Users/you/.colleague-skill/slack_config.json
```

---

### 步驟 6：採集同事數據

```bash
# 基本用法（輸入同事的中文名或英文用戶名）
python3 tools/slack_auto_collector.py --name "張三"
python3 tools/slack_auto_collector.py --name "john.doe"

# 指定輸出目錄
python3 tools/slack_auto_collector.py --name "張三" --output-dir ./knowledge/zhangsan

# 限制採集量（大 Workspace 建議先小量測試）
python3 tools/slack_auto_collector.py --name "張三" --msg-limit 500 --channel-limit 20
```

輸出文件：
```
knowledge/張三/
├── messages.txt            # 按權重分類的消息記錄
└── collection_summary.json # 採集摘要（用戶資訊、頻道列表、時間）
```

---

### 常見報錯與解決

| 報錯 | 原因 | 解決 |
|------|------|------|
| `missing_scope: channels:history` | Bot Token 缺少權限 | 回到 api.slack.com → OAuth & Permissions 添加對應 Scope，重新安裝 App |
| `invalid_auth` | Token 無效或已吊銷 | 重新執行 `--setup` 配置新 Token |
| `not_in_channel` | Bot 未加入該頻道 | 在 Slack 裡 `/invite @bot` 邀請 Bot |
| 未找到用戶 | 姓名拼寫不對 | 改用英文用戶名（如 `john.doe`）或 Slack display name |
| 消息只有 90 天 | 免費版限制 | 升級 Workspace 或手動補充截圖 |
| 速率限制（429）| 請求太頻繁 | 腳本會自動等待重試，無需手動處理 |

## 快速驗證

```bash
cd ~/.claude/skills/create-colleague   # 或你的專案 .claude/skills/create-colleague

# 測試飛書解析器
python3 tools/feishu_parser.py --help

# 測試 Slack 採集器
python3 tools/slack_auto_collector.py --help

# 測試郵件解析器
python3 tools/email_parser.py --help

# 列出既有同事 Skill
python3 tools/skill_writer.py --action list --base-dir ./colleagues
```

---

---

## Google Workspace 自動採集配置

### 前置條件

- Python 3.9+
- Google Workspace 帳號（擁有 Gmail / Drive 讀取權限）
- `pip3 install google-api-python-client google-auth-oauthlib google-auth-httplib2 google-auth`

---

### 步驟 1：創建 Google Cloud 專案

1. 前往 [Google Cloud Console](https://console.cloud.google.com/)
2. **創建專案** (New Project)
3. 搜尋並啟用：
   - **Gmail API**
   - **Google Drive API**

---

### 步驟 2：配置 OAuth 同意螢幕

1. 進入 **APIs & Services** → **OAuth consent screen**
2. 選擇 **Internal** (如果你的帳號在企業組織中) 或 **External**
3. 填寫 App Name (如 `colleague-skill-collector`)，添加聯絡電子郵件
4. **Scopes**：添加以下權限
   - `../auth/gmail.readonly`
   - `../auth/drive.metadata.readonly`
   - `../auth/drive.readonly`

---

### 步驟 3：創建 OAuth 2.0 憑據

1. 進入 **Credentials** → **Create Credentials** → **OAuth client ID**
2. **Application type** 選擇 **Desktop App**
3. 點擊 **Create**，下載 JSON 文件，並重命名為 `credentials.json`
4. 將 `credentials.json` 放在 `tools/` 目錄下

---

### 步驟 4：首次運行授權

```bash
python3 tools/google_auto_collector.py --setup
```

這會打開瀏覽器引導你進行 OAuth 2.0 授權，成功後會生成 `~/.colleague-skill/google_token.json`。

---

## 目錄結構
說明

本專案整個 Repo 就是一個 skill 目錄（AgentSkills 標準格式）：

```
colleague-skill/        ← clone 到 .claude/skills/create-colleague/
├── SKILL.md            # skill 入口 (官方 frontmatter)
├── prompts/            # 分析和生成的 Prompt 模板
├── tools/              # Python 工具腳本
├── docs/               # 文件 (PRD 等)
│
└── colleagues/         # 生成的同事 Skill 存放處 (.gitignore 排除)
    └── {slug}/
        ├── SKILL.md            # 完整 Skill (Persona + Work)
        ├── work.md             # 僅工作能力
        ├── persona.md          # 僅人物性格
        ├── meta.json           # 中繼資料 (Metadata)
        ├── versions/           # 歷史版本
        └── knowledge/          # 原始材料歸檔
```
