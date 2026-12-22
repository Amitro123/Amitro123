<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="art/hero-dark.svg"><img src="art/hero-light.svg" width="100%" alt="Amit Rosen. I give coding agents what they’re missing: memory, checks and Hebrew. Eight letter tiles spell the name עמית רוזן backwards, the way an agent often gets it, then trade places until it reads correctly."></picture></p>

I'm an AI solution engineer. I build tools for the places where coding agents go wrong.

### Hebrew that reads in the right order

Extract a Hebrew PDF and you often get every word reversed. It still looks like Hebrew, so nobody notices.

- **[anydocSkill](https://github.com/Amitro123/anydocSkill)** turns PDF, Word, PowerPoint and Excel files into Markdown in reading order. It checks the result against the original page and refuses when the text can't be trusted.
- **[RTL-claude-mod](https://github.com/Amitro123/RTL-claude-mod)** fixes lines that mix Hebrew and English in Claude Code.
- **[Presentation-skill](https://github.com/Amitro123/Presentation-skill)** builds a full slide deck as one HTML file, with right-to-left layout built in.
- **[screenshot-context-ocr](https://github.com/Amitro123/screenshot-context-ocr)** turns a Windows screenshot into text you can paste, in Hebrew or English. The image never leaves your machine.

### Agents that remember

<picture><source media="(prefers-color-scheme: dark)" srcset="art/memory-dark.svg"><img src="art/memory-light.svg" width="100%" alt="Entries land in a log. When the same mistake appears a third time, it becomes one rule, once you approve it."></picture>

- **[agent-brain](https://github.com/Amitro123/agent-brain)** logs mistakes, successes and decisions. A pattern becomes a rule only after it repeats and you approve it.
- **[lessons-hook](https://github.com/Amitro123/lessons-hook)** turns your corrections into one-line rules, with a line budget so the file never takes over the context window.
- **[org-context](https://github.com/Amitro123/org-context)** scans the local repos you approve and tells your agent what already exists, with the evidence.
- **[knowledgeBase-Agent](https://github.com/Amitro123/knowledgeBase-Agent)** is my library of AI links, kept in a Google Sheet and searchable by any agent over MCP.

### Agents that get checked

<picture><source media="(prefers-color-scheme: dark)" srcset="art/checks-dark.svg"><img src="art/checks-light.svg" width="100%" alt="A change moves through spec, build, checks and review. Review sends it back to build once, then it passes and is approved."></picture>

- **[claudemod](https://github.com/Amitro123/claudemod)** is a set of eleven mods for Claude Code. The one drawn above, `factory`, takes a feature from spec to reviewed pull request. Others track usage, memory and to-dos.
- **[CodeReview-Agent](https://github.com/Amitro123/CodeReview-Agent)** takes a broken page or a failed CI run, reads your code, plans a fix and verifies it in your browser.
- **[RedTeamProject](https://github.com/Amitro123/RedTeamProject)** attacks your own LLM system, measures what got through and helps you harden it.

### Also worth a look

- **[morning-briefing-dashboard](https://github.com/Amitro123/morning-briefing-dashboard)** builds a daily kanban board from your inbox, calendar and tasks.
- **[project-rules-generator](https://github.com/Amitro123/project-rules-generator)** scans a repo and writes the rules an agent needs to work in it. `pip install project-rules-generator`
- **[World Cup 2026](https://github.com/Amitro123/World_Cup_2026_prediction_workspace)** is a match predictor that updates win probabilities live from the score and the minute.

Find me on [LinkedIn](https://www.linkedin.com/in/amit-rosen-331732140).

<sub>The pictures are plain SVG, drawn by [a short Python script](art/build.py).</sub>
