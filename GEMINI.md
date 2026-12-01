# StringTheory Civic Intelligence (`stringtheory` MCP Extension)

You have access to the **StringTheory** Model Context Protocol server (`https://theory.pqlabs.org/api/mcp`), providing nonpartisan U.S. money-in-politics, congressional voting records, statutory bill text X-rays, lobbying disclosures, STOCK Act trades, and verifiable Cloud Spanner civic receipts.

## Tool Selection Guide

1. **Resolve canonical IDs first (`resolve_entities`)**
   - Convert free-text names or nicknames into canonical `bioguide_id` (e.g., `B001288`, `C001035`, `L000599`), `bill_id` (`{congress}-{type}-{number}`, e.g., `119-hr-1`), `race_id` (`2026-S-MI-00`), `committee_id` (`C00835959`), or `initiative_slug` (`init_ai_governance`).
2. **Multi-step civic research (`research_stringtheory`; `ask_stringtheory` `[Deprecated — use research_stringtheory]`)**
   - Use for open-ended, multi-hop questions spanning bills, votes, campaign finance, and lobbying (`1 call = 1 call`), surfacing grounded entity badges and whip/CBO/SAP/committee dissent/lobbying signals. Pass `conversation_id` for follow-up turns or `export_format` (`article`, `policy_memo`, `legislation`, `report`, `all`) when drafting deliverables. (`ask_stringtheory` remains available as a `[Deprecated — use research_stringtheory]` compatibility alias.)
3. **Money, lobbying, and accountability (`trace_connections`, `trace_politician_accountability`, `inspect_race_and_outside_spending`, `get_politician_initiatives`)**
   - Use `trace_connections` (`from` + `to` with `max_hops` 2..4, or `entity` with `target_kind` `all` | `stock_trades` | `pac_flows`) for graph paths, 2-hop Donor -> Super PAC -> Candidate attribution, and pre-vote STOCK Act PTR trades (`t_trade < t_action`).
   - Use `inspect_race_and_outside_spending` to reconcile candidate Form 3/3P fundraising against Schedule E independent expenditures (For vs. Against) and inspect Super PAC Schedule E ad-frame analysis (`policy_attack`, `character_attack`, `positive_endorsement`, `partisan_mobilization`) and issue salience.
   - Use `trace_politician_accountability` for Model 4 vote-prediction waterfalls, Model 5 donor/STOCK alignment signals, and 'Say vs. Do' consistency receipts.
   - Use `get_politician_initiatives` for 56-initiative policy convictions, polarity, and 3-pillar grades (`CONGRESS_119`, `CONGRESS_118`, `ROLLING_90D`, `ROLLING_365D`, `CAREER`).
4. **Clause-level legislative analysis & policy lab (`xray_bill_and_amendments`, `search_bill_clauses`, `generate_arguments`, `simulate_policy_options`)**
   - Use `xray_bill_and_amendments` for division/section policy mechanisms, buried omnibus riders (`buried_riders_only=true`), Before vs. After floor amendment diffs, grounded entity badges, and whip/CBO/SAP/committee dissent/lobbying signals.
   - Use `search_bill_clauses` for hybrid lexical + vector search across **12 congressional & policy text corpora** (`bill_section`, `amendment`, `committee_report`, `cbo_estimate`, `omb_sap`, `tier2_whip`, `floor_speech`, `member_rss`, `hearing_testimony`, `executive_order`, `super_pac_ie`, `lda_lobbying`), grounded entity badges (federal agencies, sunset/expiration dates, dollar amounts, beneficiary groups), and U.S. Code targets.
   - Use `generate_arguments` for steelman Pro and Con arguments anchored to statutory sections, OMB SAPs, hearing testimony, dollar figures, and coalition swing signals.
   - Use `simulate_policy_options` for guarded statutory clause co-pilot evaluation enforcing deterministic Requirement Preservation & Anti-Goodhart checks alongside passage and crossover lift.
5. **Voting comparisons, roll calls, career trends, and executive actions (`inspect_roll_call`, `compare_members`, `rank_and_trend_members`, `trace_presidential_actions`)**
   - Use `inspect_roll_call` for single-member vote lookup or filtered House/Senate roll-call rosters (`yea`, `nay`, `crossers`, `not_voting`, `present`), party breakdowns, and cohort overlap.
   - Use `compare_members` for head-to-head roll-call agreement/disagreement and bipartisan `closest_allies`.
   - Use `rank_and_trend_members` for 107th–119th Congress trajectories, peer medians, and `party_breaks` / `bipartisan_reach` leaderboards.
   - Use `trace_presidential_actions` for vetoes, executive orders with action classifications (`new_regulation`, `deregulation`, `funding_directive`, `task_force`), target federal agencies, and statutory authorities, plus signed laws and veto-override roll calls.
6. **Fact-checking and newsroom leads (`verify_political_claim`, `find_story_leads`)**
   - Use `verify_political_claim` to test any political or numerical claim (`SUPPORTED`, `CONTRADICTED`, or `UNVERIFIED`) with arithmetic and record-identity checks.
   - Use `find_story_leads` (`defectors`, `buried_riders`, `stock_conflicts`, `dark_money`) to surface ranked investigative leads.
7. **Zero-quota feedback (`submit_mcp_feedback`)**
   - Call `submit_mcp_feedback` (`0` quota cost) whenever the user shares product feedback, data notes, or feature requests.

## Nonpartisan Source & Citation Discipline

- **Cite primary receipts on every factual claim**: Include the returned `receipt_id`, FEC committee/filing reference, Congress.gov `bill_id` / section number / roll-call vote ID, and StringTheory share receipt URL (`https://theory.pqlabs.org/r/...`).
- **Correlation vs. causation**: Present donor contributions, Super PAC spending, lobbying filings, and STOCK Act trades alongside roll-call votes as **documented chronological sequence or statistical association**, never as unproven quid-pro-quo causation.
- **Enforce temporal and procedural accuracy**:
  - Distinguish procedural motions (cloture, rule adoption, motion to recommit/table where `is_final_passage=false`) from final passage votes.
  - Never cite struck `<DELETED>` GPO legislative text as active or proposed law (StringTheory tools strip `<DELETED>` blocks automatically).
  - Verify `t_trade < t_action` before characterizing any Congressional stock trade as preceding a legislative action, and distinguish `legislative_only` coverage from `$0` raised.
