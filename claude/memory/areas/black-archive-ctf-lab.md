---
name: "black-archive-ctf-lab"
description: "hcx05's BLACK ARCHIVE project — a Halo-themed ARG cybersecurity CTF lab on GitHub, ongoing vulnerability-depth improvements"
---

- Owns/develops GitHub repo hcx05/BLACK-ARCHIVE — a Halo-story-based ARG cybersecurity investigation CTF lab, 3-host Docker environment (FRONTIER/RELAY/ARCHIVE), derived from VulnCastle, targeting HTB-Easy-level difficulty
- Wants to raise the lab's vulnerability technical depth closer to real HTB Easy machines (e.g. CCTV) by swapping in real CVEs, but explicitly does not want technical exploitation to outweigh the narrative/investigative design — asked to optimize only the vulnerability side, keep the story emphasis as-is
- Decided which real CVEs to integrate: CVE-2017-7494 (SambaCry) on the archive host, CVE-2022-0543 (Redis Lua sandbox escape) on the relay host — both fill "hook" spots the lab's own design docs had already flagged for a future real CVE
- Builds/tests this lab locally on a Kali VM using Claude Code; local sessions doing this work have been hitting Claude's cyber-safeguard classifier blocks
- Implemented and locally verified the CVE-2017-7494 (SambaCry) and CVE-2022-0543 (Redis Lua sandbox) swaps on the archive host, via a Docker multi-stage build extracting the vulnerable binaries from vulhub reference images into the existing base image (no narrative/credential/share content touched)
