---
name: newsroom-receipt-verification
description: Fact-check political claims, verify campaign finance arithmetic and roll-call vote records, and surface ranked investigative story leads across defectors, buried riders, STOCK PTRs, dark money, Say-vs-Do flips, lobbying trails, and Day-0 hearings.
---

# Newsroom Receipt Verification (`newsroom-receipt-verification`)

Use this skill whenever the user wants to fact-check a political speech, post, draft article, or talking point; verify exact dollar totals, roll-call vote counts, or bill provisions against primary records; or discover high-signal, receipt-backed investigative story leads.

## Core StringTheory MCP Tools

| Tool | Primary Use | Key Parameters |
| :--- | :--- | :--- |
| `verify_political_claim` (`verify_claim_and_coverage`) | Fact-check a political, legislative, voting, or campaign finance claim against primary federal records with arithmetic & record-identity checks, returning `SUPPORTED`, `CONTRADICTED`, or `UNVERIFIED` with exact `/r/...` receipts | `claim_text` (required — pass the exact claim, quote, or draft sentence to verify), `ontology_uri`, `congress`, `as_of` |
| `find_story_leads` (`assess_radar_signals`) | Surface ranked investigative leads across 7 newsroom archetypes: party-line defectors, buried omnibus riders, pre-vote STOCK Act PTR conflicts, 2-hop dark-money surges, Say-vs-Do reversals, 2-hop `LD-2 -> LD-203` lobbying trails, and Day-0 committee hearings & caucus whip signals | `window` (`24h` \| `7d` \| `30d` \| `119th`, default `7d`), `category` (`all` \| `defectors` \| `buried_riders` \| `stock_conflicts` \| `dark_money` \| `say_vs_do` \| `lobbying` \| `hearings`, default `all`), `limit` (`1..50`) |
| `inspect_hearing_or_nomination` | 1-call inspection of Day-0 `-m-` committee meetings (`day_zero_pending_gpo_transcript`), uncut witness panels, `member_stances`, `witness_stances`, and Senate nominations | `record_type` (`auto` \| `hearing` \| `nomination`), `id`, `committee_id`, `query`, `congress` |

## Step-by-Step Verification & Lead-Discovery Workflow

### A. Fact-Checking Claims & Draft Copy (`verify_political_claim` / `verify_claim_and_coverage`)
1. **Decompose compound claims into atomic checkable assertions**:
   - Run `verify_political_claim` / `verify_claim_and_coverage` on the core claim and cross-check any remaining clauses with `search_bill_clauses`, `trace_connections`, or `inspect_race_and_outside_spending` (or their `v3_primitives` equivalents with `compact_for_agent=true`, drilling down when `*_truncated` is set).
2. **Inspect all three verification layers in `VerifyClaimResponse`**:
   - `verdict` (`SUPPORTED`, `CONTRADICTED`, or `UNVERIFIED`) + `granular_classification` + `confidence`.
   - `arithmetic_checks`: confirms whether summed contributions, percentages, ratios, or vote tallies match the underlying primary records.
   - `record_identity_checks`: confirms whether the named lawmaker (`bioguide_id`), bill (`bill_id`), roll call (`vote_id`), or FEC committee (`committee_id`) actually matches the cited action (catching classic errors like confusing a procedural motion with final passage or mixing up PAC vs. employee donations).
   - `evidence_receipts`: exact `receipt_id`, `record_type`, `verified_fact`, `source_table`, `app_url`, and `share_receipt_url`.
3. **Report verdicts transparently**:
   - Lead with the verdict (`SUPPORTED`, `CONTRADICTED`, or `UNVERIFIED`), show the exact verified numbers vs. the claimed numbers, and link every `share_receipt_url` (`https://theory.pqlabs.org/r/...`). When a claim is `UNVERIFIED` due to GPO/FEC lag or unindexed local/state records, state the exact coverage boundary rather than guessing.

### B. Discovering Evidence-Backed Story Leads (`find_story_leads` / `assess_radar_signals`)
1. Call `find_story_leads` / `assess_radar_signals` filtered by `window` (`24h`, `7d`, `30d`, `119th`) and `category`:
   - `defectors`: Unexpected cross-party votes against party/district baselines (`expected_defectors_k` / `expected_defectors_sum` dynamic Break Watch).
   - `buried_riders`: High-divergence non-germane sections inside major bills.
   - `stock_conflicts`: Pre-vote Congressional STOCK Act PTR disclosures (`t_trade < t_vote`) with plain-English OCR vs. electronic `extraction_method` and `#page=N` PDF provenance URLs.
   - `dark_money`: 2-hop Donor -> Super PAC -> Race independent expenditure surges (keeping periodic Schedule E separate from 24/48-hour notices).
   - `say_vs_do`: Lawmaker floor votes diverging from public or committee stances (with Poison-Pill / Amended-Bill context).
   - `lobbying`: 2-hop `LD-2 -> LD-203` lobbying registrant/spend to lobbyist contribution trails (strictly non-causal) and directional organization stances.
   - `hearings`: Day-0 `-m-` committee meetings (`lead_hearing_stance_*` for committee Q&A stances, `lead_caucus_whip_*` for caucus whip signals, uncut witness lists, and candid `day_zero_pending_gpo_transcript` status).
2. **Verify & deepen before publishing**:
   - Treat every lead as a starting hypothesis backed by initial `evidence_metrics` and `share_receipt_url`.
   - Drill into top candidates using `xray_bill_and_amendments` / `inspect_bill_and_lineage` (with `section_number` for `buried_riders`), `trace_politician_accountability` / `trace_connections` (for `defectors`, `stock_conflicts`, and `lobbying`), `inspect_hearing_or_nomination` (for `hearings`), or `inspect_race_and_outside_spending` (for `dark_money`) so the final brief includes both sides' strongest context (`generate_arguments`) and complete primary-source citations.

## Editorial & Journalistic Guardrails

- **Receipts before rhetoric (zero DB/model jargon)**: Never publish an unverified number, unnamed "top donor" claim, paraphrased statutory clause, or internal database/model name without its `receipt_id` and `share_receipt_url`.
- **Non-causal money & steelman context**: Keep campaign finance, `LD-2 -> LD-203` trails, and STOCK PTRs strictly non-causal, and check `compare_members` or `generate_arguments` so constituency drivers (`electoral_profile`) and statutory counter-arguments are represented fairly.
- **Zero-quota data notes**: If verification uncovers an upstream filing quirk or user correction, log it immediately via `submit_mcp_feedback` (`category="data"`, `0` quota cost).
