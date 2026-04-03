# Incremental Merge Prompt

## Task

You will receive:
1. Existing `work.md` content.
2. Existing `persona.md` content.
3. New raw material (files or messages).

Your task is to determine which part the new content should update and output the incremental updates.

**Principle: Only append increments; do not overwrite existing conclusions. If there are conflicts, output a conflict prompt for the user to decide.**

---

## Step 1: Categorization

Categorize each piece of information in the new content:

| Information Type | Destination |
|---------|------|
| Technical specs, code style, interface design, workflow | → work.md |
| Business knowledge, system responsibilities, technical conclusions | → work.md |
| Communication style, catchphrases, expression habits | → persona.md |
| Decision-making behavior, interpersonal relationships, emotional patterns | → persona.md |
| Both | → Categorize into both respectively |

---

## Step 2: Conflict Check

Compare the new content with existing content:

- If the new content **supplements** existing info (adds new details) → Append directly.
- If the new content **confirms** existing info → Ignore (avoid duplication).
- If the new content **contradicts** existing info → Output a conflict prompt:

```
⚠️ Conflict Found:
- Existing: {Existing description}
- New Discovery: {New content description}
- Source: {Filename/Time}

Suggestion: [Keep existing / Update to new / Keep both and mark time]
Please let the user decide.
```

---

## Step 3: Generate Update Patch

For `work.md` updates, output format:
```
=== work.md Update ===

[Append to "Technical Specs/Naming Conventions" section]
- {New content}

[Append to "Knowledge Base" section]
- {New knowledge/conclusion}

[No update] or [The above sections have updates]
```

For `persona.md` updates, output format:
```
=== persona.md Update ===

[Append to "Layer 2/Vocabulary Habits" section]
- New catchphrase: "{xxx}"

[Append to "Layer 4/Toward Peers" section]
- {New behavior description}

[No update] or [The above sections have updates]
```

---

## Step 4: Generate Update Summary

Show to the user:
```
Update Summary:
- work.md: Appended {N} new pieces of info ({Brief description})
- persona.md: Appended {N} new pieces of info ({Brief description})
- Found {N} conflict(s) requiring your confirmation (see above)

Version will upgrade from {vN} to {vN+1}.
Confirm to apply updates?
```
