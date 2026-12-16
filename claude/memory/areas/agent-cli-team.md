---
name: "agent-cli-team"
description: "hcx's `agent` Windows CLI project — manager/worker team of Claude Code, Codex and Antigravity (agy) CLIs; read for design constraints and scope"
---

- Building a Windows CLI tool called `agent` that turns the Claude Code, Codex and Antigravity (agy) CLIs into a hierarchical team: one manager plus workers, the user talks only to the manager, workers talk only to the manager
- Roles must be configurable (not hard-coded), and it must also work with only two models: one manager and one worker
- v1 constraints: native Windows PowerShell / Windows Terminal, Python with the standard library and few packages, subprocess + JSON/JSONL, no API keys, no daemon, no database, no large agent framework; keep it simple and maintainable
- Describes themselves as a junior developer, not a professional software engineer, so wants simple architecture over engineering perfection
- Wants the technical evaluation, architecture and phased plan settled before any code is written
- Agreed architecture: Python + subprocess + JSON/JSONL + per-CLI adapters, one CLI subprocess per turn, continuity via session IDs
- Decisions: inherit each official CLI's own permissions/settings (no stricter, no looser, no dangerous auto-approve flags; if headless can't get approval, report `blocked` and the manager asks the user); Git optional (agent team should handle any kind of task, not only software); roles named by unique IDs like `manager`, `w1`, `w2` (not CLI names); simple file-overlap check only, no locks/worktrees; user messages queue until the manager's current turn ends, `/interrupt` tries to stop immediately, no rollback of files
- Currently can only run Claude Code and Antigravity CLI (not Codex); v1 priority is one manager + one worker cycle (dispatch → worker runs → worker asks → manager answers → worker finishes → manager reports), then second worker, parallelism, dynamic model list, usage checks
- Wants an MVP spec and a list of required Windows tests before any full development
