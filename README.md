<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="art/hero-dark.svg"><img src="art/hero-light.svg" width="100%" alt="Amit Rosen, AI Solutions Architect. Enterprise AI, agents, RAG, observability, FinOps. Below, a sample agent run drawn as a trace: plan, retrieve, act, a check that fails, a second try that passes, and an answer, with the cost of each step."></picture></p>

I'm an AI Solutions Architect at Keshet Media Group. Here I build tools that give coding agents what they're missing: memory, checks and a clear view of what they did.

### Agents you can see and check

<picture><source media="(prefers-color-scheme: dark)" srcset="art/checks-dark.svg"><img src="art/checks-light.svg" width="100%" alt="A change moves through spec, build, checks and review. Review sends it back to build once, then it passes and is approved."></picture>

- **[claudemod](https://github.com/Amitro123/claudemod)** is a set of eleven mods for Claude Code. The one drawn above, `factory`, takes a feature from spec to reviewed pull request. Others track usage, memory and to-dos.
- **[CodeReview-Agent](https://github.com/Amitro123/CodeReview-Agent)** takes a broken page or a failed CI run, reads your code, plans a fix and verifies it in your browser.
- **[grok-bot-control-room](https://github.com/Amitro123/grok-bot-control-room)** is a 3D control room for a team of agents, with live status, approvals and usage. The public demo runs on made-up data.
- **[RedTeamProject](https://github.com/Amitro123/RedTeamProject)** attacks your own LLM system, measures what got through and helps you harden it.

### Agents that remember

<picture><source media="(prefers-color-scheme: dark)" srcset="art/memory-dark.svg"><img src="art/memory-light.svg" width="100%" alt="Entries land in a log. When the same mistake appears a third time, it becomes one rule, once you approve it."></picture>

- **[knowledgeBase-Agent](https://github.com/Amitro123/knowledgeBase-Agent)** is my library of AI tools, papers and tutorials, drawn as a graph and searchable by any agent over MCP.
- **[agent-brain](https://github.com/Amitro123/agent-brain)** logs mistakes, successes and decisions. A pattern becomes a rule only after it repeats and you approve it.
- **[org-context](https://github.com/Amitro123/org-context)** scans the local repos you approve and tells your agent what already exists, with the evidence.
- **[lessons-hook](https://github.com/Amitro123/lessons-hook)** turns your corrections into one-line rules, with a line budget so the file never takes over the context window.

### Documents and daily work

- **[anydocSkill](https://github.com/Amitro123/anydocSkill)** turns PDF, Word, PowerPoint and Excel files into Markdown, including the Hebrew ones most extractors return reversed. It checks the result against the original page and refuses when the text can't be trusted.
- **[morning-briefing-dashboard](https://github.com/Amitro123/morning-briefing-dashboard)** builds a daily kanban board from your inbox, calendar and tasks.
- **[Presentation-skill](https://github.com/Amitro123/Presentation-skill)** builds a full slide deck as one HTML file, left-to-right or right-to-left.
- **[screenshot-context-ocr](https://github.com/Amitro123/screenshot-context-ocr)** turns a Windows screenshot into text you can paste. The image never leaves your machine.

I write about putting AI to work in organizations on [LinkedIn](https://www.linkedin.com/in/amit-rosen-331732140).

<sub>The pictures are plain SVG, drawn by [a short Python script](art/build.py).</sub>
