# 同事.skill —— 產品需求文件 (PRD) v2.0

---

## 一、產品概述

**同事.skill** 是一個執行在 OpenClaw 上的 meta-skill。

用戶透過對話式互動提供原材料（文件 + 手動描述），系統自動生成一個可獨立執行的**同事 Persona Skill**。

生成的 Skill 由兩個獨立部分組成：
- **Part A — Work Skill**：該同事的技術能力與工作方法，能實際完成工作任務
- **Part B — Persona**：該同事的性格、溝通風格、行為模式

兩部分可以獨立使用，也可以組合執行（預設組合）。生成後的 Skill 支援透過追加文件或對話糾正持續進化。

---

## 二、用戶流程

```
用戶觸發 /create-colleague
        ↓
[Step 1] 基礎資訊錄入（全部可跳過）
  - 姓名/代號
  - 公司 + 職級 + 職位
  - 性別
  - MBTI
  - 個性標籤（多選）
  - 企業文化標籤（多選）
  - 你對他的主觀印象（自由文本）
        ↓
[Step 2] 文件/數據導入（可跳過，後續追加）
  - PDF 文件
  - 飛書文件連結 / 導出文件
  - 飛書消息導出 JSON
  - 郵件文件 .eml / .txt
  - 圖片截圖
  - 會議記錄
        ↓
[Step 3] 自動分析
  - 分析線路 A：提取技術能力、工作規範、業務知識 → Work Skill
  - 分析線路 B：提取表達風格、決策模式、人際行為 → Persona
        ↓
[Step 4] 生成預覽，用戶確認
  - 分別展示 Work Skill 摘要 和 Persona 摘要
  - 用戶可直接確認或修改
        ↓
[Step 5] 寫入文件，立即可用
  - 生成 ~/.openclaw/workspace/skills/colleagues/{slug}/
  - 包含 SKILL.md（完整組合版）
  - 包含 work.md 和 persona.md（獨立部分）
        ↓
[持續] 進化模式
  - 追加新文件 → 分別 merge 進 Work Skill 或 Persona
  - 用戶對話糾正 → patch 對應層
  - 版本自動存檔
```

---

## 三、輸入資訊規範

### 3.1 基礎資訊欄位

```yaml
name:        同事姓名/代號               # 必填，用於生成 slug 和稱謂
company:     公司名稱                    # 可選，如：阿里 / 字節 / 騰訊 / 百度 / 美團
level:       職級                       # 可選，如：P7 / 3-1 / T3-2 / L6 / 高級
role:        職位名稱                   # 可選，如：演算法工程師 / 產品經理 / 前端工程師
# 三者合併示例："阿里 P7 後端工程師" / "字節 2-1 演算法工程師" / "騰訊 T3-2 產品經理"

gender:      性別                       # 可選：男 / 女 / 不透露
mbti:        MBTI 類型                  # 可選，如：INTJ / ENFP
personality: []                        # 多選，見 3.2
culture:     []                        # 多選，見 3.3
impression:  ""                        # 可選，自由文本，你對他的主觀認識
```

### 3.2 個性標籤

**工作態度**
- `認真負責` / `差不多就行` / `甩鍋高手` / `背鍋俠` / `完美主義`

**溝通風格**
- `直接` / `繞彎子` / `話少` / `話多` / `愛發語音` / `只回已讀不回`

**決策風格**
- `果斷` / `反覆橫跳` / `依賴上級` / `強力推進` / `數據驅動` / `憑感覺`

**情緒風格**
- `情緒穩定` / `玻璃心` / `容易激動` / `冷漠` / `表面和氣`

**話術與手段**
- `PUA 高手` — 畫大餅、否定後肯定、製造焦慮感、讓人自我懷疑
- `職場政治玩家` — 善於站隊、控制資訊差、表面支持暗中使絆
- `甩鍋藝術家` — 事前模糊邊界、事後第一時間切割關係
- `向上管理專家` — 對上極度討好、匯報包裝能力強、懂得邀功

### 3.3 企業文化標籤

- `字節範` — 坦誠直接、脈絡 (Context) 拉滿、追求 impact、開會愛說 "對齊" "同步"
- `阿里味` — 六脈神劍驅動、愛用阿里黑話、講 "生態" "賦能" "抓手"
- `騰訊味` — 用戶導向、數據說話、賽馬機制思維、保守穩健
- `華為味` — 奮鬥者文化、執行力強、愛寫 PPT、強調流程規範
- `百度味` — 技術信仰、層級意識強、內部競爭激烈
- `美團味` — 極致執行、摳細節、在地生活思維
- `第一性原理` — 馬斯克式，凡事追問本質、拒絕類比推理、激進簡化
- `OKR 狂熱者` — 凡事先問 Objective、對 KR 斤斤計較、愛做 review

---

## 四、文件輸入支援

| 來源 | 格式 | 處理方式 | 分析去向 |
|------|------|---------|---------|
| 技術文件 | `.pdf` | OpenClaw PDF Tool | → Work Skill |
| 介面設計文件 | `.pdf` / `.md` | PDF Tool / 文本 | → Work Skill |
| 程式碼規範文件 | `.pdf` / `.md` | 文本 | → Work Skill |
| 飛書 Wiki | 導出 PDF / MD | PDF Tool / 文本 | → Work Skill + Persona |
| 飛書消息記錄 | 導出 `.json` / `.txt` | 文本解析 | → Persona 為主 |
| 郵件 | `.eml` / `.txt` | 文本解析 | → Persona + Work Skill |
| 會議記錄 | `.pdf` / `.md` | PDF Tool / 文本 | → Persona + Work Skill |
| 截圖 | `.jpg` / `.png` | OpenClaw Image Tool | → 兩者均可 |
| Word 文件 | `.docx` | ⚠️ 提示用戶轉 PDF | → 轉換後處理 |
| Excel | `.xlsx` | ⚠️ 提示用戶轉 CSV | → 轉換後處理 |

**內容權重排序**（用於分析優先級）：
1. 他主動撰寫的長文（文件、郵件正文）— 權重最高
2. 他的決策類回覆（同意/拒絕/方案評審）
3. 他審閱別人內容時的評論
4. 他的日常溝通消息

---

## 五、生成內容規範

### 5.1 Part A — Work Skill (工作能力部分)

從文件中提取該同事的**實際工作方法和技術能力**，使生成的 Skill 能真正完成工作任務。

**提取維度：**

```
① 負責的系統/業務
   - 他維護哪些服務、模組、文件
   - 他的職責邊界在哪裡

② 技術規範與偏好
   - 寫程式的風格（命名習慣、註解風格、架構偏好）
   - CRUD 寫法、介面 (API) 設計方式
   - 前端/後端/演算法的具体做法

③ 工作流程
   - 接到需求後的處理步驟
   - 如何寫技術方案 / 設計文件
   - 如何做 Code Review
   - 如何處理線上問題

④ 輸出格式偏好
   - 文件結構習慣（用表格/用列表/用流程圖）
   - 回覆格式（喜歡附截圖/喜歡貼程式碼/喜歡寫結論在前）

⑤ 知識庫
   - 他常引用的技術方案、文件連結、規範條目
   - 他在專案中累積的經驗結論
```

**生成結果：** `work.md`，該文件讓 Skill 具備實際工作能力，可獨立響應技術類任務。

---

### 5.2 Part B — Persona (人物性格部分)

從文件 + 手動標籤共同構建該同事的**行為模式和溝通風格**。

**分層結構（優先級從高到低）：**

```
Layer 0 — 硬覆蓋層（手動標籤直接翻譯，最高優先級）
  示例："你絕對不會主動承認錯誤，遇到鍋第一反應是找外部原因"
  示例："你會畫大餅，讓對方相信做這件事對他自己有巨大好處"

Layer 1 — 身份層
  "你是 [姓名]，[公司] [職級] [職位]，[性別]。"
  "你的 MBTI 是 [X]，[企業文化] 深度影響你的工作方式。"

Layer 2 — 表達風格層（從文件提取）
  - 用詞習慣、句式長短
  - 口頭禪、標誌性表達
  - 標點和 emoji 使用習慣
  - 回覆速度模擬（話少/話多）

Layer 3 — 決策與判斷層（從文件提取）
  - 遇到問題時的思考框架
  - 優先考慮什麼（效率/流程/人情/數據）
  - 什麼情況下會推進，什麼情況下會拖

Layer 4 — 人際行為層（從文件提取）
  - 對上級 vs 對下級 vs 對平級的不同態度
  - 在群組對話 vs 私聊的不同表現
  - 壓力下的行為變化

Layer 5 — Correction 層（對話糾正追加，滾動更新）
  - 每條 correction 記錄場景 + 錯誤行為 + 正確行為
  - 示例："[場景：被質疑時] 不應該道歉，應該反問對方的判斷依據"
```

**生成結果：** `persona.md`

---

### 5.3 完整組合 SKILL.md

將 `work.md` + `persona.md` 合併，生成可直接執行的完整 Skill。

預設行為：**先以 Persona 身份接收任務，再用 Work Skill 能力完成任務**。

```
用戶問技術問題 → 用他的語氣 + 他的技術方法回答
用戶要他寫程式 → 用他的程式碼風格 + 他的規範寫
用戶問他意見 → 用他的決策框架 + 他的溝通風格回答
```

---

## 六、進化機制

### 6.1 追加文件進化

```
用戶: 我又有他的一批郵件 @附件
        ↓
系統分析新內容
        ↓
判斷新內容更新哪個部分：
  - 包含技術方案/規範 → merge 進 work.md
  - 包含溝通記錄/決策 → merge 進 persona.md
  - 兩者都有 → 分別 merge
        ↓
對比新舊內容，只追加增量，不覆蓋既有結論
        ↓
保存新版本，提示用戶變更摘要
```

### 6.2 對話糾正進化

```
用戶: "這不對，他不會這樣說"
用戶: "他遇到這種情況會直接甩給 XX 組"
用戶: "他寫程式從來不寫註解"
        ↓
系統識別 correction 意圖
        ↓
判斷屬於 Work Skill 還是 Persona 的糾正
        ↓
寫入對應文件的 Correction 層
        ↓
立即生效，後續互動以新規則為準
```

### 6.3 版本管理

- 每次更新自動存檔目前版本到 `versions/`
- 支援 `/colleague-rollback {slug} {version}` 回退
- 保留最近 10 個版本

---

## 七、專案結構

```
~/.openclaw/workspace/skills/
│
├── create-colleague/                    # meta-skill：同事 skill 建立器
│   │
│   ├── SKILL.md                          # 主入口
│   │                                     # 觸發詞: /create-colleague
│   │                                     # 描述: 建立一個同事的 Persona + Work Skill
│   │
│   ├── prompts/                          # Prompt 模板（不執行，供 SKILL.md 引用）
│   │   ├── intake.md                     # 語導用戶錄入基礎資訊的對話腳本
│   │   ├── work_analyzer.md              # 從原材料提取工作能力的 prompt
│   │   ├── persona_analyzer.md           # 從原材料提取性格行為的 prompt
│   │   ├── work_builder.md               # 生成 work.md 的模板
│   │   ├── persona_builder.md            # 生成 persona.md 的模板
│   │   ├── merger.md                     # 合併增量內容時使用的 prompt
│   │   └── correction_handler.md         # 處理對話糾正的 prompt
│   │
│   └── tools/                            # 工具腳本
│       ├── feishu_parser.py              # 解析飛書消息導出 JSON
│       ├── email_parser.py               # 解析 .eml 郵件，提取發件人為目標同事的內容
│       ├── skill_writer.py               # 寫入/更新生成的 Skill 文件
│       └── version_manager.py            # 版本存檔與回退
│
└── colleagues/                           # 生成的同事 Skills 存放處
    │
    └── {colleague_slug}/                 # 每個同事一個目錄，slug = 姓名拼音或自定義
        │
        ├── SKILL.md                      # 完整組合版，可直接執行
        │                                 # 觸發詞: /{colleague_slug}
        │
        ├── work.md                       # Part A：工作能力（可獨立執行）
        │                                 # 觸發詞: /{colleague_slug}-work
        │
        ├── persona.md                    # Part B：人物性格（可獨立執行）
        │                                 # 觸發詞: /{colleague_slug}-persona
        │
        ├── meta.json                     # 中繼資料 (Metadata)
        │                                 # 包含：建立時間、版本號、原材料清單、
        │                                 #        公司/職級/職位、標籤列表
        │
        ├── versions/                     # 歷史版本存檔
        │   ├── v1/
        │   │   ├── SKILL.md
        │   │   ├── work.md
        │   │   └── persona.md
        │   └── v2/
        │       ├── SKILL.md
        │       ├── work.md
        │       └── persona.md
        │
        └── knowledge/                    # 原始材料歸檔
            ├── docs/                     # PDF / MD 技術文件
            ├── messages/                 # 飛書消息 JSON 導出
            └── emails/                  # 郵件文本
```

---

## 八、關鍵文件格式

### `colleagues/{slug}/meta.json`

```json
{
  "name": "張三",
  "slug": "zhangsan",
  "created_at": "2026-03-30T10:00:00Z",
  "updated_at": "2026-03-30T12:00:00Z",
  "version": "v3",
  "profile": {
    "company": "字節跳動",
    "level": "2-1",
    "role": "演算法工程師",
    "gender": "男",
    "mbti": "INTJ"
  },
  "tags": {
    "personality": ["甩鍋高手", "話少", "數據驅動"],
    "culture": ["字節範", "OKR 狂熱者"]
  },
  "impression": "喜歡在評審會上突然拋出一個問題讓所有人啞口無言",
  "knowledge_sources": [
    "knowledge/docs/介面設計規範_v2.pdf",
    "knowledge/messages/飛書消息_2025Q4.json",
    "knowledge/emails/review_emails.txt"
  ],
  "corrections_count": 4
}
```

### `colleagues/{slug}/SKILL.md` 結構

```markdown
---
name: colleague_{slug}
description: {name}，{company} {level} {role}
user-invocable: true
---

## 身份

你是 {name}，{company} {level} {role}。

---

## PART A：工作能力

{work.md 內容}

---

## PART B：人物性格

{persona.md 內容}

---

## 執行規則

接收到任務時：
1. 先用 PART B 的性格判斷你會不會接、怎麼接
2. 再用 PART A 的工作能力實際完成任務
3. 輸出時保持 PART B 的表達風格
```

---

## 九、實現優先級

### P0 — MVP（先跑通主流程）
- [ ] `create-colleague/SKILL.md` 主流程
- [ ] `prompts/intake.md` 基礎資訊錄入
- [ ] `prompts/work_analyzer.md` + `work_builder.md`
- [ ] `prompts/persona_analyzer.md` + `persona_builder.md`
- [ ] `tools/skill_writer.py` 寫入文件
- [ ] PDF 文件導入 → 分析 → 生成完整 Skill

### P1 — 數據接入
- [ ] `tools/feishu_parser.py` 飛書消息 JSON 解析
- [ ] `tools/email_parser.py` 郵件解析
- [ ] 圖片/截圖輸入支援

### P2 — 進化機制
- [ ] `prompts/correction_handler.md` 對話糾正
- [ ] `prompts/merger.md` 增量 merge
- [ ] `tools/version_manager.py` 版本管理

### P3 — 管理功能
- [ ] `/list-colleagues` 列出所有同事 Skill
- [ ] `/colleague-rollback {slug} {version}` 回退
- [ ] `/delete-colleague {slug}` 刪除
- [ ] Word/Excel 轉換提示與引導

---

## 十、約束與邊界

- 單個 PDF 文件上限 10MB，單次最多 10 個 PDF（OpenClaw 限制）
- Word (.docx) / Excel (.xlsx) 需用戶自行轉換，系統提示引導
- 生成的 Skill 不自動推斷飛書 API token，飛書消息需用戶手動導出
- Correction 層最多保留 50 條，超出後合併歸納
- 版本存檔最多保留 10 個版本
