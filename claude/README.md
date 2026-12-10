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

## 也有在用的第三方 plugins（不收原始碼，從上游安裝）

這些不是我寫的。本 repo 只放指向上游的設定，裝到的永遠是上游最新版。

### 已收進 `hcx05-skills` marketplace

`marketplace.json` 裡的 `source` 直接指向上游 GitHub repo：

| plugin | 作者 | 上游 | 安裝 |
|---|---|---|---|
| `caveman` | Julius Brussee | <https://github.com/JuliusBrussee/caveman> | `claude plugin install caveman@hcx05-skills` |

### 從原 marketplace 安裝

這幾個位在上游 repo 的子目錄。Claude Code 的 plugin `source` 不能指向別人 repo 的子目錄，所以改用它們自己的 marketplace：

| plugin | 作者 | 上游 | 安裝 |
|---|---|---|---|
| `security-guidance` | Anthropic（David Dworken） | <https://github.com/anthropics/claude-plugins-official/tree/main/plugins/security-guidance> | `claude plugin install security-guidance@claude-plugins-official` |
| `design` | Anthropic | <https://github.com/anthropics/knowledge-work-plugins> | `claude plugin marketplace add anthropics/knowledge-work-plugins`，再 `claude plugin install design@knowledge-work-plugins` |
| `engineering` | Anthropic | <https://github.com/anthropics/knowledge-work-plugins> | `claude plugin marketplace add anthropics/knowledge-work-plugins`，再 `claude plugin install engineering@knowledge-work-plugins` |
| `theme-examples` | Anthropic | Claude 桌面版 plugin directory（`anthropic-plugin-directory`） | 在 Claude 桌面版的 plugin directory 安裝 |

新增第三方 plugin 時：上游 repo 根目錄就是 plugin（有 `.claude-plugin/plugin.json`）的，加進 `marketplace.json`，`source` 寫 `{"source": "github", "repo": "owner/repo"}`；在子目錄的，記在上表。

## 新增 skill

1. 建立 `claude/<skill-name>/.claude-plugin/plugin.json` 與 `claude/<skill-name>/skills/<skill-name>/SKILL.md`。
2. 在根目錄 `.claude-plugin/marketplace.json` 的 `plugins` 加一筆，`source` 指向 `./claude/<skill-name>`。
3. 在上表加一列。
