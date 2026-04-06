from __future__ import annotations
import json
from pathlib import Path

ROOT = Path('/mnt/data/v62_work')
DOCS = ROOT / 'docs'
OUTDIR = ROOT / 'outputs' / 'stage1_raw_process_only_overview_candidate_definition_audit_and_n288_frozen_benchmark_replay'
REPORT = OUTDIR / 'STAGE1_RAW_PROCESS_ONLY_OVERVIEW_CANDIDATE_DEFINITION_AUDIT_AND_N288_FROZEN_BENCHMARK_REPLAY_REPORT.md'
ANALYSIS = OUTDIR / 'stage1_raw_process_only_overview_candidate_definition_audit_and_n288_frozen_benchmark_replay_analysis.json'
report_text = REPORT.read_text(encoding='utf-8')
analysis = json.loads(ANALYSIS.read_text(encoding='utf-8'))

cand = analysis['candidate']
g1, g2 = cand['gate_keys']
nt = cand['nontranslation_key']
sk = cand['sign_key']

handoff = f"""# PROJECT HANDOFF — STAGE 1 (v62)

## Current authoritative status
- benchmark reference: **frozen `N288 harder` benchmark**
- historical fixed stack benchmark: **v59 stack**, still useful as a controlled recoverability reference
- new mainline candidate: **raw/process-only overview-first candidate**
- the v62 candidate is **provenance-clean at the promoted-feature level**: all four promoted coordinates are `process-derived`
- seen panel remains `1.000 / 1.000`
- frozen full `N288 harder` benchmark replay also reaches `1.000 / 1.000`

## What v62 actually did
v62 executed the authoritative next task from v61:
- built fresh seen raw panels for `N64/N96/N128`, seeds `7,8`
- built a fresh frozen `N288 harder` replay panel for seeds `7-24`
- ran a seen-only candidate-definition audit under provenance-clean feature constraints
- froze a compact process-only candidate and replayed it on the frozen full `N288 harder` family

## Frozen v62 candidate
- gate keys:
  - `{g1}`
  - `{g2}`
- nontranslation key:
  - `{nt}`
- sign key:
  - `{sk}`

## What v62 established
- the project now has a compact `Phi_main` candidate that does **not** depend on `readout_trace` or `interface_trace`-derived overview features
- this provenance-clean candidate keeps the seen panel clean: `1.000 / 1.000`
- the same frozen candidate also replays the frozen full `N288 harder` benchmark cleanly: `1.000 / 1.000`
- a single perfect-seen scalar gate is **not** enough by itself; the single-gate ablation drops to overall `0.978` on the frozen target benchmark with four late-balanced rotation leaks

## Current honest boundary
v62 is a major interpretive shift, but not a license for overclaiming.
- it is still a **benchmark-bounded** result, not proof of unrestricted all-scale invariance
- it does **not** imply the physical core should be rewritten before Stage 2
- it does **not** prove that richer Stage-2 substrates are unnecessary
- it does prove that v61's provenance problem can be resolved **without** rewriting the simulator first

## Authoritative next task
**Pressure-test the frozen v62 raw/process-only candidate outside the frozen benchmark.**
Recommended order:
1. run a fresh farther unseen scale panel beyond `N288`
2. add broader nuisance / seed coverage under the frozen v62 candidate
3. only after that decide whether Stage 2 should begin as a parallel branch on a frozen Stage-1 comparator substrate
"""

bootstrap = f"""# NEXT CHAT BOOTSTRAP — v62

Read in this order:
1. `docs/PROJECT_HANDOFF_STAGE1.md`
2. `docs/PHILOSOPHY_AND_DEFINITIONS_STAGE1.md`
3. `docs/DECISION_LOG_AND_ROUTE_CHANGES_STAGE1.md`
4. `docs/BACKUP_AND_REJECTED_PATHS_STAGE1.md`
5. `docs/GLOBAL_OVERVIEW_APPENDIX.md`
6. `docs/READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1.md`
7. `docs/RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1.md`
8. `docs/GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1.md`
9. `docs/RESIDUAL_CONDITION_ATLAS_STAGE1.md`
10. latest report:
   - `outputs/stage1_raw_process_only_overview_candidate_definition_audit_and_n288_frozen_benchmark_replay/STAGE1_RAW_PROCESS_ONLY_OVERVIEW_CANDIDATE_DEFINITION_AUDIT_AND_N288_FROZEN_BENCHMARK_REPLAY_REPORT.md`

Current authoritative status:
- benchmark reference: **frozen `N288 harder` benchmark**
- historical fixed stack benchmark: **v59 stack**
- new mainline candidate: **raw/process-only overview-first candidate**
- v62 candidate keeps seen `1.000 / 1.000` and frozen `N288 harder` replay `1.000 / 1.000`
- current promoted candidate is **provenance-clean** at the feature level

Immediate next task:
- run a fresh farther unseen scale and/or broader nuisance replay under the frozen v62 candidate
- do **not** reopen the physical core first
- do **not** jump to Stage-2 mechanism language as mainline before the v62 candidate is stressed outside the frozen benchmark
"""

# Versioned appendices: start from v61 and append v62 notes.
append_map = {
    'PHILOSOPHY_AND_DEFINITIONS_STAGE1_v61.md': """

## v62 grounding note
v62 establishes a new distinction inside Stage 1:
- the frozen v59 stack remains a **historical controlled recoverability benchmark**
- the new v62 candidate is the first compact `Phi_main` candidate that is built from provenance-clean process-derived coordinates only and still replays the frozen full `N288 harder` family cleanly

This sharpens the meaning of Stage 1 as a grounding / anchoring phase.
The project now has stronger evidence that semantic recoverability can be written in pre-decision process coordinates without rewriting the substrate first.
That does **not** end the matter-first stance.
It strengthens it.

Practical consequence:
- entering Stage 2 does **not** require immediate bottom-layer reconstruction
- the frozen Stage-1 substrate should be kept as a comparator while the v62 candidate is stress-tested beyond the frozen benchmark
- any Stage-2 substrate branch should start as a parallel branch, not as a silent replacement for the now-cleaner Stage-1 observability route
""",
    'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v61.md': """

## V62 — provenance-clean overview candidate promoted to mainline-candidate status
- Continued from the v61 provenance audit rather than reopening the physical core.
- Rebuilt fresh seen raw panels (`N64/N96/N128`, seeds `7,8`) and a fresh frozen `N288 harder` replay panel (`N288`, seeds `7-24`).
- Restricted the candidate pool to `raw` / `process-derived` features only, excluding explicit stimulus/sign metadata and transition-count fields.
- Found that the only perfect single-feature coarse gate on seen scales is `process_state_diagnostics.active_summary.mean_static_index`, but a single-gate ablation still leaks four `rotation_z_pos_late_balanced` target cases on the frozen benchmark.
- Promoted a two-key process-derived gate basis plus one process-derived nontranslation key and one process-derived sign key.
- Outcome: seen `1.000 / 1.000`, frozen full `N288 harder` replay `1.000 / 1.000`.
- Route consequence: a physical-core rewrite is no longer justified as the immediate next move before Stage 2. The next honest move is to stress the frozen v62 candidate outside the frozen benchmark.
""",
    'BACKUP_AND_REJECTED_PATHS_STAGE1_v61.md': """

## V62 update — full physical-core rewrite remains rejected as the immediate pre-Stage-2 mainline
The v61 provenance audit left open the possibility that a simulator rewrite might be needed before Stage 2.
V62 weakens that route-change pressure:
- a provenance-clean process-derived `Phi_main` candidate now exists
- it keeps seen scales clean
- it replays the frozen full `N288 harder` benchmark cleanly without readout-derived overview coordinates

Therefore:
- do **not** rewrite the substrate first as the default Stage-2 entrance move
- retain bottom-layer redesign only as a later branch if the frozen v62 candidate fails on fresh farther-scale or broader-nuisance panels, or if Stage-2 white-box audits expose a true substrate capacity ceiling
""",
    'GLOBAL_OVERVIEW_APPENDIX_STAGE1_v61.md': """

## v62 process-only overview note
The project now has a new overview milestone: the fixed promoted overview candidate is no longer forced to transit through `interface_trace` or `readout_trace`-derived bundle summaries.
A compact four-feature candidate built from process-derived summary coordinates alone now replays the frozen full `N288 harder` benchmark cleanly.

Interpretation:
- the overview-first route survives provenance cleanup
- the project was not merely benefiting from readout-derived bundle geometry
- low-complexity process summaries can already support cross-scale semantic recoverability on the current frozen benchmark family

Boundary:
- this does **not** make richer overview families obsolete
- it does justify treating HHD/HMF-style or `Phi`-family work as refinement / stress-test layers rather than emergency replacements
""",
    'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v61.md': """

## V62 governance note — benchmark success and provenance-clean success are no longer the same object
Before v62, the project had a strong frozen benchmark but no clean promoted `Phi_main`.
After v62, the project now has:
- a historical frozen benchmark reference under the v59 stack
- a new provenance-clean mainline candidate under a process-only overview basis

Governance consequence:
- do not collapse these into a single headline
- the v59 stack remains evidence about controlled recoverability and residual-family governance
- the v62 candidate is evidence that the project can now write semantic recoverability in cleaner pre-decision coordinates

New anti-illusion rule:
- do not use the existence of a clean v62 candidate to rewrite the historical meaning of the v59 stack
- do not use the historical complexity of the v59 stack to deny the reality of the cleaner v62 candidate
Both are part of the record, but they answer different questions
""",
    'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v61.md': """

## V62 residual-taxonomy note
The historical `ATLAS-R7` / `ATLAS-R8` families remain part of the atlas because they were real under the fixed v59 stack.
But v62 adds a new relation datum:
- the same frozen `N288 harder` family becomes clean under a compact process-derived candidate without readout-derived guards

Interpretation consequence:
- this materially strengthens the **basis / projection residual** reading for at least part of the historical farther-scale residual record
- the earlier residuals should be read less as hard physical disappearance and more as evidence that the then-promoted coordinate system was not yet provenance-clean or sufficiently aligned

This does **not** erase the atlas.
It changes the weight of the explanations inside it.
""",
    'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v61.md': """

## V62 geometric-relation note
The arrival of a provenance-clean process-only candidate that replays the frozen `N288 harder` benchmark slightly sharpens the geometric appendix question.
Previously, some residuals could be dismissed as artifacts of readout-derived bundle geometry.
After v62, that dismissal is weaker.

New appendix reading:
- if additional farther-scale misses appear beyond the frozen benchmark, they are more likely to be genuine relation / projection questions inside cleaner process coordinates
- this makes `Phi`-family and geometric normalization work more meaningful as appendix research, while still falling short of mechanism-level promotion
""",
    'RESIDUAL_CONDITION_ATLAS_STAGE1_v61.md': """

## v62 update
Historical atlas status remains:
- `R7` and `R8` were real named farther-scale families under the fixed v59 stack benchmark

New relation note from v62:
- the frozen full `N288 harder` family replays cleanly under a compact process-derived candidate with no readout-derived overview coordinates

Interpretation consequence:
- atlas history is retained
- but the weight shifts toward the reading that `R7` / `R8` were candidate-sensitive projection families rather than immediate evidence of hard physical disappearance

Operational consequence:
- the atlas remains a historical governance record
- the next fresh atlas work should be done against failures that survive the frozen v62 candidate, not only against failures from the older contaminated basis
""",
}

# Write versioned docs
for src_name, extra in append_map.items():
    src = DOCS / src_name
    dst = DOCS / src_name.replace('_v61', '_v62')
    dst.write_text(src.read_text(encoding='utf-8').rstrip() + '\n' + extra.strip('\n') + '\n', encoding='utf-8')

# Dedicated rewritten files
(DOCS / 'PROJECT_HANDOFF_STAGE1_v62.md').write_text(handoff, encoding='utf-8')
(DOCS / 'NEXT_CHAT_BOOTSTRAP_v62.txt').write_text(bootstrap, encoding='utf-8')

# Also refresh the current unversioned entrypoints
(DOCS / 'PROJECT_HANDOFF_STAGE1.md').write_text(handoff, encoding='utf-8')
(DOCS / 'NEXT_CHAT_BOOTSTRAP.txt').write_text(bootstrap, encoding='utf-8')
(DOCS / 'PHILOSOPHY_AND_DEFINITIONS_STAGE1.md').write_text((DOCS / 'PHILOSOPHY_AND_DEFINITIONS_STAGE1_v62.md').read_text(encoding='utf-8'), encoding='utf-8')
(DOCS / 'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1.md').write_text((DOCS / 'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v62.md').read_text(encoding='utf-8'), encoding='utf-8')
(DOCS / 'BACKUP_AND_REJECTED_PATHS_STAGE1.md').write_text((DOCS / 'BACKUP_AND_REJECTED_PATHS_STAGE1_v62.md').read_text(encoding='utf-8'), encoding='utf-8')
(DOCS / 'GLOBAL_OVERVIEW_APPENDIX.md').write_text((DOCS / 'GLOBAL_OVERVIEW_APPENDIX_STAGE1_v62.md').read_text(encoding='utf-8'), encoding='utf-8')
(DOCS / 'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1.md').write_text((DOCS / 'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v62.md').read_text(encoding='utf-8'), encoding='utf-8')
(DOCS / 'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1.md').write_text((DOCS / 'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v62.md').read_text(encoding='utf-8'), encoding='utf-8')
(DOCS / 'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1.md').write_text((DOCS / 'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v62.md').read_text(encoding='utf-8'), encoding='utf-8')
(DOCS / 'RESIDUAL_CONDITION_ATLAS_STAGE1.md').write_text((DOCS / 'RESIDUAL_CONDITION_ATLAS_STAGE1_v62.md').read_text(encoding='utf-8'), encoding='utf-8')

manifest = {
    'version': 'v62',
    'mainline_architecture': 'raw/process-only overview-first candidate',
    'historical_benchmark_reference': 'v59 stack frozen N288 harder benchmark',
    'next_authoritative_task': 'fresh farther unseen scale and/or broader nuisance replay under the frozen v62 candidate',
    'new_files': [
        'outputs/stage1_raw_process_only_overview_candidate_definition_audit_and_n288_frozen_benchmark_replay/STAGE1_RAW_PROCESS_ONLY_OVERVIEW_CANDIDATE_DEFINITION_AUDIT_AND_N288_FROZEN_BENCHMARK_REPLAY_REPORT.md',
        'outputs/stage1_raw_process_only_overview_candidate_definition_audit_and_n288_frozen_benchmark_replay/stage1_raw_process_only_overview_candidate_definition_audit_and_n288_frozen_benchmark_replay_analysis.json',
        'docs/PROJECT_HANDOFF_STAGE1_v62.md',
        'docs/PHILOSOPHY_AND_DEFINITIONS_STAGE1_v62.md',
        'docs/RESIDUAL_CONDITION_ATLAS_STAGE1_v62.md',
    ],
    'packages': {
        'restart_full': 'cell_sphere_core_stage1_restart_full_v62.zip',
        'handoff_bundle': 'cell_sphere_core_stage1_handoff_bundle_v62.zip',
        'reports_only': 'cell_sphere_core_stage1_reports_only_v62.zip',
    },
}
(ROOT / 'MANIFEST_v62.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
print('[OK] updated v62 docs and manifest')
