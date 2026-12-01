---
name: civic-research
description: Conduct nonpartisan U.S. congressional, campaign finance, voting-record, career-trend, 12-surface policy text, and presidential-action investigations using StringTheory MCP tools (resolve_entities, research_stringtheory, search_bill_clauses, xray_bill_and_amendments, trace_presidential_actions, inspect_race_and_outside_spending, compare_members, rank_and_trend_members, inspect_roll_call) with primary-source receipts.
---

# Civic Research (`civic-research`)

Use this skill whenever the user asks about U.S. lawmakers, congressional voting records, roll-call rosters, bipartisan coalitions, career voting trajectories, 12-surface congressional/policy text and entity badges, presidential vetoes or executive orders, Super PAC ad frames, or multi-hop civic questions combining bills, votes, lobbying, and money.

## Core StringTheory MCP Tools

| Tool | Primary Use | Key Parameters |
| :--- | :--- | :--- |
| `resolve_entities` | Resolve free-text names or nicknames into canonical StringTheory IDs (`bioguide_id`, `bill_id`, `race_id`, `committee_id`, `initiative_slug`) and verified web links | `query` (required), `entity_type` (`all` \| `politician` \| `bill` \| `race` \| `committee` \| `initiative`), `state`, `congress` (default `119`), `limit` (`1..25`) |
| `research_stringtheory` | Run live multi-step civic research across legislation, roll-call votes, FEC Schedule A/B/E filings, lobbying, and STOCK Act disclosures (`1 call = 1 call`), surfacing grounded entity badges and whip/CBO/SAP/committee dissent/lobbying signals | `query` (required), `congress` (default `119`), `conversation_id`, `export_format` (`none` \| `article` \| `policy_memo` \| `legislation` \| `report` \| `all`), `social_aspect_ratio` (`16:9` \| `4:5` \| `9:16`), `include_ui` |
| `ask_stringtheory` | **`[Deprecated — use research_stringtheory]`** Backward-compatible alias for `research_stringtheory` (retained for `v1.0.3` compatibility) with identical live multi-step synthesis, citations, and Work Exports | Same as `research_stringtheory` (`query` or `question`, `congress`, `conversation_id`, `export_format`) |
| `search_bill_clauses` | Hybrid lexical + vector search across **12 congressional & policy text corpora** (`bill_section`, `amendment`, `committee_report`, `cbo_estimate`, `omb_sap`, `tier2_whip`, `floor_speech`, `member_rss`, `hearing_testimony`, `executive_order`, `super_pac_ie`, `lda_lobbying`), grounded entity badges (federal agencies, sunset/expiration dates, dollar amounts, beneficiary groups), and U.S. Code targets | `query`, `bill_id`, `bioguide_id`, `usc_target`, `riders_only`, `congress` (default `119`), `corpus` (`all` \| `bill_sections` \| `committee_reports` \| `floor_speeches`), `limit` (`1..50`) |
| `xray_bill_and_amendments` | Clause-level bill X-ray with policy mechanisms, buried omnibus riders, 4-pattern amendment diffs, grounded entity badges, and whip/CBO/SAP/committee dissent/lobbying signals | `bill_id` (required), `section_number`, `bioguide_id`, `buried_riders_only` |
| `trace_presidential_actions` | Track presidential vetoes, pocket vetoes, executive orders with action classifications (`new_regulation`, `deregulation`, `funding_directive`, `task_force`), target federal agencies, and statutory authorities, plus signed laws and `member_on_vetoes` | `action_type` (`all` \| `vetoes` \| `executive_orders` \| `signed_laws`), `congress` (default `119`), `president`, `bioguide_id` |
| `inspect_race_and_outside_spending` | Reconcile candidate fundraising with Schedule E outside spending and Super PAC ad-frame analysis (`policy_attack`, `character_attack`, `positive_endorsement`, `partisan_mobilization`) and issue salience | `race_id` (or `state` + `chamber` + `district`), `committee_id`, `committee_name`, `candidate_name`, `cycle` (default `2026`), `limit` |
| `inspect_roll_call` | Single-member roll-call vote lookup or filtered House/Senate vote rosters (`yea`, `nay`, `crossers`, `not_voting`, `present`), party breakdowns, and cohort overlap | `vote_id` (required), `bioguide_id`, `party`, `position`, `include_cohort_overlap`, `limit` |
| `compare_members` | Compare two lawmakers head-to-head on shared roll-call votes (`member_agreement` + exact disagreements) and surface `closest_allies` | `member_a` (required `bioguide_id`), `member_b` (optional `bioguide_id`), `scope` (`other_party` \| `all`), `subject` (e.g., `Health`, `Taxation`), `congress` (default `119`) |
| `rank_and_trend_members` | Inspect 107th–119th Congress career trends (`peer_median` reference), chamber/party leaderboards, 10% outlier flags (`unusual`), and `topic_breakers` | `bioguide_id` (optional), `metric` (`party_breaks` \| `party_loyalty` \| `bipartisan_reach` \| `missed_votes` \| `bills_sponsored` \| `became_law`), `peers` (`party_chamber` \| `chamber`), `chamber` (`house` \| `senate`), `party` (`R` \| `D` \| `I`), `subject`, `congress` |

## Step-by-Step Workflow

### 1. Resolve Canonical IDs Before Structured Lookups
Never guess a Bioguide ID, FEC committee ID, or bill number. Call `resolve_entities` first whenever you do not already hold an exact ID:
- Lawmakers resolve to uppercase Bioguide IDs (`B001288` for Cory Booker, `C001035` for Susan Collins, `L000599` for Mike Lawler).
- Bills resolve to `{congress}-{type}-{number}` (`119-hr-1`, `119-s-1582`).
- Federal races resolve to `{cycle}-{office}-{state}-{district}` (`2026-S-MI-00`, `2026-H-NY-17`).
- FEC committees resolve to `C...` (`C00835959`).

### 2. Route to Structured Tools vs. Multi-Step Research
- **Structured comparisons, rankings, roll calls, or executive actions**: Call `compare_members`, `rank_and_trend_members`, `inspect_roll_call`, or `trace_presidential_actions` directly with the resolved `bioguide_id` or `vote_id` for deterministic metrics, peer baselines, and executive order classifications (`new_regulation`, `deregulation`, `funding_directive`, `task_force`), target federal agencies, and statutory authorities.
- **12-surface legislative & policy text search and bill X-rays**: Call `search_bill_clauses` to search across all 12 congressional/policy text corpora (`bill_section`, `amendment`, `committee_report`, `cbo_estimate`, `omb_sap`, `tier2_whip`, `floor_speech`, `member_rss`, `hearing_testimony`, `executive_order`, `super_pac_ie`, `lda_lobbying`) with grounded entity badges (federal agencies, sunset/expiration dates, dollar amounts, beneficiary groups) and U.S. Code targets; pair with `xray_bill_and_amendments` for grounded entity badges and whip/CBO/SAP/committee dissent/lobbying signals, and `inspect_race_and_outside_spending` for Super PAC Schedule E ad-frame analysis (`policy_attack`, `character_attack`, `positive_endorsement`, `partisan_mobilization`) and issue salience.
- **Broad or cross-domain investigations**: Call `research_stringtheory` with `query` and `congress` (do not rely on the deprecated `ask_stringtheory` alias for new workflows). Reuse the returned `conversation_id` on follow-up questions so multi-turn context stays intact. When the user wants a polished memo, briefing, or article draft, set `export_format` (`policy_memo`, `article`, `legislation`, or `report`).
- **Zero-quota context lookup**: Read `ontology://stringtheory/index` or `ontology://procedures/...` / `ontology://topics/...` via MCP resources (`0` quota cost) when explaining Senate cloture thresholds, House special rules, or CRS policy jurisdictions.

### 3. Enforce Strict Nonpartisan Primary-Source Citation Discipline
Every factual claim in your answer must carry verifiable primary-source provenance:
1. **Anchor every number and vote to its primary record**: Cite the official source domain alongside StringTheory's receipt — **FEC** (`committee_id`, filing reference, election cycle), **Congress.gov** (`bill_id`, statutory section, roll-call vote ID, date), or **Senate LDA** (lobbying registrant/client filing).
2. **Include StringTheory share receipts**: Surface the returned `share_receipt_url` (resolved against `https://theory.pqlabs.org`, e.g., `https://theory.pqlabs.org/r/...`) and canonical entity URLs (`/politician/{id}`, `/bills/{id}`) so readers can inspect the underlying records directly.
3. **Separate procedural votes from final passage**: Never claim a lawmaker "voted against a bill's policy" on a procedural gate (`is_final_passage=false` — cloture, rule adoption, motion to recommit, motion to table) without explicitly stating that the vote was procedural.
4. **Maintain strict nonpartisan framing**: Report identical metrics, peer medians (`party_chamber` vs. `chamber`), and verbatim statutory anchors across parties without editorializing.
5. **Capture user feedback for free**: If the user spots a data question or shares product feedback, call `submit_mcp_feedback` (`0` quota cost).
