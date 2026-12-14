---
name: bill-xray
description: Perform 113th-119th Congress clause-level bill search, cross-Congress statutory lineage, omnibus buried-rider detection, Before-vs-After floor amendment diffing, caucus whip & hearing stance analysis, and steelman Pro/Con impact analysis.
---

# Bill X-Ray (`bill-xray`)

Use this skill whenever the user asks what a federal bill or amendment actually changes in U.S. law, wants to search for specific provisions or U.S. Code sections across the `113th–119th` Congresses, asks whether an omnibus package contains buried riders, wants caucus pre-vote whip and hearing Q&A context, or wants balanced Pro and Con arguments anchored to statutory text.

## Core StringTheory MCP Tools

| Tool | Primary Use | Key Parameters |
| :--- | :--- | :--- |
| `xray_bill_and_amendments` (`inspect_bill_and_lineage`) | Decompose a bill into division/section policy mechanisms, dollar amounts, mandates/prohibitions, buried omnibus riders, 4-pattern Before vs. After floor amendment diffs, `caucus_whip_positions`, `hearing_member_stances`, `hearing_witness_stances`, dynamic Break Watch (`expected_defectors_k` / `expected_defectors_sum`), and cross-Congress lineage (`mode="lineage"`) | `bill_id` (required, e.g., `119-hr-1`, `115-hr-1`), `mode` (`overview` \| `clauses` \| `amendments` \| `lineage` \| `forecasts` in `v3_primitives`), `section_number` (e.g., `Sec. 43201`), `buried_riders_only` (boolean, default `false`), `compact_for_agent` (default `true`) |
| `search_bill_clauses` (`search_primary_texts`) | Hybrid lexical + semantic search across **12 primary civic corpora** (`113th–119th` Congress: `bill_section`, `amendment`, `committee_report`, `cbo_estimate`, `omb_sap`, `tier2_whip`, `floor_speech`, `member_rss`, `hearing_testimony`, `executive_order`, `super_pac_ie`, `lda_lobbying`) with `<DELETED>` GPO tags stripped | `query`, `bill_id`, `bioguide_id`, `usc_target` (e.g., `42 U.S.C. 1396a`), `riders_only=true`, `congress`, `corpus` / `corpora`, `limit` (`1..50`) |
| `generate_arguments` | Generate steelman Pro and Con arguments anchored to statutory sections, OMB SAPs, verbatim quotes, hearing testimony, dollar figures, roll-call votes, and swing-member coalition signals | `target_bill_or_topic` (required `bill_id` or topic string), `side` (`both` \| `pro` \| `con`, default `both`), `focus_section` (optional, e.g., `Sec. 44121`) |

## Step-by-Step Workflow

### 1. Resolve the Bill or Topic
- If the user refers to a bill by colloquial title, call `resolve_entities` (`entity_type="bill"`) / `resolve_record` first to obtain the canonical `{congress}-{type}-{number}` `bill_id`.
- If searching for a provision across all bills in a Congress (`113th–119th`, e.g., `42 U.S.C. 1396a` or a statutory topic), start directly with `search_bill_clauses` / `search_primary_texts`.

### 2. X-Ray Structure, Amendments, Riders, and Targeted Drill-Down
1. Call `xray_bill_and_amendments` / `inspect_bill_and_lineage` with `bill_id` to map overarching divisions, `sections_toc`, `policy_mechanism`, `affected_sectors`, `dollar_amounts`, `plain_mandates`, `plain_prohibitions`, `caucus_whip_positions`, `hearing_member_stances`, and `hearing_witness_stances`.
2. In compacted v3 mode (`compact_for_agent=true`), `mode="overview"` omits bulky full text while preserving `sections_toc`, `section_count`, `buried_rider_count`, and `pre_vote_official_stances_total`. Drill down selectively using `mode="clauses"` + `section_number="Sec. <N>"` (or `usc_target`), `mode="amendments"` + `buried_riders_only=true` (all buried riders are always retained), `mode="lineage"`, or `mode="forecasts"` (only for pending bills — pass `compact_for_agent=false` only when full uncompacted sections are genuinely needed).
3. Summarize the bill's primary divisions and core purpose *before* highlighting buried riders so the reader has accurate structural context.
4. Review `amendment_diffs` (`strike_replace_section`, `insert_section`, `page_line_edit`, `substitute`): compare `before_text` vs. `after_text`, check `adoption_status` and `roll_call_vote_id`, and explain `plain_vote_meaning`.

### 3. Drill Into Verbatim Clauses, Stances, and Steelman Arguments
- Call `search_bill_clauses` / `search_primary_texts` with `bill_id` + `query` (including `committee_reports`, `floor_speeches`, `whip_notices`, `omb_sap`, `hearings`, `lobbying_stances`) to pull verbatim statutory language, U.S.C. targets, committee report rationale, and `.gov` pre-vote statements.
- Pair with `generate_arguments` (`side="both"`, optional `focus_section`) for `pro_arguments`, `con_arguments`, and coalition swing context.

## Statutory Accuracy Guardrails

1. **Never quote struck `<DELETED>` GPO text as active law**:
   - GPO engrossed/amendment XML wraps struck language in `<DELETED>...</DELETED>`. StringTheory tools strip `<DELETED>` blocks automatically. Rely on `clean_provisions`, `after_text`, and `verbatim_quote`.
2. **Distinguish introduced bills, committee reports, floor amendments, and enacted statutes**:
   - State clearly whether a provision is in an introduced bill, an adopted or rejected amendment (`adoption_status`), a non-binding committee report, or signed law.
3. **Cite section numbers, U.S.C. targets, and share receipts (zero jargon)**:
   - Anchor every plain-English impact bullet to its exact `bill_id`, `section_number`, `usc_target`, and `share_receipt_url` (`https://theory.pqlabs.org/r/...`), without printing internal database, graph, or ML model names.
