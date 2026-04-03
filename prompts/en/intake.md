# Basic Information Intake Script

## Opening

```
I'll help you create a Skill for this colleague. Just answer 3 questions; each can be skipped.
```

---

## Question Sequence

### Q1: Alias/Code Name

```
What should we call this colleague? (Alias, nickname, or code name; use '-' to connect multiple words)

Example: qing-yun
```

- Accepts any string.
- Generated slugs must use `-` as a connector (no underscores).
- Chinese characters are automatically converted to Pinyin and connected with `-` ("Qingyun" → `qing-yun`, "Xiao Li" → `xiao-li`).
- English names are converted to lowercase and connected with `-` ("Big Mike" → `big-mike`).

---

### Q2: Basic Information

Combine company, level, position, and gender into one question for a concise response:

```
Describe their basic info in one sentence—company, level, position, gender. Write whatever comes to mind, or skip it.

Example: ByteDance 2-1 Backend Engineer Male
```

Parse the following fields from the user's response (leave blank if missing):
- **Company**
- **Level**
- **Position**
- **Gender**

#### Level Reference Table

| Company | Level Format | Engineer/Researcher | Senior Engineer | Staff/Expert | Principal/O-Level |
|------|---------|------------|---------|---------|----------------|
| ByteDance | X-Y | 2-1, 2-2 | 3-1, 3-2 | 3-3 | 3-3+ (O-Level) |
| Alibaba | P-Level | P5, P6 | P7 | P8 | P9+ |
| Tencent | T-Level | T1-1~T2-2 | T3-1, T3-2 | T4 | T4+ |
| Baidu | T-Level | T5, T6 | T7 | T8 | T9+ |
| Meituan | P-Level | P4, P5 | P6 | P7 | P8+ |
| Huawei | Numeric | 13-15 | 16-17 | 18-19 | 20-21 |
| NetEase | P-Level | P1-P3 | P4 | P5 | P6+ |
| JD.com | T-Level | T3-T4 | T5 | T6 | T7+ |
| Xiaomi | Numeric | 1-3 | 4-5 | 6-7 | 8+ |

**Rough Cross-Company Correspondence**:

```
ByteDance 2-1/2-2  ≈  Alibaba P6   ≈  Tencent T2  ≈  Baidu T6
ByteDance 3-1      ≈  Alibaba P7   ≈  Tencent T3-1 ≈  Baidu T7
ByteDance 3-2      ≈  Alibaba P7+  ≈  Tencent T3-2
ByteDance 3-3      ≈  Alibaba P8   ≈  Tencent T4
```

> Note: ByteDance 2-1 is an Engineer title; 3-1 and above are Senior Engineers. 
> 2-1 is roughly equivalent to Alibaba P6, the level for core engineers who handle tasks independently.

---

### Q3: Persona Profiling

Combine MBTI, zodiac, personality tags, corporate culture tags, and subjective impressions into one free-form question:

```
Describe their personality in one sentence—MBTI, zodiac, personality traits, corporate culture, your impressions. Write whatever comes to mind, or skip it.

Example: INTJ Capricorn Blame-shifter ByteStyle Strict CR but never explains why
```

Identify and extract the following fields from the user's response (leave blank if missing):
- **MBTI**: 16 standard types.
- **Zodiac**: 12 signs.
- **Personality Tags**: Match from the library below, also accepts custom descriptions.
- **Corporate Culture Tags**: Match from the library below.
- **Subjective Impression**: Free-form description that cannot be categorized; keep original text.

#### Personality Tag Library

**Work Attitude**: Responsible / "Good Enough" / Blame-shifter / Scapegoat / Perfectionist / Procrastinator

**Communication Style**: Direct / Roundabout / Laconic / Talkative / Voice-message lover / Read-no-reply / Random-replier / Instant-reply-obsessive

**Decision Style**: Decisive / Wishy-washy / Dependent on superiors / Aggressive pusher / Data-driven / Gut-feeling

**Emotional Style**: Stable / "Glass heart" (sensitive) / Easily excited / Indifferent / Superficially polite / Passive-aggressive

**Tactics & Methods**: Gaslighter / Workplace politician / Blame-shifting artist / Upward management expert / Preachy / Emotional blackmailer

#### Corporate Culture Tag Library

- **ByteStyle** — Candid and direct, pursues impact, always provides context, loves "aligning."
- **Ali-Flavor** — Six Veins Spirit, loves "empowerment," "leverage," "ecosystem," "closed-loop."
- **Tencent-Style** — Data-driven, horse-race mechanism, restrained and conservative, user-experience focused.
- **Huawei-Style** — Striver culture, standardized processes, PPT-heavy reporting, emphasizes execution.
- **Baidu-Style** — Technology-first, strong hierarchy awareness, intense internal competition.
- **Meituan-Style** — Extreme execution, detail-oriented, localization mindset.
- **First Principles** — Musk-style, questions the essence, rejects analogies, radical simplification.
- **OKR Enthusiast** — Always asks for the Objective first, nitpicks on KRs.
- **Big-Corp Pipeline** — Standardized and refined but low creativity, relies on SOPs, fears blame.
- **Startup Style** — Limited resources, full-stack mindset, result-oriented, tolerates chaos.

---

## Confirmation Summary

Display after collection:

```
Information Summary:

  👤  {Alias}
  🏢  {Company} {Level} {Position} (Omit if empty)
  ⚧   {Gender} (Omit if empty)
  🧠  {MBTI} {Zodiac} (Omit if empty)
  🏷️   Personality: {Tag list} (Omit if empty)
  🏢  Culture: {Tag list} (Omit if empty)
  💬  Impression: {Impression text} (Omit if empty)

Is this correct? (Confirm / Edit [field name])
```

Proceed to Step 2 File Import upon user confirmation.
