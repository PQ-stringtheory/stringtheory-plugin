---
name: money-to-vote-tracing
description: Trace campaign contributions, 2-hop Super PAC independent expenditures, 2-hop LD-2 -> LD-203 lobbying trails, OCR and electronic STOCK Act PTRs, district electoral baselines, and 56-initiative stances without causal leaps.
---

# Money-to-Vote Tracing (`money-to-vote-tracing`)

Use this skill when the user asks who funds a politician or race, how Super PAC outside spending compares to campaign fundraising, how lobbying registrants connect to lobbyist contributions (`LD-2 -> LD-203`), whether a lawmaker traded stocks before a committee or floor action (across scanned OCR PDFs and electronic PTRs), or how donor sectors align with a member's voting record and policy initiatives.

## Core StringTheory MCP Tools

| Tool | Primary Use | Key Parameters |
| :--- | :--- | :--- |
| `trace_connections` (`follow_the_money`) | Bounded 2-to-4 hop civic path traversal (`from` + `to`) OR single-entity/organization/ticker STOCK Act PTR (`t_trade < t_action`, OCR & electronic `#page=N` PDF provenance), 2-hop Donor -> PAC -> Candidate attribution, and 2-hop `LD-2 -> LD-203` lobbying-to-contribution trails (`two_hop_ld203_trails`) | Path mode: `from` + `to`, `max_hops` (`2..4`), `source_type`, `target_type`. Entity mode: `entity` (`bioguide_id`, `bill_id`, `organization_id`, or `ticker`), `entity_type` (`organization` \| `ticker` \| ...), `target_kind` (`all` \| `stock_trades` \| `pac_flows`). In `v3_primitives`: `follow_the_money(scope=..., entity_id=..., target_id=..., stock_trades_scope=...)` |
| `trace_politician_accountability` (`inspect_politician_record`) | Retrieve multi-factor vote alignment context, donor-vote/donor-bill deltas, 2-hop Super PAC attribution, 2-hop `LD-2 -> LD-203` trails, committee `hearing_stances`, read-only district competitiveness context (`electoral_profile`: Cook PVI, margin), 'Say vs. Do' flips, and pre-vote STOCK Act PTR receipts | `bioguide_id` (required), `sector` (optional, e.g., `Health & Pharma`, `Defense & Aerospace`), `congress`, `mode` (`accountability` \| `oppo_defense_sweep` in `v3_primitives`) |
| `inspect_race_and_outside_spending` (`follow_the_money`) | Reconcile candidate Form 3/3P fundraising with Super PAC Schedule E independent expenditures (periodic + 24/48-hour notices), Support vs. Oppose targeting, attack share, ad-frame analysis, and outside-to-campaign ratio | `race_id` (e.g., `2026-S-MI-00`, `2026-H-NY-17`) OR `state` + `chamber` (`senate` \| `house` \| `president`) + `district`, `cycle` |
| `get_politician_initiatives` (`inspect_politician_record`) | Inspect pre-materialized convictions across 56 policy initiatives, directional stance polarity (`-1.0` to `+1.0`), Effort/Effectiveness/Bipartisanship grades, and peer lift | `bioguide_id` (or `initiative_id`), `window_key` / `window` (`CONGRESS_119` \| `CONGRESS_118` \| `ROLLING_90D` \| `ROLLING_365D` \| `CAREER`), `limit` (`1..56`) |

## Step-by-Step Workflow

### 1. Resolve Entities First
If you do not have exact canonical IDs (`bioguide_id`, `race_id`, `committee_id`, `organization_id`, `ticker`, or `bill_id`), call `resolve_entities` / `resolve_record` first.

### 2. Trace Direct, Outside, Lobbying, and PTR Flows
- **Race-wide money & outside spending**: Call `inspect_race_and_outside_spending` (or `follow_the_money(scope="race")`) to separate candidate campaign committee receipts (FEC Form 3/3P) from outside independent expenditures (FEC Schedule E `support` vs. `oppose`, keeping periodic filings and 24/48-hour notices reconciled). Always report **For** vs. **Against** independent expenditures separately — opposing spending paid *against* an opponent is not money given *to* a candidate's campaign.
- **2-hop Super PAC, `LD-2 -> LD-203` trails & STOCK Act PTRs**: Call `trace_connections` (`entity=<bioguide_id>`, `entity_type="organization"` or `"ticker"`, or `follow_the_money(scope="stock_ptrs", stock_trades_scope="all_disclosed_ptrs")` for full PTR history beyond `pre_action_conflicts_only`). Check `*_truncated` / `*_total_count` in compacted v3 mode and drill down selectively (`compact_for_agent=false` only when an uncompacted list is required).
- **OCR vs. electronic PTR provenance**: Render `extraction_method` in plain English (scanned PDF disclosure vs. electronic filing), include `#page=N` PDF provenance URLs when present, and note `organization_id` / `sector_id` linkage.
- **Specific entity-to-entity paths**: Call `trace_connections` with `from` and `to` (`max_hops=3` or `4`) or `follow_the_money(scope="multi_hop_path", entity_id=..., target_id=...)`.

### 3. Connect Financial & Electoral Context to Legislative Record
- Pair `trace_politician_accountability` (including `electoral_profile` Cook PVI/competitiveness context and `hearing_stances`) with `get_politician_initiatives` (`mode="initiatives"`) to check whether a single roll-call vote matches or diverges from the lawmaker's broader legislative record.

## Mandatory Methodological & Causation Guardrails

1. **Correlation and sequence — NEVER unproven quid-pro-quo causation**:
   - Report campaign contributions, employee-donor totals, Super PAC independent expenditures, 2-hop `LD-2 -> LD-203` lobbying-to-contribution trails, and STOCK Act trades alongside roll-call votes as **verified chronological sequence, co-occurrence, or statistical association** — never assert bribery, corruption, or quid-pro-quo causation.
2. **Distinguish PAC vs. individual employee contributions**:
   - Keep corporate/trade PAC contributions (`pac_total_usd`) distinct from individual employee donations (`employee_total_usd`).
3. **Enforce strict temporal ordering (`t_trade < t_action`) and scope honesty on STOCK Act trades**:
   - Only cite PTRs as pre-vote trades when `transaction_date` strictly precedes the committee action or floor vote (`days_before_vote > 0`, `point_in_time_valid: true`). Never report `0` pre-action conflicts (`pre_action_conflicts_only`) as `"0 stock trades"` overall without checking `all_disclosed_ptrs`.
4. **Respect `finance_coverage_status` & zero jargon**:
   - Distinguish `legislative_only` coverage from `$0` raised. Read `ontology://fec_rules/...` (`0` quota cost) when explaining FEC/STOCK rules, and never print internal database, graph, or ML model names.
5. **Cite every hop's filing receipt**:
   - Include `DonorHopFilingRef`, `PACHopFilingRef`, LDA LD-2/LD-203 filing IDs, `PTRTradeID` / `FilingID` with `#page=N` PDF links, `receipt_ids`, and `share_receipt_url` (`https://theory.pqlabs.org/r/...`).
