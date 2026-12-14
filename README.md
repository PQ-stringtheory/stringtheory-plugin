<h1 align="center">StringTheory — Official MCP Server & Civic Research Skills</h1>

<p align="center">
  <strong>Connect the dots. Find the story.</strong><br/>
  Nonpartisan U.S. money-in-politics, congressional voting records, clause-by-clause bill text X-rays, Day-0 committee hearings, lobbying disclosures, STOCK Act trades, and verifiable primary-source receipts for AI agents.
</p>

<p align="center">
  <a href="https://theory.pqlabs.org/developers">Developer Portal</a> ·
  <a href="https://theory.pqlabs.org">Web App</a> ·
  <a href="https://theory.pqlabs.org/privacy">Privacy Policy</a> ·
  <a href="https://theory.pqlabs.org/terms">Terms of Service</a>
</p>

---

## Overview

`PQ-stringtheory/stringtheory-plugin` is the official unified plugin and Model Context Protocol (MCP) package for **StringTheory** (`https://theory.pqlabs.org/api/mcp`).

A single repository builds cleanly into isolated release targets for **Google Antigravity**, **Gemini CLI**, **Anthropic Claude Code & Claude Connectors**, **OpenAI ChatGPT & Codex**, and the **Official MCP Registry** (`org.pqlabs/stringtheory`) — bundling:

- **Remote Streamable HTTP MCP Server** (`https://theory.pqlabs.org/api/mcp`) exposing the **12-tool v3 default catalog**: **`10` orthogonal `v3_primitives`** (`compact_for_agent=true` by default + `as_of` temporal fencing) + **`research_stringtheory`** + free **`submit_mcp_feedback`** (`11` billable tools at `1 call = 1 call`, `submit_mcp_feedback` at `0` quota). All 18 legacy tool names continue to work silently in `tools/call` and via `?toolset=legacy`, while `?toolset=v3_primitives` (or `X-MCP-Toolset: v3_primitives`) exposes the 10 primitives alone.
- **Google A2UI 1.0 (`ui://stringtheory/*`) Interactive Exhibits**: Pass `include_ui=true` on any of the 12 tools to weave live interactive MCP App UI exhibits directly alongside compact agent JSON.
- **4 v3-First Agent Skills** (`civic-research`, `bill-xray`, `money-to-vote-tracing`, `newsroom-receipt-verification`) encoding primary-source citation discipline (Congress.gov, House Clerk, Senate LIS, FEC, Senate LDA, Federal Register, House/Senate STOCK Act PTRs), Day-0 hearing & committee-referral recovery, 4-signal cross-Congress lineage, Poison-Pill Say-vs-Do + caucus-symmetric Independent checks, un-summed 24/48-hr FEC overlay handling, fail-closed abstention guardrails, and strict correlation-vs-causation boundaries.
- **Dual Authentication**:
  1. **1-Click OAuth 2.1 Sign-In (PKCE)** — sign in directly in your browser when prompted by your IDE or AI client (includes **Free `5 calls/day`** instantly, or inherits your paid plan).
  2. **Headless / CI API Keys (`Bearer st_live_...`)** — mint scoped keys at [theory.pqlabs.org/developers](https://theory.pqlabs.org/developers) for automated workflows, CLI agents, and team environments.

---

## Quick Install Across AI Tools

### 1. Google Antigravity

Install directly from GitHub or the Antigravity Agent Marketplace:

```bash
agy plugin install PQ-stringtheory/stringtheory-plugin
```

- **OAuth 2.1 Sign-In**: Click **Sign in** when prompted in Antigravity's Plugins Manager to connect your StringTheory account in one click.
- **Optional API Key (`Bearer st_live_...`)**: In `~/.gemini/config/mcp_config.json`:
  ```json
  {
    "mcpServers": {
      "stringtheory": {
        "serverUrl": "https://theory.pqlabs.org/api/mcp",
        "headers": {
          "Authorization": "Bearer st_live_YOUR_API_KEY"
        }
      }
    }
  }
  ```

---

### 2. Gemini CLI

Install as a Gemini CLI extension (bundles `gemini-extension.json`, `GEMINI.md`, and the remote MCP server):

```bash
gemini extensions install https://github.com/PQ-stringtheory/stringtheory-plugin
```

- On first tool invocation, Gemini CLI launches the OAuth 2.1 browser flow automatically, or you can pass an `Authorization: Bearer st_live_...` header in `~/.gemini/settings.json`.

---

### 3. Anthropic Claude (`Claude Code` & `Claude.ai Connectors`)

#### Claude Code (Full Plugin: MCP + 4 Skills)

```bash
claude plugin marketplace add PQ-stringtheory/stringtheory-plugin
claude plugin install stringtheory
```

#### Claude Code (Direct MCP Server Only)

```bash
# Interactive OAuth 2.1 Sign-In
claude mcp add --transport http stringtheory https://theory.pqlabs.org/api/mcp

# Or with a headless st_live_... API key
claude mcp add --transport http stringtheory https://theory.pqlabs.org/api/mcp \
  --header "Authorization: Bearer st_live_YOUR_API_KEY"
```

#### Claude.ai & Claude Desktop Connectors

1. Open **Settings -> Connectors -> Add Custom Connector**.
2. Enter URL: `https://theory.pqlabs.org/api/mcp`
3. Complete the **1-click OAuth 2.1 Sign-In** flow in your browser.

---

### 4. ChatGPT & OpenAI Codex

#### ChatGPT Connectors / Developer Mode

1. Open **Settings -> Connectors -> Create** (MCP Server).
2. Set MCP Server URL to `https://theory.pqlabs.org/api/mcp` and complete OAuth 2.1 sign-in.

#### OpenAI Codex CLI & Codex Plugin Directory (`.codex-plugin`)

Install from the Codex Plugin Directory (or download the `.zip` archive from GitHub Releases), or add directly to `~/.codex/config.toml`:

```toml
[mcp_servers.stringtheory]
url = "https://theory.pqlabs.org/api/mcp"
# Optional for headless API key auth (omit to use interactive OAuth 2.1):
bearer_token_env_var = "STRINGTHEORY_API_KEY"
```

---

## 12 StringTheory v3 Default MCP Tools

Every billable tool call is metered flat at **`1 call = 1 call`** — even multi-step `research_stringtheory` investigations. Protocol handshakes (`initialize`, `tools/list`, `resources/list`, `resources/read`, `prompts/list`), `ontology://` resource reads, `ui://` exhibit reads, and `submit_mcp_feedback` cost **`0` quota**.

### What's New in `v2.0.0`

- **12-Tool v3 Default Catalog (`10` `v3_primitives` + `research_stringtheory` + free `submit_mcp_feedback`)**: Default `/api/mcp` `tools/list` now delivers the 12 streamlined v3 tools (`compact_for_agent=true` by default, `as_of` temporal fencing, explicit `*_truncated` / `*_total_count` disclosures, and selective drill-down). Existing integrations calling legacy tool names continue to work silently in `tools/call` and via `?toolset=legacy`, while `?toolset=v3_primitives` exposes the 10 primitives alone.
- **Woven Google A2UI 1.0 MCP App Exhibits (`include_ui=true`)**: Every tool binds to a dedicated `ui://stringtheory/*` MCP App surface (`ui://stringtheory/v3/*`, `ui://stringtheory/research-workspace`, `ui://stringtheory/feedback-receipt`) for interactive bill X-rays, roll-call tallies, claim verdicts, money trails, and radar cards.
- **Day-0 Committee Hearings, Referral Recovery & Nominations**: 1-call `inspect_hearing_or_nomination` surfaces Day-0 `-m-` committee meetings with `day_zero_pending_gpo_transcript`, uncut `witnesses`, `documents`, `member_stances`, `witness_stances`, `related_committee_bills`, and `related_past_hearings`.
- **4-Signal Cross-Congress Lineage (`113th–119th`) & Primary Texts**: `inspect_bill_and_lineage` and `search_primary_texts` span 8 primary corpora (`bill_sections`, `committee_reports`, `floor_speeches`, `hearings`, `executive_orders`, `lobbying_stances`, `whip_notices`, `omb_sap`), stripping `<DELETED>` GPO XML automatically.
- **Un-Summed 24/48-Hr FEC Overlays, `stock_trades_scope`, Poison-Pill & Caucus-Symmetric Rules**: `follow_the_money` reconciles Form 3/3P fundraising against separate periodic vs. 24/48-hr Schedule E overlays, 2-hop `LD-2 -> LD-203` trails, and `pre_action_conflicts_only` vs. `all_disclosed_ptrs` (`#page=N` PDF provenance), while `inspect_politician_record` and `inspect_vote_and_chamber` apply Poison-Pill Say-vs-Do and caucus-symmetric Independent checks.

| Tool | Category | Key Parameters & A2UI 1.0 Exhibit |
| :--- | :--- | :--- |
| `resolve_record` | Entity Resolution | Fuzzy-resolve lawmakers (`bioguide_id`), bills (`bill_id`), federal races (`race_id`), PACs/committees (`committee_id`), organizations, tickers, hearings, executive orders, and policy initiatives (`query`, `url`, `entity_type`, `state`, `congress`, `limit`, `as_of`, `compact_for_agent`, `include_ui`). Exhibit: `ui://stringtheory/v3/resolve-record`. |
| `inspect_bill_and_lineage` | Legislation | Clause-by-clause bill X-ray (`113th–119th`), division/section policy mechanisms, buried omnibus riders, Before-vs-After floor amendment diffs, 4-signal cross-Congress lineage, caucus whip & hearing stances, and pending forecasts (`bill_id` req, `mode`: `overview\|clauses\|amendments\|lineage\|forecasts`, `query`, `section_number`, `buried_riders_only`, `usc_target`, `limit`, `as_of`, `compact_for_agent`, `include_ui`). Exhibit: `ui://stringtheory/v3/bill-lineage`. |
| `search_primary_texts` | Primary Texts | Hybrid lexical + semantic search across 8 congressional & policy corpora with `<DELETED>` GPO XML stripped (`query` req, `corpora`: `bill_sections\|committee_reports\|floor_speeches\|hearings\|executive_orders\|lobbying_stances\|whip_notices\|omb_sap`, `bill_id`, `congress`, `limit`, `as_of`, `compact_for_agent`, `include_ui`). Exhibit: `ui://stringtheory/v3/primary-texts`. |
| `inspect_vote_and_chamber` | Voting Records | House/Senate roll-call votes (`Yea`–`Nay`, `Not Voting`, `Present`, `crossers`), chamber party breakdowns with caucus-symmetric Independent handling, dynamic Break Watch, and forecast/what-if simulation (`vote_id`, `bill_id`, `chamber`: `house\|senate`, `congress`, `mode`: `roll_call\|forecast\|what_if`, `as_of`, `compact_for_agent`, `include_ui`). Exhibit: `ui://stringtheory/v3/vote-chamber`. |
| `inspect_politician_record` | Accountability | Multi-factor vote alignment, Poison-Pill Say-vs-Do context, `electoral_profile` competitiveness baselines, 56-initiative convictions, head-to-head comparisons, `107th–119th` career trends, and full-graph `oppo_defense_sweep` (`bioguide_id`, `member_a`, `member_b`, `mode`: `accountability\|initiatives\|compare\|rank_trend\|oppo_defense_sweep`, `initiative_id`, `window`, `congress`, `limit`, `as_of`, `compact_for_agent`, `include_ui`). Exhibit: `ui://stringtheory/v3/politician-record`. |
| `follow_the_money` | Campaign Finance & PTRs | Reconciles candidate Form 3/3P fundraising, periodic vs. un-summed 24/48-hr Schedule E IE (`For` vs. `Against`), 2-hop `Donor -> PAC -> Candidate` paths, 2-hop `LD-2 -> LD-203` trails, and OCR/electronic STOCK Act PTRs with `#page=N` PDF links (`scope`: `member\|race\|donor\|pac\|organization\|multi_hop_path\|stock_ptrs`, `entity_id`, `target_id`, `stock_trades_scope`: `pre_action_conflicts_only\|all_disclosed_ptrs`, `cycle`, `congress`, `limit`, `as_of`, `compact_for_agent`, `include_ui`). Exhibit: `ui://stringtheory/v3/follow-money`. |
| `inspect_hearing_or_nomination` | Hearings & Nominations | 1-call inspection of Day-0 `-m-` committee meetings (`day_zero_pending_gpo_transcript`, uncut `witnesses`, `documents`, `member_stances`, `witness_stances`, `related_committee_bills`, `related_past_hearings`) and Senate nominations (`record_type`: `auto\|hearing\|nomination`, `id`, `committee_id`, `query`, `congress`, `limit`, `as_of`, `compact_for_agent`, `include_ui`). Exhibit: `ui://stringtheory/v3/hearing-nomination`. |
| `inspect_executive_actions` | Executive Branch | Executive order lineage (`revokes`/`amends`/`superseded_by`), action classifications, target agencies, statutory authorities, OMB SAPs, vetoes, and veto overrides (`eo_number`, `query`, `president_id`, `bill_id`, `congress`, `limit`, `as_of`, `compact_for_agent`, `include_ui`). Exhibit: `ui://stringtheory/v3/executive-actions`. |
| `assess_radar_signals` | Newsroom Radar | Ranked investigative leads & story follow-ups across `defectors`, `buried_riders`, `stock_conflicts`, `dark_money`, `say_vs_do`, `lobbying`, and `hearings` (`window`, `category`, `story_id`, `story_version_id`, `signal_id`, `min_signal_score`, `limit`, `as_of`, `compact_for_agent`, `include_ui`). Exhibit: `ui://stringtheory/v3/radar-signals`. |
| `verify_claim_and_coverage` | Fact-Checking & Coverage | Audits political, voting, statutory, or campaign finance claims (`SUPPORTED`, `CONTRADICTED`, `UNVERIFIED`) with arithmetic & record-identity checks, plus federal coverage / chamber counts via `ontology_uri` (`claim_text`, `ontology_uri`, `congress`, `as_of`, `compact_for_agent`, `include_ui`). Exhibit: `ui://stringtheory/v3/claim-coverage`. |
| `research_stringtheory` | Deep Research | Multi-step civic research engine across bills, votes, FEC filings, 2-to-4 hop civic trails, and STOCK Act PTRs (`1 call = 1 call`) with grounded badges, Social Share Studio cards (`16:9`/`4:5`/`9:16`), and Work Exports (`query`, `question`, `congress`, `conversation_id`, `export_format`, `social_aspect_ratio`, `a2ui_action`, `include_ui`). Exhibit: `ui://stringtheory/research-workspace`. |
| `submit_mcp_feedback` | Feedback (`Free`) | Sends bug reports, data quality notes, or feature requests directly to the StringTheory team at **`0` quota cost** (`message` req, `category`, `rating`, `tool_name`, `client_name`, `context_id`, `include_ui`). Exhibit: `ui://stringtheory/feedback-receipt`. |

---

## 4 Bundled Agent Skills

| Skill | Directory | Focus |
| :--- | :--- | :--- |
| **`civic-research`** | `skills/civic-research/SKILL.md` | Canonical ID resolution, Day-0 hearing & committee-referral recovery, caucus-symmetric roll calls, accountability & career trends, executive-action lineage, `as_of` fencing, fail-closed `MUST_ABSTAIN`, and `include_ui=true` exhibits. |
| **`bill-xray`** | `skills/bill-xray/SKILL.md` | `113th–119th` clause-level statutory X-rays, `<DELETED>`-clean GPO parsing, 4-signal cross-Congress lineage, buried omnibus riders, Before-vs-After amendment diffs, 8-corpus text search, and steelman Pro/Con framing. |
| **`money-to-vote-tracing`** | `skills/money-to-vote-tracing/SKILL.md` | Form 3/3P vs. un-summed 24/48-hr and periodic Schedule E overlays, 2-hop PAC & `LD-2 -> LD-203` trails, `stock_trades_scope` (`pre_action_conflicts_only` vs. `all_disclosed_ptrs`, `#page=N`), Poison-Pill Say-vs-Do checks, and non-causality. |
| **`newsroom-receipt-verification`** | `skills/newsroom-receipt-verification/SKILL.md` | Atomic claim & attack-ad auditing, arithmetic & stage verification, Radar lead discovery & `story_context` synthesis, Day-0 hearing triage, compact honesty, and fail-closed `MUST_ABSTAIN` guardrails. |

---

## Plans & Flat `1 Call = 1 Call` Quotas

Manage your OAuth connections, `st_live_...` API keys, and usage at **[theory.pqlabs.org/developers](https://theory.pqlabs.org/developers)**.

| Tier / Pack | Included Allowance | Auth Methods | Notes |
| :--- | :--- | :--- | :--- |
| **Free** | **`5` calls / day** | OAuth 2.1 Sign-In | Instant zero-key trial across Claude, ChatGPT, Codex, Gemini CLI, and Antigravity |
| **Pro** | **`1,000` calls / month** | OAuth 2.1 + `st_live_...` API keys | Flat `1 call = 1 call` metering across all 11 billable v3 tools |
| **Builder** | **`5,000` calls / month** | OAuth 2.1 + `st_live_...` API keys | Ideal for daily agentic workflows, civic apps, and policy analysts |
| **Scale** | **`20,000` calls / month** | OAuth 2.1 + `st_live_...` API keys | Built for newsrooms, research desks, and high-throughput pipelines |
| **`mcp_2k_pack`** | **`+2,000` calls / pack** | Automatically drawn down after base quota | Top-up add-on pack (`submit_mcp_feedback`, `ontology://`, and `ui://` reads are always `0` cost) |

---

## Repository Layout

```text
stringtheory-plugin/
├── skills/
│   ├── civic-research/SKILL.md
│   ├── bill-xray/SKILL.md
│   ├── money-to-vote-tracing/SKILL.md
│   └── newsroom-receipt-verification/SKILL.md
├── scripts/
│   └── build_targets.py              # Builds isolated claude, antigravity, and codex targets
├── assets/
│   └── logo.png                      # 512x512 StringTheory brand icon (Antigravity, Codex, MCP Registry)
├── plugin.json                       # Google Antigravity root manifest
├── .antigravity-plugin/plugin.json   # Google Antigravity scoped manifest
├── mcp_config.json                   # Google Antigravity MCP server config
├── gemini-extension.json             # Gemini CLI extension manifest
├── GEMINI.md                         # Shared context & citation rules (emitted to rules/AGENTS.md on Antigravity)
├── .claude-plugin/
│   ├── plugin.json                   # Anthropic Claude Code plugin manifest
│   └── marketplace.json              # Anthropic Claude Code marketplace catalog
├── .codex-plugin/plugin.json         # OpenAI ChatGPT & Codex plugin manifest
├── .mcp.json                         # Claude Code & OpenAI Codex MCP server config
├── server.json                       # Official MCP Registry (org.pqlabs/stringtheory)
└── LICENSE                           # Apache-2.0
```

---

## Links & Support

- **Developer Portal & API Keys**: [https://theory.pqlabs.org/developers](https://theory.pqlabs.org/developers)
- **StringTheory Web App**: [https://theory.pqlabs.org](https://theory.pqlabs.org)
- **Privacy Policy**: [https://theory.pqlabs.org/privacy](https://theory.pqlabs.org/privacy)
- **Terms of Service**: [https://theory.pqlabs.org/terms](https://theory.pqlabs.org/terms)
- **Support**: [support@pqlabs.org](mailto:support@pqlabs.org) (or ask your agent to call `submit_mcp_feedback` for free!)

## License

Licensed under the [Apache License 2.0](LICENSE).
