# ai-video-prompt-shot-list-consistency-checker-20260715

Catch missing fields and expensive duration drift in AI video shot lists before spending generation credits.

## Pain point
Developers are adding AI agents, MCP servers, browser automation, and media generators faster than teams can review their operational risks. This small CLI turns a fuzzy review task into a repeatable local check.

## Why now
July 2026 trend research showed strong interest in terminal-native coding agents, MCP tooling, Chrome DevTools MCP, agent skills, cost controls, and AI media workflows. Lightweight, local-first checkers can be adopted before teams buy heavy platforms.

## Install and run
Requires Python 3.11+ and no third-party packages.

```bash
python src/ai_video_prompt_shot_list_consistency_checker.py examples/shotlist.md
```

## Example
```bash
python src/ai_video_prompt_shot_list_consistency_checker.py examples/shotlist.md; echo exit=$?
```

## Roadmap
- Add brand vocabulary checks
- Estimate provider-specific cost
- Export fixed prompt templates

## License
MIT
