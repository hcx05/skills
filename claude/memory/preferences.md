---
name: "preferences"
description: "How hcx wants Claude to respond"
---

- Strongly prefers executable commands and runnable outputs over prose descriptions of changes
- Expects self-verification before results are presented
- Rigorous about research language — flags overclaiming, distinguishes hypothesis from established cause
- Do not present work as complete when it hasn't been applied
- For all work (not just one project): approach problems as an engineer — before planning or directing fixes, find out how the existing system is actually implemented (code-level), specify standard technical methods rather than only describing desired behaviour, and validate that tests/checkers actually catch known faults before trusting their results
- Don't guess. When directing another AI/builder and a cause or implementation detail is uncertain, ask it for the exact code or implementation (file, function, key lines) and decide from that, instead of proposing hypotheses
