# Claude skills

每個子目錄是一個獨立的 Claude Code plugin（`.claude-plugin/plugin.json` + `skills/<name>/SKILL.md`）。
`claude-pentest-assistant/` 保留原 repo 的完整結構（含 tests、LICENSE、THIRD_PARTY_NOTICES）。

## 自己寫的

| 目錄 | 用途 |
|---|---|
| [`claude-pentest-assistant/`](claude-pentest-assistant/) | `pentest-mentor` 3.0.0：蘇格拉底式滲透測試導師，含 ledger、discovery mode、session 錄製成 `walkthrough.md` |
| [`code-mentor/`](code-mentor/) | 引導式程式教學：講到機制層、給積木不給成品，透過實作看懂目標 code（whitebox／資安審計） |
| [`evidence-grounded-planner/`](evidence-grounded-planner/) | 先研究、再讓人決策的規劃與決策支援流程 |
| [`jinyong-prose-style/`](jinyong-prose-style/) | 撰寫、續寫、改寫或潤飾中文武俠／仙俠小說正文 |
| [`prose-quality-review/`](prose-quality-review/) | 審閱中文小說正文的文筆品質 |
| [`story-appeal-architect/`](story-appeal-architect/) | 診斷並重構小說大綱、人物線與劇情節點 |

## 也有在用的第三方 plugins（未收錄原始碼）

這些不是我寫的，只記錄來源，從原 marketplace 安裝：

| plugin | 來源 |
|---|---|
| `caveman` | Julius Brussee，<https://github.com/JuliusBrussee> |
| `security-guidance` | Anthropic，<https://github.com/anthropics/claude-plugins-official/tree/main/plugins/security-guidance> |
| `design` | Anthropic `knowledge-work-plugins` |
| `engineering` | Anthropic `knowledge-work-plugins` |

## 新增 skill

1. 建立 `claude/<skill-name>/.claude-plugin/plugin.json` 與 `claude/<skill-name>/skills/<skill-name>/SKILL.md`。
2. 在根目錄 `.claude-plugin/marketplace.json` 的 `plugins` 加一筆，`source` 指向 `./claude/<skill-name>`。
3. 在上表加一列。
