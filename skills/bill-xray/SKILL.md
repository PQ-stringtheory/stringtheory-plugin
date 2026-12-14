---
name: bill-xray
description: Perform 113th-119th Congress clause-level bill X-rays, 4-signal cross-Congress statutory lineage, omnibus buried-rider detection, Before-vs-After floor amendment diffs, primary-text search across 8 policy corpora, and executive-action/OMB SAP cross-checks with StringTheory v3 primitives.
---

# Bill X-Ray (`bill-xray`)

Use this skill whenever the user asks what a federal bill or floor amendment actually changes in U.S. law, wants to search statutory provisions or U.S. Code targets across the `113th–119th` Congresses, asks whether an omnibus package contains buried riders, wants cross-Congress bill lineage, wants caucus whip and committee hearing stances, or wants balanced Pro and Con arguments anchored to statutory text.

## Core v3 Default MCP Tools

| Tool | Primary Use | Key Parameters & UI Exhibit |
| :--- | :--- | :--- |
| `resolve_record` | Resolve colloquial bill titles or Congress.gov URLs to canonical `{congress}-{type}-{number}` `bill_id`s | `query`, `url`, `entity_type="bill"`, `congress`, `as_of`, `compact_for_agent`, `include_ui` -> `ui://stringtheory/v3/resolve-record` |
| `inspect_bill_and_lineage` | Map divisions/sections, dollar amounts, mandates/prohibitions, buried omnibus riders, 4-pattern Before-vs-After amendment diffs, 4-signal cross-Congress lineage, `caucus_whip_positions`, `hearing_member_stances`, `hearing_witness_stances`, and pending forecasts | `bill_id` (required, e.g., `119-hr-1`), `mode` (`overview` \| `clauses` \| `amendments` \| `lineage` \| `forecasts`), `query`, `section_number` (e.g., `Sec. 43201`), `buried_riders_only`, `usc_target`, `limit`, `as_of`, `compact_for_agent` (default `true`), `include_ui` -> `ui://stringtheory/v3/bill-lineage` |
| `search_primary_texts` | Hybrid lexical + semantic search across 8 congressional & policy corpora (`113th–119th` Congress) with `<DELETED>` GPO XML stripped automatically | `query` (required), `corpora` (`bill_sections` \| `committee_reports` \| `floor_speeches` \| `hearings` \| `executive_orders` \| `lobbying_stances` \| `whip_notices` \| `omb_sap`), `bill_id`, `congress`, `limit`, `as_of`, `compact_for_agent`, `include_ui` -> `ui://stringtheory/v3/primary-texts` |
| `inspect_vote_and_chamber` | Verify roll-call tallies (`Yea`–`Nay`), procedural vs. final-passage stage (`H.Res.`/`S.Res.` rule, recommit, cloture), and dynamic Break Watch on bill or amendment votes | `vote_id`, `bill_id`, `chamber`, `congress`, `mode` (`roll_call` \| `forecast` \| `what_if`), `as_of`, `compact_for_agent`, `include_ui` -> `ui://stringtheory/v3/vote-chamber` |
| `inspect_executive_actions` | Check OMB Statements of Administration Policy (`omb_sap`), presidential vetoes, veto overrides, and implementing executive orders tied to a bill | `bill_id`, `eo_number`, `query`, `president_id`, `congress`, `limit`, `as_of`, `compact_for_agent`, `include_ui` -> `ui://stringtheory/v3/executive-actions` |

## Step-by-Step Workflow

### 1. Resolve the Bill, Set `as_of` Fencing & Enable `include_ui=true`
- If the user references a bill by nickname or URL, call `resolve_record(entity_type="bill")` first to obtain its canonical `{congress}-{type}-{number}` `bill_id` (ask to clarify if an unscoped number like `"H.R. 1"` matches multiple Congresses).
- If searching for a provision, policy mechanism, or U.S. Code section (`42 U.S.C. 1396a`) across bills in the `113th–119th` Congresses, start directly with `search_primary_texts`.
- Pass `as_of` when evaluating a bill as of a specific date/vote cutoff, and set `include_ui=true` to weave interactive A2UI 1.0 bill-xray and primary-text exhibits (`ui://stringtheory/v3/bill-lineage`, `ui://stringtheory/v3/primary-texts`).

### 2. X-Ray Structure, Targeted Clauses & Buried Riders (`inspect_bill_and_lineage`)
1. Call `inspect_bill_and_lineage(bill_id=..., mode="overview")` (`compact_for_agent=true` default). Review `sections_toc`, `section_count`, `buried_rider_count`, `full_text_omitted`, `pre_vote_official_stances_total`, `caucus_whip_positions`, `hearing_member_stances`, and `hearing_witness_stances`.
2. Summarize the bill's primary divisions and core statutory purpose *before* highlighting buried riders so the reader has accurate structural context.
3. Drill down selectively instead of requesting bloated dumps:
   - When `sections_toc` has `> 8` sections or a specific section/U.S. Code citation is named, call `mode="clauses"` with `section_number="Sec. <N>"` or `usc_target=...` (pass `compact_for_agent=false` only when full uncompacted sections are genuinely needed).
   - Call `mode="amendments"` with `buried_riders_only=true` to inspect all buried riders (all buried riders are retained even when `sections_truncated=true`). Compare `before_text` vs. `after_text` across amendment diffs (`strike_replace_section`, `insert_section`, `page_line_edit`, `substitute`), check `adoption_status`, and inspect `roll_call_vote_id` via `inspect_vote_and_chamber` so procedural motions are never mislabeled as final passage.
   - Call `mode="forecasts"` **only on pending bills** — omit forecast odds on enacted laws or failed bills.

### 3. Trace 4-Signal Cross-Congress Statutory Lineage (`mode="lineage"`)
- Call `inspect_bill_and_lineage(bill_id=..., mode="lineage")` to trace a measure's evolution across `113th–119th` Congresses and vehicle merges using all four lineage signals:
  1. **Section & text continuity**: Identical or near-identical statutory provisions reintroduced across Congresses.
  2. **U.S. Code target overlap**: Shared `usc_target` amendments across distinct bill vehicles.
  3. **Bicameral companion pairing**: `companion_bills` linkage (`H.R.` <-> `S.`).
  4. **Omnibus & enrolled incorporation**: Standalone bills merged into larger packages or tracked from introduction (`IH`/`IS`) through committee report (`RH`/`RS`), floor/substitute amendments, and enrolled text (`ENR`) or conference report.
- Pair with `inspect_executive_actions(bill_id=...)` for OMB SAPs, vetoes, and EO implementation lineage.

### 4. Verbatim Evidence & Steelman Pro/Con Context (`search_primary_texts`)
- Call `search_primary_texts` scoped by `bill_id` and `corpora` (`bill_sections`, `committee_reports`, `floor_speeches`, `hearings`, `whip_notices`, `omb_sap`, `lobbying_stances`, `executive_orders`) to pull verbatim statutory clauses, CBO/OMB notes, committee report rationale, and `.gov` pre-vote member statements.
- Present steelman Pro and Con arguments anchored strictly to exact sections, dollar amounts, sunset/expiration dates, affected beneficiaries, and roll-call coalition signals (or invoke `research_stringtheory` when drafting a full `policy_memo` or `legislation` export).

## Statutory Accuracy & Fail-Closed Guardrails

1. **Never quote struck `<DELETED>` GPO text as active law**:
   - GPO engrossed/amendment XML wraps struck language in `<DELETED>...</DELETED>`. StringTheory strips `<DELETED>` blocks automatically; rely strictly on cleaned provisions, `after_text`, and verbatim quotes.
2. **Distinguish legislative stage**:
   - State clearly whether a clause sits in an introduced bill (`IH`/`IS`), a non-binding committee report (`RH`/`RS`), an adopted or rejected amendment (`adoption_status`), enrolled text (`ENR`), or enacted Public Law.
3. **Fail-closed `MUST_ABSTAIN` & zero jargon**:
   - Never treat `*_truncated` compact slices as exhaustive totals without checking `*_total_count` or drilling down. If a requested statutory text, state bill, or pre-113th archive is outside indexed federal records, abstain cleanly (`MUST_ABSTAIN`) rather than guessing U.S.C. citations or dollar figures. Cite `bill_id`, `section_number`, `usc_target`, and `share_receipt_url` (`https://theory.pqlabs.org/r/...`), with zero internal database, graph, or ML model names.
