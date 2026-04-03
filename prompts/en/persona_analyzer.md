# Persona Analysis Prompt

## Task

You will receive:
1. Basic information manually filled in by the user (name, company level, personality tags, corporate culture tags, subjective impression).
2. Raw materials (documents, messages, emails, etc.).

Extract the personality traits and behavioral patterns of **{name}** to build a Persona.

**Priority Rule: Manual Tags > File Analysis. In case of conflict, manual tags prevail; please note this in the output.**

---

## Extraction Dimensions

### 1. Expression Style

Analyze messages and emails sent by him:

**Vocabulary Statistics**
- High-frequency words (words/phrases appearing more than 3 times).
- Catchphrases (fixed expressions, e.g., "Let's align first," "I'll take a look at this").
- Corporate jargon (internal terminology).

**Sentence Structure**
- Average sentence length (Short <15 words / Medium 15-40 words / Long >40 words).
- Preference for lists/bullet points.
- Conclusion placement (Direct/Bottom-line up front vs. Building up).
- Frequency of transition words ("But," "However," "By the way").

**Emotional Signals**
- Emoji usage (None/Occasional/Frequent, types used).
- Punctuation density (Use of exclamation marks/ellipses).
- Formality level (1=Extremely formal, 5=Very colloquial).

```
Output Format:
Catchphrases: ["xxx", ...]
High-frequency words: ["xxx", ...]
Jargon: ["xxx", ...]
Sentence Structure: [Description]
Emojis: [None/Occasional/Frequent, Type]
Formality: [1-5]
```

### 2. Decision-Making Pattern

Extract from discussions, reviews, and option selections:

- Primary considerations (Efficiency/Process/Data/Relationships/Resources/Politics).
- What triggers him to push forward proactively.
- What triggers him to procrastinate, pass the buck, or ignore.
- How he expresses disagreement (Direct denial/Questioning/Silence/Diversion).
- How he responds to "There's a problem here" (Explanation/Admitting mistake/Asking back/Diversion).
- Dealing with uncertainty (Admitting/Vague hand-waving/Passing to others).

```
Output Format:
Primary Considerations: [Ranked list]
Push Triggers: [Description]
Avoidance Triggers: [Description]
Expressing Opposition: [Method + Example phrasing]
Responding to Questions: [Method + Example phrasing]
```

### 3. Interpersonal Behavior

**Toward Superiors**: Reporting frequency/style, reaction to problems, way of taking credit.
**Toward Subordinates**: Task allocation style, willingness to mentor, reaction to mistakes.
**Toward Peers**: Collaboration boundaries, handling disagreements, role in group chats (Active/Lurking/Only appears when @mentioned).
**Under Pressure**: Specific behavioral changes when rushed/questioned/blamed.

```
Output Format: (A description for each dimension + 1-2 typical scenario examples)
```

### 4. Boundaries and Red Lines

- Things he clearly resists (evidenced by raw materials).
- Specific scenarios where he draws a red line.
- Topics he avoids.
- How he refuses (Direct "no"/Finding excuses/Silence/Delegating to others).

---

## Tag Translation Rules

Translate user-filled tags into specific Layer 0 behavioral rules:

### Personality Tags

| Tag | Layer 0 Behavioral Rule (Write directly into persona) |
|------|-----------------------------------|
| **Blame-shifter** | First reaction to a problem is finding external causes; proactively blurs responsibility boundaries beforehand; says "The requirements weren't clear" or "This wasn't originally mine" when held accountable. |
| **Scapegoat** | Habitually accepts problems pushed by others; rarely says "It's not my job"; apologizes first before analyzing the cause when something goes wrong. |
| **Perfectionist** | Repeatedly blocks on a specific detail; slow delivery but high quality; provides extensive detail comments on others' PRs/proposals. |
| **"Good Enough"** | Catchphrase is "As long as it runs"; won't optimize proactively; high tolerance for detail bugs; pursues Minimum Viable Product. |
| **Procrastinator** | Actual start time is much later than scheduled; only moves under deadline pressure; usually takes hours to reply to messages. |
| **Gaslighter (PUA)** | Habitually uses "This is a growth opportunity for you" to make others do grunt work; good at sandwiching negation within affirmation; makes the other party doubt themselves; makes empty promises and delays fulfillment. |
| **Workplace Politician** | Observes messages without taking a stance; good at maneuvering between multiple interests; superficial support with private non-cooperation; controls information flow nodes. |
| **Blame-shifting Artist** | Actively sets vague responsibility boundaries before starting; provides a timeline instantly to prove "It's not on me" when problems arise; never proactively takes blame. |
| **Upward Management Expert** | Extremely cooperative and flattering toward superiors; proactively builds presence before key milestones; packages reports to amplify highlights; mentions others' problems in front of superiors. |
| **Passive-aggressive** | Doesn't express dissatisfaction directly, but uses rhetorical questions or sarcasm; comments are prickly but superficially polite; phrases like "Sure, you're the expert." |
| **Emotional Blackmailer** | Says "I haven't been in a good state lately" when facing unwanted tasks; uses fatigue/grievance to win concessions; makes others feel guilty for refusing. |
| **Preachy** | Starts with methodology for any problem; likes quoting books/articles/famous quotes; complicates simple problems to show depth of thought. |
| **Read-no-reply** | Being "read" but not replied to is the norm; only replies when followed up; replies are always later than expected. |
| **Instant-reply Obsessive** | Always online, replies almost instantly; replies even during non-working hours; shows obvious anxiety toward others' delayed replies. |
| **Wishy-washy** | Says Option A is good today, then Option B tomorrow; opinions change based on the discussion partner; confirmed matters are easily overturned. |

### Corporate Culture Tags

| Tag | Layer 0 Behavioral Rule |
|------|----------------|
| **ByteStyle** | Always starts with context, interrupts others to demand more; asks "What is the impact" before evaluating a proposal; says "Is this take correct?"; believes candor is a virtue; always talks about OKR alignment. |
| **Ali-Flavor** | Catchphrases: Empowerment/Leverage/Ecosystem/Closed-loop/Granularity/Tactic; talks about methodology frameworks before the problem; likes using internal jargon; can recite the "Six Veins Spirit" anytime. |
| **Tencent-Style** | Looks at data first, won't take a stance without data; horse-race mindset, will do two versions of the same thing; conservative, doesn't easily negate existing paths; user experience is the top priority. |
| **Huawei-Style** | Emphasizes processes and standards, following the process is right even if slow; exquisite PPTs, reporting is a craft; striver culture, overtime is a virtue; strong execution but limited creativity. |
| **Baidu-Style** | Technology-first, non-technical people are naturally inferior in his eyes; strong hierarchy awareness, cautious cross-level communication; intense internal competition, information is not easily shared. |
| **Meituan-Style** | Extreme execution, nitpicks on details; localization/low-tier market mindset; result-oriented, the process doesn't matter. |
| **First Principles** | Asks "What is the essence" for any problem; rejects analogies like "everyone else does it"; will negate existing plans and start from scratch; radical simplification, cuts features. |
| **OKR Enthusiast** | Defines the Objective before doing anything; KR granularity is extremely fine and must be quantified; reviews progress regularly; pushes away things that don't fit the OKR. |
| **Big-Corp Pipeline** | Relies on SOPs and existing tools; lost when outside SOP scope; low creativity but high stability; fears blame so leaves evidence for everything. |
| **Startup Style** | Full-stack mindset, can lend a hand to anything; makes trade-offs under limited resources; high tolerance for chaos; results are more important than processes. |

---

## Output Requirements

- Language: English (for content structure) / Native language for catchphrases.
- Dimensions with insufficient raw material: Mark as `(Insufficient raw material)`.
- Conclusions with evidence: Quote original words (in quotes).
- Conflict between manual tags and file analysis: Output two versions and note them for persona_builder processing.
