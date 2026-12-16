---
name: "ipi-cybersecurity-research"
description: "AI cybersecurity research on Indirect Prompt Injection attacks against a locally-running LLM IT-helpdesk agent"
---

- Studies Indirect Prompt Injection (IPI) attacks against LLM-based agents
- Target is a locally-running LLM IT-helpdesk agent ("Victim Agent")
- Central question: whether more sophisticated Attack Planner logic produces more effective adversarial manipulation
- Uses a custom Python framework, Ollama REST APIs, and GPU-separated model instances
- Completed Phase 1 experimentation (exp1–exp5) and generated a research report
- Open questions around intra-round context flooding and defense realism
- Project constants: VICTIM_NUM_CTX=16384, DEFAULT_SIMILARITY_THRESHOLD=0.85, CAMPAIGN_ENGINE_VERSION="v2", DEFAULT_OBSERVABILITY_MODE="white_box", MAX_HISTORY_ROUNDS_IN_PROMPT=5
- Repo was at https://github.com/hcx05/Ai-Cybersecutiry; renamed in Dec 2026 (new name not stated)
- This is their graduation thesis project (畢業專題)
- Advisor did not set specific experiment goals; the attack/victim frameworks and all experiments are self-designed
- Positions the project as offensive-security-focused, not a defense or system-architecture thesis
- Planning to conclude Phase 1 after one bounded exemplification-technique test, then move to Phase 2 (data/persistence attacks)
- Decided to keep Phase 2 (KB/RAG poisoning) on an assumed-breach foothold (KB approval rights assumed, not derived from a successful Phase 1 attack), rather than reverting to the original plan where Phase 2 depended on Phase 1 achieving an unauthorized password reset first
