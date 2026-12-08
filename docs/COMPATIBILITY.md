# Compatibility and installation

| Host | Recommended starting path | Validation status |
| --- | --- | --- |
| ChatGPT | Paste the standalone prompt into a conversation or supported project instructions; import skills only if your account exposes this | Not tested |
| Claude / Claude Code | Standalone prompt or native Agent Skills import per host documentation | Not tested |
| Gemini / Gemini CLI | Standalone prompt or native skills on supported clients | Not tested |
| Codex | Native Agent Skills directory using documented discovery settings | Not tested |
| Grok | Standalone prompt in conversation or available custom instructions | Not tested |
| Local / API models | Supply master or selected skill instructions within supported context limits | Not tested |

Do not overwrite host settings automatically. Confirm instruction length, tool permissions and persistence. If the prompt is too long, use core plus relevant specialist skill. Never assume that importing prompts creates agents or schedules. See https://agentskills.io/specification for format details. The installer merely copies files into a directory you select; it does not activate them.
