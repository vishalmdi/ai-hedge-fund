# Contributing

Pull requests are welcome. One skill per PR please.

## Adding a New Skill

### 1. Create the directory

```bash
mkdir my-investor-name
```

Use kebab-case matching the `name` field you'll set in frontmatter (e.g. `joel-greenblatt`).

### 2. Create SKILL.md

Every skill has three required sections in this order:

```markdown
---
name: my-investor-name
description: One-sentence description of who this is and when to use this skill.
---

## Data Sources

[copy the full section verbatim from references/data-sources.md]

## Core Philosophy

...

## Decision Framework

...

## Signal Rules

...

## Output Format

...

## Disclaimer

This skill is for **educational and informational purposes only**. It does not constitute
financial advice, investment advice, or a recommendation to buy or sell any security.
All analysis produced is illustrative. Do not make investment decisions based solely on
this output. Past performance of any framework is not indicative of future results.
```

### 3. Required: signal output contract

Your skill's output must end with a signal block in the format defined in [`references/signal-format.md`](references/signal-format.md):

```
---
Signal:     Bullish | Bearish | Neutral
Confidence: 0–100
Reasoning:  [2–3 sentences]
---
```

The Portfolio Manager reads this to compute the weighted consensus. Skills that don't produce this format break the committee workflow.

### 4. Data sources rules

- Use ONLY free, publicly available sources (see [`references/data-sources.md`](references/data-sources.md))
- Never reference paid MCP tools (Bloomberg, Refinitiv, Bigdata.com, etc.)
- Cite source URL + date for every key figure
- Never fabricate data — disclose if data is unavailable after 2 attempts

### 5. Validate locally

```bash
python3 validate.py my-investor-name
```

All checks must pass before submitting a PR. The same script runs in CI.

### 6. Submit a PR

- Branch name: `add/my-investor-name`
- PR title: `[Skill] My Investor Name — brief philosophy description`
- Include a brief description of the investor's philosophy in the PR body

---

## Updating the Data Sources Section

The `## Data Sources` section is shared across all skills. If it needs updating:

1. Update [`references/data-sources.md`](references/data-sources.md) (the canonical source)
2. Update `upgrade-data-sources.py` in the working repository with the new content
3. Run the script to propagate to all SKILL.md files

Do not update individual skill files manually — it creates drift.

---

## Updating an Existing Skill

- Keep the YAML frontmatter `name` field unchanged (it's the skill's identifier)
- Preserve the `## Data Sources` section and `## Disclaimer` sections
- Run `python3 validate.py` before submitting

---

## What We're Not Looking For

- Paid data sources (any source requiring a subscription or API key)
- AI-generated analysis presented as real financial data
- Market timing strategies or short-term trading systems
- Modifications that remove the Disclaimer section
