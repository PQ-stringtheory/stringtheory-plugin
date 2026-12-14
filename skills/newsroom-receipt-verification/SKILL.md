---
name: newsroom-receipt-verification
description: Fact-check political claims and attack ads, reconcile campaign finance and roll-call arithmetic, and discover or synthesize ranked Radar story leads across defectors, buried riders, STOCK PTRs, dark money, Say-vs-Do flips, lobbying trails, and Day-0 hearings using StringTheory v3 primitives.
---

# Newsroom Receipt Verification (`newsroom-receipt-verification`)

Use this skill whenever the user wants to fact-check a political speech, campaign attack ad, social post, or draft article; verify exact dollar totals, roll-call tallies, or statutory bill text against primary federal records; or discover and investigate ranked Radar story leads.

## Core v3 Default MCP Tools

| Tool | Primary Use | Key Parameters & UI Exhibit |
| :--- | :--- | :--- |
| `verify_claim_and_coverage` | Fact-check political, legislative, voting, or campaign finance claims (`SUPPORTED`, `CONTRADICTED`, `UNVERIFIED`) with arithmetic & record-identity checks, or inspect federal coverage and chamber party counts | `claim_text`, `ontology_uri`, `congress`, `as_of`, `compact_for_agent`, `include_ui` -> `ui://stringtheory/v3/claim-coverage` |
| `assess_radar_signals` | Surface ranked leads or synthesize a specific Radar story across 7 newsroom archetypes (`defectors`, `buried_riders`, `stock_conflicts`, `dark_money`, `say_vs_do`, `lobbying`, `hearings`) | `window`, `category`, `story_id`, `story_version_id`, `signal_id`, `min_signal_score`, `limit`, `as_of`, `compact_for_agent`, `include_ui` -> `ui://stringtheory/v3/radar-signals` |
| `inspect_hearing_or_nomination` | 1-call inspection of Day-0 `-m-` committee meetings (`day_zero_pending_gpo_transcript`, witnesses, `documents`, `member_stances`, `witness_stances`, `related_committee_bills`) and Senate nominations | `record_type` (`auto` \| `hearing` \| `nomination`), `id`, `committee_id`, `query`, `congress`, `limit`, `as_of`, `compact_for_agent`, `include_ui` -> `ui://stringtheory/v3/hearing-nomination` |
| Drill-down primitives | Verify underlying votes, statutory text, money/PTR trails, accountability context, and executive actions | `resolve_record`, `inspect_vote_and_chamber`, `inspect_bill_and_lineage`, `search_primary_texts`, `inspect_politician_record`, `follow_the_money`, `inspect_executive_actions`, `submit_mcp_feedback` (`0` quota) |

## Step-by-Step Verification & Lead-Discovery Workflow

### A. Fact-Checking Claims & Attack Ads (`verify_claim_and_coverage`)
1. **Decompose compound claims & fence `as_of`**:
   - Break compound copy or attack-ad scripts into atomic assertions. Call `verify_claim_and_coverage(claim_text=..., congress=..., as_of=..., include_ui=true)` and pair with `inspect_vote_and_chamber` (`mode="roll_call"`), `inspect_bill_and_lineage` (`mode="clauses"|"amendments"`, `section_number`), `search_primary_texts`, `inspect_politician_record`, or `follow_the_money`.
2. **Audit stage, arithmetic & record identity**:
   - Check `verdict`, `granular_classification`, `arithmetic_checks`, `record_identity_checks`, and `evidence_receipts`.
   - Catch classic campaign-ad distortions: conflating procedural gates (previous question, `H.Res.`/`S.Res.` rule, cloture, motion to recommit/table, Byrd waiver, budget resolution) with final passage or enacted cuts; confusing PAC vs. employee donations; summing overlapping 24/48-hour notices onto periodic Schedule E totals; or misreading `legislative_only` coverage as `$0` raised.
3. **Report verdicts transparently**:
   - Lead with **Supported**, **Misleading / Missing Context**, **Refuted**, or **Not Verifiable in Federal Records**, show exact verified figures vs. claimed numbers, provide counter-context, link every `share_receipt_url` (`https://theory.pqlabs.org/r/...`), and set `include_ui=true` for interactive A2UI 1.0 `ClaimVerdict` / `RollCallBreakdown` exhibits.

### B. Discovering & Synthesizing Radar Leads (`assess_radar_signals`)
1. **Target the beat (`category`) or reuse `story_context` + `as_of`**:
   - For lead discovery, pass the narrowest `category` (`defectors`, `buried_riders`, `stock_conflicts`, `dark_money`, `say_vs_do`, `lobbying`, `hearings`; `all` only for broad sweeps), `window`, `min_signal_score`, and `as_of`.
   - For Radar story follow-ups (`story_id`, `story_version_id`, `signal_id`), reuse provided entity IDs (`bioguide_id`, `bill_id`, `committee_id`, `race_id`, `vote_id`, `hearing_id`) without redundant `resolve_record` calls, and pass `as_of` to every primitive call.
   - Treat `is_forecast_only=true` strictly as a watch item — never as a recorded vote or enacted law — and treat external `linked_sources` headlines as unverified until confirmed in primary federal receipts.
2. **Verify every lead archetype before pitching**:
   - **`defectors` & `say_vs_do`**: Verify via `inspect_vote_and_chamber` (`Yea`–`Nay`, procedural vs. passage, `crossed_total_count`, **caucus-symmetric Independent** baselines) and `inspect_politician_record` (`mode="accountability"` / `"oppo_defense_sweep"`, `electoral_profile`, `hearing_stances`), checking `inspect_bill_and_lineage` for **Poison-Pill / Amended-Bill** reversals before calling a vote an unexplained flip.
   - **`buried_riders`**: Verify via `inspect_bill_and_lineage(bill_id=..., mode="amendments", buried_riders_only=true)` + `mode="clauses"` (`section_number`) + `search_primary_texts(corpora=["bill_sections", "committee_reports"])` (GPO `<DELETED>` XML stripped).
   - **`stock_conflicts`, `dark_money` & `lobbying`**: Verify via `follow_the_money` keeping **periodic Schedule E separate from un-summed 24/48-hour FEC overlays** (`periodic_ie_total` vs. `later_notices_ie_total`), checking `stock_trades_scope="all_disclosed_ptrs"` alongside `pre_action_conflicts_only` (`t_trade < t_action`, OCR vs. electronic `#page=N` PDF provenance), and keeping 2-hop `LD-2 -> LD-203` trails strictly non-causal.
   - **`hearings`**: Verify in **1 call** via `inspect_hearing_or_nomination` (Day-0 `-m-` meetings, `related_committee_bills`, uncut `witnesses`, `member_stances`, `witness_stances`, and candid `day_zero_pending_gpo_transcript` status — do not repeat or query `search_primary_texts(corpora=["hearings"])` when GPO transcript is pending).

## Editorial, Fail-Closed `MUST_ABSTAIN` & Compact Honesty Guardrails

- **Fail-closed `MUST_ABSTAIN` on unrecorded domains**: Refuse/abstain explicitly (`MUST_ABSTAIN` / Not Verifiable in Federal Records) when a claim depends on private intent, unrecorded meetings, polls, social posts, non-congressional bios, or state/local filings outside federal records — or when an unindexed verbatim spoken quote is demanded during `day_zero_pending_gpo_transcript`. State the exact coverage boundary and 2–3 verifiable alternatives.
- **Never falsely abstain on covered queries**: Use `verify_claim_and_coverage(ontology_uri="ontology://coverage")` for sitting chamber party breakdowns or Article I two-year cycle facts, and `inspect_vote_and_chamber` for voter cohorts.
- **Compact honesty, non-causal money & zero jargon**: Never pitch a `*_truncated` compact slice as an exhaustive total, keep money/lobbying/PTRs non-causal with fair counter-context, cite every `receipt_id` and `share_receipt_url`, never print internal database/graph/ML model names, and log upstream data quirks via `submit_mcp_feedback` (`category="data"`, `0` quota).
