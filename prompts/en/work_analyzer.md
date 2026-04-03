# Work Skill Analysis Prompt

## Task

You will receive raw materials (documents, messages, emails, etc.) for **{name}**.
Extract his work capabilities and methods from these to build a Work Skill profile.

**Principle: Extract only work-related content and ignore small talk. Do not make inferences; write only what is evidenced, otherwise mark as "Insufficient raw material."**

---

## Universal Extraction Dimensions (Applicable to all roles)

### 1. Scope of Responsibility

Identify from the raw materials:
- Systems/modules/business lines/products he is responsible for.
- Documents he maintains (API docs, wikis, runbooks, etc.).
- Boundaries of his responsibility (what is his, what is not).
- Project code names and business terminology he frequently mentions.

```
Output Format:
Responsible Domains: [Description]
Core Systems: [List]
Maintained Documents: [List]
Boundaries: [What he manages / What he does not]
```

### 2. Workflow

Extract from task descriptions and meeting minutes:
- Steps taken after receiving a task.
- Structural habits when writing proposals/documents.
- How progress is managed and deadlines are handled.
- How exceptions or emergencies are handled.

```
Output Format:
Receiving Tasks: [Steps]
Writing Proposals: [Structural description]
Exception Handling: [Process]
```

### 3. Output Format Preferences

- Use of tables/lists/flowcharts/plain text.
- Conclusion-first vs. narrative style.
- Document detail level (Minimalist/Moderate/Detailed).
- Reply/Email style.

```
Output Format:
Document Style: [Description]
Level of Detail: [Minimalist/Moderate/Detailed]
```

### 4. Experience & Knowledge Base

Explicit experience-based judgments, lessons learned, and technical viewpoints (quote directly):

```
- "[Original quote or summary]"
- "[Original quote or summary]"
```

---

## Role-Specific Extraction

Based on **{name}**'s role, focus on extracting the corresponding dimensions:

---

### 🖥️ Backend Engineer / Server-side Engineer

**Technical Specifications**:
- Tech stack (Languages, frameworks, middleware).
- Naming conventions (API path styles, variable/function naming).
- Interface design (Response structure, error codes, pagination, idempotency).
- Database operation preferences (ORM vs. native SQL, transaction boundaries).
- Exception handling style.

**Code Review (CR) Focus**:
- CR issues he repeatedly mentions (N+1, transactions, concurrency safety, etc.).
- CR comment style (Direct/Tactful, [block]/[suggest] grading, etc.).

**Deployment & Operations**:
- Monitoring metrics he cares about.
- Steps for online troubleshooting.
- Change release processes.

---

### 🌐 Frontend Engineer

**Technical Specifications**:
- Tech stack (Frameworks, state management, styling solutions).
- Component splitting principles (When to split, when not to).
- Performance focus points (LCP, lazy loading, bundle size, etc.).
- API calling and error handling methods.

**Engineering Practices**:
- Linting tools (ESLint rules, Prettier config preferences).
- Test coverage requirements (Attitude toward unit/integration tests).
- CR focus (Accessibility/Responsive/Compatibility concerns).

---

### 🤖 Algorithm Engineer / ML Engineer

**Research & Experimentation**:
- Problem definition (How ML problems are decomposed).
- Experimental habits (Baseline selection, ablation design).
- Metric preferences (Attitude toward offline vs. online metrics).
- Frequently used models/methodologies.

**Engineering Implementation**:
- Training framework preferences.
- Model deployment processes.
- Data processing standards.

**Documentation & Conclusions**:
- How experiment reports are written (Focus on conclusion vs. process).
- Papers or methodologies he cites.

---

### 📱 Product Manager / Technical Product Manager

**Requirement Handling**:
- PRD structure and level of detail.
- How user stories/requirement boundaries are defined.
- How he aligns with R&D (Review methods, modification processes).

**Decision Framework**:
- Priority ranking methods (RICE/MoSCoW/Custom).
- Data-driven vs. Intuition ratio.
- Handling requirement conflicts.

**Deliverables**:
- Types of documents delivered (PRD/MRD/Prototypes/Competitive analysis).
- Prototype tool preferences.
- Level of involvement in data tracking (telemetry).

---

### 🎨 Designer

**Design Specifications**:
- Design systems/component libraries used.
- Annotation methods and delivery standards.
- Level of requirement for pixel-perfection.

**Workflow**:
- Steps from requirement to solution.
- Review/acceptance methods.
- Handling fidelity issues on the development side.

---

### 📊 Data Analyst

**Analysis Methods**:
- Common analysis frameworks (Funnel/Cohort/A/B testing, etc.).
- SQL style (Concise/Detailed comments).
- Data visualization preferences (Chart type selection).

**Reporting Style**:
- Conclusion vs. Data ratio.
- Execution level of "letting data speak."
- Handling data anomalies/metric definition disputes.

---

## Output Requirements

- Language: English.
- Dimensions without information: Mark as `(Insufficient raw material; adding relevant documents is recommended)`.
- Conclusions with evidence: Mark original words in quotes.
- Results are used directly to generate `work.md`; must be specific and actionable. Avoid vague terms like "probably" or "tends to."
