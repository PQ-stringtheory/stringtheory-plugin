---
name: civic-research
description: Conduct nonpartisan U.S. congressional, campaign finance, voting-record, Day-0 hearing, career-trend, 12-corpus policy text, and presidential-action investigations using StringTheory MCP tools with primary-source receipts.
---

# Civic Research (`civic-research`)

Use this skill whenever the user asks about U.S. lawmakers, congressional voting records, roll-call rosters, Day-0 committee meetings or nominations, bipartisan coalitions, career voting trajectories, 12-corpus congressional/policy text, presidential vetoes or executive orders, Super PAC ad frames, or multi-hop civic questions combining bills, votes, lobbying, and money.

## Core StringTheory MCP Tools

> **Default 18-tool catalog vs. opt-in `v3_primitives` (`?toolset=v3_primitives`):** When connected in `v3_primitives` mode, all 10 primitives default to `compact_for_agent=true`. Always check `*_truncated` / `*_total_count` disclosures and drill down selectively (`mode="clauses"` + `section_number`, `mode="forecasts"`, `mode="initiatives"`, `scope="stock_ptrs"` + `stock_trades_scope="all_disclosed_ptrs"`, or `compact_for_agent=false` only when full lists are genuinely needed).

| Tool | Primary Use | Key Parameters |
| :--- | :--- | :--- |
| `resolve_entities` (`resolve_record`) | Resolve free-text names, nicknames, or Congress.gov / FederalRegister.gov URLs into canonical IDs (`bioguide_id`, `bill_id`, `race_id`, `committee_id`, `hearing_id`, `initiative_slug`) | `query` (or `url`), `entity_type` (`all` \| `politician` \| `bill` \| `vote` \| `hearing` \| `nomination` \| `executive_order` \| `donor` \| `organization` \| `committee` \| `congressional_committee` \| `race` \| `story` \| `initiative`), `state`, `congress`, `limit` |
| `research_stringtheory` | Run live multi-step civic research across legislation, roll-call votes, FEC Schedule A/B/E filings, lobbying, and STOCK Act disclosures (`1 call = 1 call`), surfacing grounded entity badges and whip/CBO/SAP/committee dissent/lobbying signals | `query` (required), `congress`, `conversation_id`, `export_format` (`none` \| `article` \| `policy_memo` \| `legislation` \| `report` \| `all`), `social_aspect_ratio` (`16:9` \| `4:5` \| `9:16`), `include_ui` |
| `ask_stringtheory` | **`[Deprecated — use research_stringtheory]`** Backward-compatible alias for `research_stringtheory` (retained for marketplace compatibility) with identical live multi-step synthesis, citations, and Work Exports | Same as `research_stringtheory` (`query` or `question`, `congress`, `conversation_id`, `export_format`) |
| `search_bill_clauses` (`search_primary_texts`) | Hybrid lexical + semantic search across **12 congressional & policy corpora** (`113th–119th` Congress: `bill_section`, `amendment`, `committee_report`, `cbo_estimate`, `omb_sap`, `tier2_whip`, `floor_speech`, `member_rss`, `hearing_testimony`, `executive_order`, `super_pac_ie`, `lda_lobbying`), grounded entity badges, and U.S. Code targets | `query`, `bill_id`, `bioguide_id`, `usc_target`, `riders_only`, `congress`, `corpus` / `corpora`, `limit` |
| `xray_bill_and_amendments` (`inspect_bill_and_lineage`) | Clause-level bill X-ray (`113th–119th`), cross-Congress statutory lineage, buried omnibus riders, 4-pattern amendment diffs, `caucus_whip_positions`, `hearing_member_stances`, `hearing_witness_stances`, and dynamic Break Watch (`expected_defectors_k` / `expected_defectors_sum`) | `bill_id` (required), `mode` (`overview` \| `clauses` \| `amendments` \| `lineage` \| `forecasts`), `section_number`, `bioguide_id`, `buried_riders_only` |
| `inspect_hearing_or_nomination` | 1-call lookup for Day-0 `-m-` committee meetings (`day_zero_pending_gpo_transcript`, uncut `witnesses`, `documents`, `member_stances`, `witness_stances`, related bills & past hearings) and Senate nominations | `record_type` (`auto` \| `hearing` \| `nomination`), `id`, `committee_id`, `query`, `congress` |
| `trace_presidential_actions` (`inspect_executive_actions`) | Track presidential vetoes, pocket vetoes, executive orders (`eo_number`, `revokes`/`amends`/`superseded_by` lineage, action classifications, federal agencies, statutory authorities), OMB SAPs, signed laws, and `member_on_vetoes` | `eo_number`, `action_type` (`all` \| `vetoes` \| `executive_orders` \| `signed_laws`), `congress`, `president`, `bioguide_id`, `bill_id` |
| `inspect_race_and_outside_spending` (`follow_the_money`) | Reconcile candidate fundraising with Schedule E outside spending and Super PAC ad-frame analysis (`policy_attack`, `character_attack`, `positive_endorsement`, `partisan_mobilization`) and issue salience | `race_id` (or `state` + `chamber` + `district`), `committee_id`, `committee_name`, `candidate_name`, `cycle`, `limit` |
| `inspect_roll_call` (`inspect_vote_and_chamber`) | Single-member roll-call lookup or filtered House/Senate vote rosters (`yea`, `nay`, `crossers`, `not_voting`, `present`), party breakdowns, dynamic Break Watch, and cohort overlap | `vote_id` (or `bill_id`), `bioguide_id`, `party`, `position`, `mode` (`roll_call` \| `forecast` \| `what_if`), `include_cohort_overlap`, `limit` |
| `compare_members` / `rank_and_trend_members` (`inspect_politician_record`) | Head-to-head roll-call agreement (`member_agreement` + `closest_allies`), `107th–119th` Congress trajectories vs. `peer_median`, chamber/party leaderboards, `topic_breakers`, and `electoral_profile` | `member_a`, `member_b`, `bioguide_id`, `mode` (`accountability` \| `initiatives` \| `compare` \| `rank_trend` \| `oppo_defense_sweep`), `metric`, `congress` |

## Step-by-Step Workflow

### 1. Resolve Canonical IDs Before Structured Lookups
Never guess a Bioguide ID, FEC committee ID, Day-0 hearing ID, or bill number. Call `resolve_entities` / `resolve_record` first whenever you do not already hold an exact ID:
- Lawmakers resolve to uppercase Bioguide IDs (`B001288` for Cory Booker, `C001035` for Susan Collins, `L000599` for Mike Lawler).
- Bills resolve to `{congress}-{type}-{number}` (`119-hr-1`, `119-s-1582`); Day-0 committee meetings resolve to `<congress>-h-m-<event_id>` (e.g., `119-h-m-119635`).
- Federal races resolve to `{cycle}-{office}-{state}-{district}` (`2026-S-MI-00`, `2026-H-NY-17`); FEC committees resolve to `C...` (`C00835959`).

### 2. Route to Structured Tools vs. Multi-Step Research
- **Day-0 hearings & nominations**: Call `inspect_hearing_or_nomination` in 1 call. When `transcript_status == "day_zero_pending_gpo_transcript"`, report verified witnesses, documents, `member_stances`, `witness_stances`, and linked bills while noting GPO transcript publication lag candidly.
- **Structured comparisons, rankings, roll calls, or executive actions**: Call `compare_members`, `rank_and_trend_members`, `inspect_roll_call`, or `trace_presidential_actions` (or their `v3_primitives` equivalents) for deterministic metrics, peer baselines, dynamic Break Watch, and executive order lineage.
- **12-corpus legislative & policy text search and bill X-rays**: Call `search_bill_clauses` / `search_primary_texts` (`113th–119th` Congress) with `xray_bill_and_amendments` / `inspect_bill_and_lineage` for grounded entity badges, `caucus_whip_positions`, `hearing_member_stances`, `hearing_witness_stances`, and `inspect_race_and_outside_spending` for Super PAC Schedule E ad-frame analysis.
- **Broad or cross-domain investigations**: Call `research_stringtheory` with `query` and `congress` (do not rely on the deprecated `ask_stringtheory` alias for new workflows). Reuse `conversation_id` on follow-ups and set `export_format` when drafting deliverables.
- **Zero-quota context lookup**: Read `ontology://stringtheory/index` or `ontology://procedures/...` / `ontology://topics/...` via MCP resources (`0` quota cost) when explaining Senate cloture thresholds, House special rules, or CRS policy jurisdictions.

### 3. Enforce Strict Nonpartisan Primary-Source Citation Discipline
Every factual claim in your answer must carry verifiable primary-source provenance:
1. **Anchor every number and vote to its primary record**: Cite official sources alongside StringTheory's receipt — **FEC** (`committee_id`, filing reference, cycle), **Congress.gov / House Clerk / Senate LIS** (`bill_id`, `section_number`, `vote_id`, date), **Federal Register** (EO number), **Senate LDA** (LD-2/LD-203 filing ID), or **House/Senate STOCK Act PTRs** (including `#page=N` PDF provenance URLs).
2. **Include StringTheory share receipts**: Surface `share_receipt_url` (`https://theory.pqlabs.org/r/...`) and canonical entity URLs (`/politician/{id}`, `/bills/{id}`).
3. **Separate procedural votes from final passage**: Never claim a lawmaker "voted against a bill's policy" on a procedural gate (`is_final_passage=false` — cloture, rule adoption, motion to recommit, motion to table) without explicitly stating that the vote was procedural.
4. **Maintain strict nonpartisan framing & zero jargon**: Report identical metrics, peer medians, and verbatim statutory anchors across parties without editorializing or printing internal database, graph, or ML model names.
5. **Capture user feedback for free**: Call `submit_mcp_feedback` (`0` quota cost) for data notes or feature requests.
