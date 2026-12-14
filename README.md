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

- **Remote Streamable HTTP MCP Server** (`https://theory.pqlabs.org/api/mcp`) with the **18-tool default civic intelligence catalog** (`17` billable + free `submit_mcp_feedback`, preserving the deprecated `ask_stringtheory` alias for compatibility) plus the opt-in **`v3_primitives` compacted 10-primitive toolset** (`?toolset=v3_primitives` / `X-MCP-Toolset: v3_primitives` with `compact_for_agent=true` by default), **12 primary civic & policy text corpora**, **Open Knowledge Format (`ontology://`) Civic Dictionary resources**, and **Google A2UI 1.0 (`ui://stringtheory/*`) interactive exhibits**.
- **4 High-Signal Agent Skills** (`civic-research`, `money-to-vote-tracing`, `bill-xray`, `newsroom-receipt-verification`) teaching strict primary-source citation discipline (Congress.gov, House Clerk, Senate LIS, FEC, Senate LDA, Federal Register, House/Senate STOCK Act PTRs) and correlation-vs-causation guardrails.
- **Dual Authentication**:
  1. **1-Click OAuth 2.1 Sign-In (PKCE)** — sign in directly in your browser when prompted by your IDE or AI client (includes **Free `5 calls/day`** instantly, or inherits your paid plan).
  2. **Headless / CI API Keys (`Bearer st_live_...`)** — mint scoped keys at [theory.pqlabs.org/developers](https://theory.pqlabs.org/developers) for automated workflows, CLI agents, and team environments.

*(Note: Cursor `.cursor-plugin/` distribution was retired on December 9, 2026 and is no longer included in release targets.)*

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

## 18 StringTheory MCP Tools (+ Opt-In `v3_primitives`)

Every billable tool call is metered flat at **`1 call = 1 call`** — even multi-step `research_stringtheory` investigations. Protocol handshakes (`initialize`, `tools/list`, `resources/list`, `resources/read`, `prompts/list`) and `submit_mcp_feedback` cost **`0` quota**.

### What's New in `v1.2.0`

- **Compacted `v3_primitives` Toolset (`?toolset=v3_primitives` / `X-MCP-Toolset: v3_primitives`)**: Opt into the 10 orthogonal, point-in-time (`as_of`) fenced primitives (`resolve_record`, `inspect_bill_and_lineage`, `search_primary_texts`, `inspect_vote_and_chamber`, `inspect_politician_record`, `follow_the_money`, `inspect_hearing_or_nomination`, `inspect_executive_actions`, `assess_radar_signals`, `verify_claim_and_coverage`) with **`compact_for_agent=true`** enabled by default — cutting payload size while preserving every tally, party split, buried rider, witness, receipt, provenance URL, and `*_truncated` / `*_total_count` disclosure.
- **Day-0 Hearings, Committee Q&A & Witness Stances**: `inspect_hearing_or_nomination` and `find_story_leads` / `assess_radar_signals` (`category="hearings"`) surface Day-0 `-m-` committee meetings with `day_zero_pending_gpo_transcript` status, uncut witness panels, `hearing_member_stances`, `hearing_witness_stances`, and related committee bills/past hearings.
- **113th–119th Congress Coverage, Caucus Whips & Dynamic Break Watch**: `xray_bill_and_amendments` / `inspect_bill_and_lineage` and `search_bill_clauses` / `search_primary_texts` span the `113th–119th` Congresses across 12 civic corpora, adding `.gov` pre-vote floor statements, `caucus_whip_positions`, variable-length Break Watch (`expected_defectors_k` / `expected_defectors_sum`), and read-only district competitiveness context (`electoral_profile`).
- **OCR vs. Electronic STOCK Act PTRs & 2-Hop `LD-2 -> LD-203` Trails**: `trace_connections`, `trace_politician_accountability`, and `follow_the_money` surface plain-English `extraction_method` (scanned PDF vs. electronic filing), `#page=N` PDF provenance URLs, `entity_type="organization"` / `"ticker"`, and non-causal 2-hop `LD-2 -> LD-203` lobbying-to-contribution trails (`two_hop_ld203_trails`).
- **Executive Order Lineage & OMB SAPs**: `trace_presidential_actions` / `inspect_executive_actions` expose `revokes` / `amends` / `superseded_by` executive order lineage, action classifications, target agencies, statutory authorities, vetoes, and OMB Statements of Administration Policy.

| Tool | Category | What It Does |
| :--- | :--- | :--- |
| `research_stringtheory` | Deep Research | Primary multi-step civic research engine across bills, clauses, roll-call votes, FEC Schedule A/B/E filings, 2-to-4 hop civic trails, and STOCK Act PTR trades with verified receipts, grounded entity badges, whip/CBO/SAP/committee dissent/lobbying signals, A2UI 1.0 surfaces, Social Share Studio cards (`16:9` / `4:5` / `9:16`), and 4-format Work Exports (`article`, `policy_memo`, `legislation`, `report`). |
| `ask_stringtheory` | Deep Research | **`[Deprecated — use research_stringtheory]`** Backward-compatible alias for `research_stringtheory` (retained for marketplace connector compatibility) with identical live synthesis, citations, and Work Exports. |
| `resolve_entities` | Entity Resolution | Fuzzy-search and resolve lawmakers (`bioguide_id`), bills (`bill_id`), federal races (`race_id`), PACs/committees (`committee_id`), organizations, tickers, hearings, executive orders, and 56 policy initiatives (`initiative_slug`) with canonical deep links. |
| `trace_connections` | Money & Graph | Bounded 2-to-4 hop path traversal (`from` + `to`) across lawmakers, bills, committees, organizations (`entity_type="organization"`), and tickers (`entity_type="ticker"`), plus pre-vote STOCK Act PTR tracing (`t_trade < t_action`, OCR vs. electronic `extraction_method`, `#page=N` PDF URLs), 2-hop Donor -> Super PAC -> Candidate attribution, and 2-hop `LD-2 -> LD-203` trails. |
| `search_bill_clauses` | Legislation | Hybrid full-text + semantic search across **12 congressional & policy text corpora** (`113th–119th` Congress: `bill_section`, `amendment`, `committee_report`, `cbo_estimate`, `omb_sap`, `tier2_whip`, `floor_speech`, `member_rss`, `hearing_testimony`, `executive_order`, `super_pac_ie`, `lda_lobbying`) with `<DELETED>` GPO XML blocks stripped automatically, grounded entity badges, and U.S. Code targets. |
| `xray_bill_and_amendments` | Legislation | Clause-by-clause bill X-ray classifying division/section policy mechanisms, mandates/prohibitions, buried omnibus riders (`buried_riders_only`), 4-pattern Before vs. After floor amendment diffs, grounded entity badges, caucus pre-vote whip positions (`caucus_whip_positions`), hearing Q&A/witness stances, and dynamic Break Watch signals. |
| `generate_arguments` | Legislation | Steelman Pro and Con legislative arguments anchored to exact statutory clauses, OMB Statements of Administration Policy, committee hearing testimony, dollar amounts, roll-call votes, and swing-member coalition signals. |
| `simulate_policy_options` | Legislation & Policy Lab | Closed-loop guarded statutory clause co-pilot enforcing deterministic Requirement Preservation & Anti-Goodhart checks (locked numbers, dates, `shall` modality, protected beneficiaries, zero hallucinated U.S.C./P.L. citations) while ranking options by calibrated passage and bipartisan crossover lift. |
| `get_politician_initiatives` | Accountability | Pre-materialized convictions across 56 policy initiatives, directional stance polarity (`-1.0` to `+1.0`), Effort/Effectiveness/Bipartisanship grades, and peer lift (`CONGRESS_119`, `CONGRESS_118`, `ROLLING_90D`, `ROLLING_365D`, `CAREER`). |
| `inspect_race_and_outside_spending` | Campaign Finance | Reconciles candidate Form 3/3P fundraising with Super PAC Schedule E independent expenditures (periodic + 24/48-hour notices), Support vs. Oppose targeting, attack share, outside-to-campaign ratios, and Super PAC Schedule E ad-frame analysis (`policy_attack`, `character_attack`, `positive_endorsement`, `partisan_mobilization`) with issue salience. |
| `trace_politician_accountability` | Accountability | Combines 6-driver roll-call alignment context with donor-vote/donor-bill deltas, 2-hop Super PAC attribution, 2-hop `LD-2 -> LD-203` trails, committee `hearing_stances`, read-only district `electoral_profile`, 'Say vs. Do' consistency receipts, and pre-vote STOCK Act PTR conflict receipts (`t_trade < t_vote`, `#page=N`). |
| `inspect_roll_call` | Voting Records | Inspects recorded House or Senate roll-call votes with single-member lookup (`bioguide_id`), filtered member rosters (`yea`, `nay`, `crossers`, `not_voting`, `present`), party breakdowns, dynamic Break Watch, receipts, and optional cohort overlap across states, cycles, committees, and PAC donors. |
| `compare_members` | Voting Records | Head-to-head roll-call agreement rate, exact roll-call disagreements filtered by policy subject, and `closest_allies` (`other_party` bipartisan allies or `all` chamber peers). |
| `rank_and_trend_members` | Voting Records | Multi-Congress career trajectories (107th–119th Congress vs. `peer_median`), chamber/party leaderboards (`party_breaks`, `party_loyalty`, `bipartisan_reach`, `missed_votes`, `bills_sponsored`, `became_law`), and 10% outlier checks. |
| `trace_presidential_actions` | Executive Branch | Tracks presidential vetoes, pocket vetoes, executive orders with action classifications (`new_regulation`, `deregulation`, `funding_directive`, `task_force`), target federal agencies, and statutory authorities, plus signed laws and veto-override roll-call votes (`member_on_vetoes`). |
| `verify_political_claim` | Fact-Checking | Audits political, voting, statutory, or campaign finance claims with arithmetic and record-identity checks, returning `SUPPORTED`, `CONTRADICTED`, or `UNVERIFIED` plus `/r/...` evidence receipts. |
| `find_story_leads` | Newsroom | Surfaces ranked investigative story leads across `defectors`, `buried_riders`, `stock_conflicts`, `dark_money`, `say_vs_do`, `lobbying` (2-hop `LD-2 -> LD-203` trails), and `hearings` (Day-0 `-m-` committee meetings, Q&A stances, caucus whip notices) over configurable windows (`24h`, `7d`, `30d`, `119th`). |
| `submit_mcp_feedback` | Feedback (`Free`) | Sends bug reports, data quality notes, or feature requests directly to the StringTheory team at **`0` quota cost**. |

> **Opt-in `v3_primitives` Mapping (`?toolset=v3_primitives`):** `resolve_record`, `inspect_bill_and_lineage` (`overview`/`clauses`/`amendments`/`lineage`/`forecasts`), `search_primary_texts`, `inspect_vote_and_chamber` (`roll_call`/`forecast`/`what_if`), `inspect_politician_record` (`accountability`/`initiatives`/`compare`/`rank_trend`/`oppo_defense_sweep`), `follow_the_money` (`member`/`race`/`donor`/`pac`/`organization`/`multi_hop_path`/`stock_ptrs`), `inspect_hearing_or_nomination` (Day-0 `-m-` & nominations), `inspect_executive_actions` (EO lineage, vetoes, OMB SAPs), `assess_radar_signals`, and `verify_claim_and_coverage`.

---

## 4 Bundled Agent Skills

| Skill | Directory | Focus |
| :--- | :--- | :--- |
| **`civic-research`** | `skills/civic-research/SKILL.md` | Entity resolution, multi-hop civic investigations, Day-0 hearings, member comparisons, career trends, executive action lineage, compact v3 drill-down, and primary-source citation rules. |
| **`money-to-vote-tracing`** | `skills/money-to-vote-tracing/SKILL.md` | Following campaign contributions, 2-hop Super PAC independent expenditures, 2-hop `LD-2 -> LD-203` lobbying trails, and OCR/electronic STOCK Act PTRs (`#page=N`, `t_trade < t_action`) — strictly separating sequence/association from unproven causation. |
| **`bill-xray`** | `skills/bill-xray/SKILL.md` | Clause-level statutory text search (`113th–119th`), `<DELETED>`-clean GPO parsing, buried omnibus rider detection, floor amendment diffs, caucus whip & hearing stances, and steelman Pro/Con analysis. |
| **`newsroom-receipt-verification`** | `skills/newsroom-receipt-verification/SKILL.md` | Atomic fact-checking of political claims, FEC/roll-call arithmetic verification, and evidence-backed investigative lead discovery across defectors, riders, PTRs, dark money, lobbying, and Day-0 hearings. |

---

## Plans & Flat `1 Call = 1 Call` Quotas

Manage your OAuth connections, `st_live_...` API keys, and usage at **[theory.pqlabs.org/developers](https://theory.pqlabs.org/developers)**.

| Tier / Pack | Included Allowance | Auth Methods | Notes |
| :--- | :--- | :--- | :--- |
| **Free** | **`5` calls / day** | OAuth 2.1 Sign-In | Instant zero-key trial across Claude, ChatGPT, Codex, Gemini CLI, and Antigravity |
| **Pro** | **`1,000` calls / month** | OAuth 2.1 + `st_live_...` API keys | Flat `1 call = 1 call` metering across all 17 billable tools |
| **Builder** | **`5,000` calls / month** | OAuth 2.1 + `st_live_...` API keys | Ideal for daily agentic workflows, civic apps, and policy analysts |
| **Scale** | **`20,000` calls / month** | OAuth 2.1 + `st_live_...` API keys | Built for newsrooms, research desks, and high-throughput pipelines |
| **`mcp_2k_pack`** | **`+2,000` calls / pack** | Automatically drawn down after base quota | Top-up add-on pack (`submit_mcp_feedback`, `ontology://`, and `ui://` reads are always `0` cost) |

---

## Repository Layout

```text
stringtheory-plugin/
├── skills/
│   ├── civic-research/SKILL.md
│   ├── money-to-vote-tracing/SKILL.md
│   ├── bill-xray/SKILL.md
│   └── newsroom-receipt-verification/SKILL.md
├── scripts/
│   └── build_targets.py              # Builds isolated claude, antigravity, and codex targets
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
