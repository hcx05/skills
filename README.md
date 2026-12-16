# skills

我自己整理的 AI skills。每個工具一個頂層目錄，每個 skill 一個子目錄。

```
skills/
├── .claude-plugin/marketplace.json   # 讓整個 repo 可當 Claude Code plugin marketplace 安裝
└── claude/                           # Claude Code skills / plugins
    ├── claude-pentest-assistant/     # pentest-mentor（原 hcx05/claude-pentest-assistant）
    ├── code-mentor/
    ├── evidence-grounded-planner/
    ├── jinyong-prose-style/
    ├── memory/                       # 從 claude.ai 匯出的記憶
    ├── prose-quality-review/
    └── story-appeal-architect/
```

詳細清單見 [`claude/README.md`](claude/README.md)。

## 安裝

```bash
claude plugin marketplace add hcx05/skills
claude plugin install pentest-mentor@hcx05-skills
```

其他 plugin 把 `pentest-mentor` 換成對應名稱即可。第三方 plugin（caveman 等）的安裝方式見 [`claude/README.md`](claude/README.md)。
