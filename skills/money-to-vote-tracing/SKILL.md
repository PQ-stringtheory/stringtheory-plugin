---
name: money-to-vote-tracing
description: Reconcile candidate Form 3/3P fundraising, un-summed 24/48-hour vs. periodic Schedule E overlays, 2-hop PAC and LD-2 -> LD-203 lobbying trails, OCR/electronic STOCK Act PTRs (stock_trades_scope), Poison-Pill Say-vs-Do context, and caucus-symmetric Independents with StringTheory v3 primitives.
---

# Money-to-Vote Tracing (`money-to-vote-tracing`)

Use this skill whenever the user asks who funds a politician or federal race, how Super PAC outside spending compares to direct candidate fundraising, how lobbying registrants connect to lobbyist contributions (`LD-2 -> LD-203`), whether a lawmaker traded stocks before a committee or floor action (across scanned OCR PDFs and electronic PTRs), or how donor sectors align with a member's voting record and policy initiatives.

## Core v3 Default MCP Tools

| Tool | Primary Use | Key Parameters & UI Exhibit |
| :--- | :--- | :--- |
| `resolve_record` | Resolve free-text lawmakers, races (`2026-S-MI-00`), FEC committees (`C...`), organizations, tickers, or bills into canonical IDs | `query`, `url`, `entity_type`, `state`, `congress`, `limit`, `as_of`, `compact_for_agent`, `include_ui` -> `ui://stringtheory/v3/resolve-record` |
| `follow_the_money` | Reconcile Form 3/3P direct fundraising, periodic vs. 24/48-hr Schedule E IE (`For` vs. `Against`), 2-hop `Donor -> PAC -> Candidate`, 2-hop `LD-2 -> LD-203` trails, and STOCK Act PTRs | `scope` (`member` \| `race` \| `donor` \| `pac` \| `organization` \| `multi_hop_path` \| `stock_ptrs`), `entity_id`, `target_id`, `stock_trades_scope` (`pre_action_conflicts_only` \| `all_disclosed_ptrs`), `cycle`, `congress`, `limit`, `as_of`, `compact_for_agent`, `include_ui` -> `ui://stringtheory/v3/follow-money` |
| `inspect_politician_record` | Multi-factor vote alignment, donor/STOCK alignment signals, `hearing_stances`, `electoral_profile` (Cook PVI/margin), Say-vs-Do reversals, 56-initiative convictions, and full-graph `oppo_defense_sweep` | `bioguide_id`, `member_a`, `member_b`, `mode` (`accountability` \| `initiatives` \| `compare` \| `rank_trend` \| `oppo_defense_sweep`), `initiative_id`, `window`, `congress`, `limit`, `as_of`, `compact_for_agent`, `include_ui` -> `ui://stringtheory/v3/politician-record` |
| `inspect_vote_and_chamber` | Verify exact `Yea`–`Nay` tallies, procedural vs. final-passage status (`is_final_passage`), and caucus-symmetric Independent party breakdowns | `vote_id`, `bill_id`, `chamber`, `congress`, `mode`, `as_of`, `compact_for_agent`, `include_ui` -> `ui://stringtheory/v3/vote-chamber` |
| `inspect_bill_and_lineage` | Inspect floor amendments and buried omnibus riders before classifying any vote as a Say-vs-Do flip | `bill_id`, `mode` (`overview` \| `clauses` \| `amendments` \| `lineage`), `section_number`, `buried_riders_only`, `as_of`, `compact_for_agent`, `include_ui` -> `ui://stringtheory/v3/bill-lineage` |

## Step-by-Step Workflow

### 1. Resolve Entities, Fence `as_of` & Enable `include_ui=true`
- Call `resolve_record` first if you lack exact canonical IDs (`bioguide_id`, `race_id`, `committee_id`, `organization_id`, `ticker`, or `bill_id`). Ask to clarify if an ambiguous name returns `>= 2` matches without distinguishing context.
- Pass `as_of` on every call when auditing a point-in-time race, vote, or filing cutoff, and set `include_ui=true` when the client supports MCP App exhibits (`ui://stringtheory/v3/follow-money`, `ui://stringtheory/v3/politician-record`).
- Default `compact_for_agent=true` returns trimmed arrays with explicit `*_truncated` / `*_total_count` disclosures — inspect those counts and drill down selectively (`compact_for_agent=false` only when full lists are genuinely required).

### 2. Reconcile Money Channels & Un-Summed 24/48-Hr FEC Overlays (`follow_the_money`)
- **Direct candidate fundraising vs. outside spending (`scope="race"` or `"member"`)**:
  - Separate candidate campaign committee receipts (FEC Form 3/3P `direct_total`) from outside Super PAC Schedule E independent expenditures (`ie_support_amount` **For** vs. `ie_oppose_amount` **Against**). Opposing IE paid *against* an opponent is never money given *to* a candidate's campaign.
- **Un-summed 24/48-hour FEC overlays**:
  - Keep **periodic Schedule E filings (`periodic_ie_total`) strictly separate from un-reconciled 24/48-hour late notices (`later_notices_ie_total`)**. Never blindly sum overlapping 24/48-hour notices onto periodic totals, and never report periodic `$0` as zero outside spending when 24/48-hour notices exist.
- **2-hop Super PAC, `LD-2 -> LD-203` & specific entity paths**:
  - Use `scope="multi_hop_path"` (`entity_id` + `target_id`) for `Donor -> Super PAC -> Candidate` attribution and `scope="organization"` / `scope="member"` for 2-hop `LD-2 -> LD-203` lobbying-to-contribution trails (`ld203_trails`), citing every hop's filing ID and `organization_id`/`sector_id`.
- **Per-entity FEC coverage honesty**:
  - Inspect FEC coverage per `(entity_id, cycle)`; state `legislative_only` or `candidate_only` coverage boundaries plainly rather than reporting `$0` raised.

### 3. Check STOCK Act PTR Scope & PDF Provenance (`stock_trades_scope`)
- Default traces filter to `stock_trades_scope="pre_action_conflicts_only"` (`t_trade < t_action`, 90-day pre-action window).
- Whenever asked for overall stock trades, sales, or PTR disclosure history, explicitly call `follow_the_money(scope="stock_ptrs", entity_id=..., stock_trades_scope="all_disclosed_ptrs")`. **Never** state `"0 stock trades"` overall based solely on `0` pre-action conflicts.
- Render `extraction_method` in plain English (scanned OCR PDF disclosure vs. electronic filing), cite `#page=N` PDF provenance URLs, and verify `days_before_vote > 0` (`point_in_time_valid: true`) before characterizing any trade as pre-action.

### 4. Connect Financial Context to Legislative Record (`inspect_politician_record`)
- Pair `follow_the_money` with `inspect_politician_record(mode="accountability")` (or `mode="oppo_defense_sweep"` + `mode="initiatives"`) to examine `decisive_votes` vs. `safe_votes`, `hearing_stances`, and `electoral_profile` (Cook PVI / margin).
- **Poison-Pill Say-vs-Do & caucus-symmetric Independents**:
  - Before calling a vote a Say-vs-Do contradiction, inspect the bill via `inspect_bill_and_lineage` and `inspect_vote_and_chamber` to rule out **Poison-Pill / Amended-Bill** rejections (backing an earlier version or topic, then voting against an amended package carrying hostile riders) or procedural votes (`H.Res.`/`S.Res.` rule, recommit/table, cloture).
  - Apply **caucus-symmetric Independent rules** when evaluating `party_breaks` or party loyalty, treating caucus-aligned Independents symmetrically with their caucus while displaying their Independent designation.

## Mandatory Methodological & Fail-Closed Guardrails

1. **Sequence and association — NEVER quid-pro-quo causation**:
   - Present FEC contributions, employee-donor totals, Super PAC independent expenditures, 2-hop `LD-2 -> LD-203` lobbying trails, and STOCK Act trades alongside votes strictly as documented chronological sequence, co-occurrence, or statistical association — never assert bribery, corruption, or unproven causation.
2. **Distinguish PAC vs. individual employee contributions**:
   - Keep corporate/trade PAC contributions (`pac_total_usd`) separate from individual employee donations (`employee_total_usd`).
3. **Fail-closed `MUST_ABSTAIN` & zero jargon**:
   - Abstain (`MUST_ABSTAIN`) on private intent, unrecorded meetings, or unindexed state/local/private-wealth filings. Read `ontology://fec_rules/...` (`0` quota) for statutory FEC/STOCK rules, cite every filing ID + `#page=N` + `share_receipt_url` (`https://theory.pqlabs.org/r/...`), and never print internal database, graph, or ML model names.
