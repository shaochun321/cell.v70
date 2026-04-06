from __future__ import annotations
import json
from pathlib import Path

ROOT = Path('/mnt/data/v63proj')
DOCS = ROOT / 'docs'
REPORT_DIR = ROOT / 'outputs' / 'stage1_raw_process_only_farther_unseen_scale_n384_harder_seedexp_frozen_v62_candidate'
REPORT = REPORT_DIR / 'STAGE1_RAW_PROCESS_ONLY_FARTHER_UNSEEN_SCALE_N384_HARDER_SEEDEXP_FROZEN_V62_CANDIDATE_REPORT.md'
ANALYSIS = REPORT_DIR / 'stage1_raw_process_only_farther_unseen_scale_n384_harder_seedexp_frozen_v62_candidate_analysis.json'
analysis = json.loads(ANALYSIS.read_text(encoding='utf-8'))

cand = analysis['candidate']
g1, g2 = cand['gate_keys']
nt = cand['nontranslation_key']
sk = cand['sign_key']
panel = analysis['target_panel']
acc = analysis['target_eval']['accuracy']
tacc = analysis['target_eval']['translation_accuracy']
worst = analysis['target_eval']['worst_gate_support']

handoff = f"""# PROJECT HANDOFF — STAGE 1 (v63)

## Current authoritative status
- benchmark reference: **frozen `N288 harder` benchmark**
- historical fixed stack benchmark: **v59 stack**, retained as a controlled recoverability reference
- mainline candidate: **frozen v62 raw/process-only overview-first candidate**
- fresh farther unseen scale result: the frozen v62 candidate now reaches `1.000 / 1.000` on a fresh `N384 harder` panel with seeds `{panel['seeds']}`
- no new farther-scale residual family has appeared yet on this fresh `N384` harder seed-expansion panel

## What v63 actually did
v63 executed the next authoritative task from v62:
- carried forward the frozen v62 candidate **without reselecting keys, centers, thresholds, or support layers**
- generated a fresh farther unseen target panel at `N384` using the same harder case family (`baseline`, x-translation ±, z-rotation + with `early_soft / mid_sharp / late_balanced`)
- evaluated the frozen candidate on that panel as a true outside-benchmark pressure test
- updated the project language around `k` and interface bundles to reflect what the current evidence actually supports

## Frozen carried-forward candidate
- gate keys:
  - `{g1}`
  - `{g2}`
- nontranslation key:
  - `{nt}`
- sign key:
  - `{sk}`

## What v63 established
- the clean v62 candidate is **not** confined to the frozen `N288 harder` benchmark
- the same frozen process-only coordinate system remains clean on fresh `N384 harder` seeds `{panel['seeds']}`: overall `{acc:.3f}`, translation `{tacc:.3f}`
- the worst clean gate-support margin on the new panel is still comfortably positive: `{worst:.6f}`
- immediate bottom-layer rewrite remains unjustified
- interface bundles should now be described more carefully as **boundary-layer measurement/coupling/observability structures** inside the physical information unit, not as mere wires and not as final semantic judges

## Current honest boundary
v63 is a stronger farther-scale result, but it still has limits.
- it is still a **bounded panel-family** success, not proof of unrestricted all-scale invariance
- the new panel extends scale and seed coverage, but does **not** yet change the case grammar beyond the current harder family
- it strengthens Stage 1 as a frozen comparator substrate for future Stage-2 branches, but does **not** eliminate the need for broader nuisance or new case-family audits

## Authoritative next task
**Change the nuisance grammar under the frozen v62 candidate before opening Stage 2 as mainline.**
Recommended order:
1. run a broader nuisance family at `N384` or another farther unseen scale that changes timing/amplitude grammar rather than only adding seeds
2. if that remains clean, open appendix-level `Phi`-family / `k`-canonicalization diagnostics on the clean coordinate system
3. only then decide whether a Stage-2 substrate branch should be opened in parallel against the frozen Stage-1 comparator
"""

bootstrap = f"""# NEXT CHAT BOOTSTRAP — v63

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
   - `outputs/stage1_raw_process_only_farther_unseen_scale_n384_harder_seedexp_frozen_v62_candidate/STAGE1_RAW_PROCESS_ONLY_FARTHER_UNSEEN_SCALE_N384_HARDER_SEEDEXP_FROZEN_V62_CANDIDATE_REPORT.md`

Current authoritative status:
- mainline candidate: **frozen v62 raw/process-only overview-first candidate**
- frozen `N288 harder` benchmark remains clean
- fresh `N384 harder` seeds `{panel['seeds']}` also clear under the frozen candidate: `{acc:.3f} / {tacc:.3f}`
- no new farther-scale residual family is currently active under the clean coordinate system

Immediate next task:
- change nuisance / case grammar under the frozen candidate rather than only replaying the same harder family again
- do **not** reopen the physical core or promote Stage-2 mechanism language to mainline first
- keep `k` / `Phi`-family work appendicial unless it becomes auditable on the clean coordinate system
"""

append_map = {
    'PHILOSOPHY_AND_DEFINITIONS_STAGE1_v62.md': f"""

## v63 note — farther unseen-scale clean result strengthens the frozen Stage-1 comparator
The frozen v62 process-only `Phi_main` candidate now remains clean on a fresh `N384 harder` panel with seeds `{panel['seeds']}`.
This matters philosophically because it sharpens what Stage 1 has actually earned:
- a clean process-derived semantic mapping is no longer only a frozen-benchmark object
- the current substrate remains a credible comparator substrate rather than an immediately disposable provisional toy
- entering Stage 2 still does **not** require first narrating the present substrate as physically exhausted

## v63 note — `k` should be treated as a controlled re-metrization / canonicalization index, not as a novelty claim
If the project keeps the `k` language, the current evidence supports a narrower and more precise meaning.
`k` should **not** be sold as “there exists a scale index” in the generic sense; that is old.
The more project-specific reading is:
- `k` indexes an admissible way of **cropping**, **coarse-graining**, and **re-metrizing** response space so that placeholder-tracking structure can be isolated from irrelevant spacetime clutter
- a `k`-move may merge dispersed response fragments into a tighter effective observability object only if the move remains auditable and non-collapsing
- in that reading, `k` is closer to a controlled canonicalization operator on response families than to a mere resolution label

Important boundary:
- this is still an **appendicial hypothesis language**, not a promoted mechanism
- until a `k`-indexed transformation is explicitly implemented and audited, the mainline should keep using the simpler `Phi_main` / overview / residual language

## v63 note — interface bundles should be re-described, not discarded
The original project stance correctly refused to treat interface bundles as simple wires.
But after the provenance work and the clean process-only candidate, the current best wording is more precise:
- interface bundles are part of the **physical information unit**
- but they are best described as **boundary-layer measurement / coupling / observability structures**
- they are neither the same thing as the cell-sphere / foam-mesh computation-bearing body nor merely an external readout
- they should remain below the overview / decision layer and should not be narrated as final semantic judges

This change is a refinement of ontology, not a demotion of importance.
It preserves the matter-first stance while keeping measurement, overview, and decision more cleanly separated.
""",
    'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v62.md': f"""

## V63 — fresh farther unseen-scale replay keeps the frozen process-only candidate clean
- Continued from the v62 handoff rather than reopening the physical core.
- Generated a fresh `N384 harder` panel with seeds `{panel['seeds']}` under the same harder case grammar used for the earlier `N288` family.
- Carried forward the frozen v62 process-only candidate exactly as frozen: no key reselection, no new support layers, no target-driven center repair.
- Outcome: overall `{acc:.3f}`, translation `{tacc:.3f}`, zero errors, worst gate-support `{worst:.6f}`.
- Route consequence: the clean process-only candidate has now survived a genuine outside-benchmark farther-scale replay. Immediate substrate rewrite remains unjustified. The next honest move is to change nuisance/case grammar, not to jump straight into Stage-2 substrate replacement.
- Language consequence: `k` is now better treated as an appendix-level canonicalization index on response families, and interface bundles are better described as boundary-layer measurement/coupling structures rather than as undifferentiated bottom-layer substance.
""",
    'BACKUP_AND_REJECTED_PATHS_STAGE1_v62.md': """

## V63 update — interface-bundle semantic elevation remains rejected as mainline wording
The project still rejects two symmetrical mistakes:
1. demoting interface bundles to mere passive wires
2. promoting interface bundles into final semantic judges or pretending they are the whole computation-bearing body

After v63 the better retained wording is:
- keep interface bundles inside the physical information unit
- describe them as boundary-layer measurement/coupling/observability structures
- keep final semantic compression in the overview/readout layer

This is now the preferred middle position unless fresh failures show that the boundary itself must be redrawn.
""",
    'GLOBAL_OVERVIEW_APPENDIX_STAGE1_v62.md': f"""

## v63 farther unseen-scale overview note
The frozen process-only overview candidate now remains clean on a fresh `N384 harder` panel with seeds `{panel['seeds']}`.
This is the first post-v62 result that shows the cleaned overview basis surviving a materially farther unseen scale outside the frozen `N288` benchmark.

Interpretation:
- low-complexity process summaries still behave like a real semantic basis rather than a one-benchmark artifact
- the overview-first line remains the strongest current mainline
- future richer overview families should now be judged against a cleaner and stronger baseline than before

Boundary:
- this does not yet license unrestricted multiscale claims
- the next pressure test should change nuisance grammar, not just extend the same harder family indefinitely

## v63 note on `k` inside the overview appendix
If `k` enters the overview appendix, it should do so as a **controlled family of admissible re-metrizations / canonicalizations** on response summaries.
That means:
- different `k` should define different ways of pruning or compressing spacetime clutter into tighter effective observability objects
- but a promoted `k`-family study must still remain auditable, low-complexity enough to report, and non-collapsing across semantics
""",
    'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v62.md': """

## V63 governance note — clean farther unseen-scale replay lowers the pressure for a pre-Stage-2 rewrite, not the reporting discipline
The frozen process-only candidate now survives a fresh farther unseen-scale replay.
Governance consequence:
- this is meaningful evidence that the current substrate plus boundary-layer observability structures still carry recoverable semantics
- but it still does **not** prove that the physical body directly emits final symbols
- and it still does **not** justify silently rebranding interface bundles or overview coordinates as if they were the symbol source itself

So the correct report remains two-layered:
- physical-response / observability evidence improved
- final semantic compression is still a later controlled readout fact
""",
    'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v62.md': """

## V63 residual note — no new farther-scale family appears on the fresh N384 harder seed-expansion panel
The frozen v62 candidate has now been replayed on a fresh `N384 harder` panel and remains fully clean.
This absence is itself a useful datum.

Interpretation:
- farther-scale relation complexity is not currently growing monotonically with scale under the clean coordinate system
- the next residual families, if they appear, are more likely to come from **changed nuisance grammar** or a genuinely harder farther unseen regime than from merely replaying the old harder family at slightly larger `N`

Operational consequence:
- atlas work should now prioritize failures that survive the clean v62 basis on fresh nuisance families
- old v59 residual families remain historically important, but they are no longer the front line of the current coordinate system
""",
    'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v62.md': """

## V63 geometric note — another negative datum for monotonic complication
The clean `N384 harder` replay provides another negative datum for the geometric appendix axis:
- farther unseen scale extension does not yet force a new relation class to appear under the clean process-only basis

This slightly sharpens the appendix question:
- relation geometry should be sought where residual families actually survive the clean basis
- not every larger `N` implies a new geometric pathology

## v63 note on `k` for the geometric appendix
If retained, `k` is most naturally interpreted here as a **controlled canonicalization index**:
- it labels an auditable way of pruning and re-metrizing response families so that placeholder-tracking structure becomes tighter in an effective observability space
- it is therefore closer to a family of admissible relation transforms than to a generic statement that different resolutions exist

Until such transforms are explicitly built and tested, this remains appendix language only.
""",
    'RESIDUAL_CONDITION_ATLAS_STAGE1_v62.md': """

## v63 update
No new named farther-scale residual family has appeared on the fresh `N384 harder` seed-expansion panel under the frozen v62 candidate.
Practical consequence:
- the atlas remains historically valid but operationally unchanged
- the next atlas-worthy entries should come from grammar-shifted nuisance or genuinely harsher farther unseen conditions, not from replaying the same current harder family alone
""",
}

for src_name, extra in append_map.items():
    src = DOCS / src_name
    dst = DOCS / src_name.replace('_v62', '_v63')
    dst.write_text(src.read_text(encoding='utf-8').rstrip() + '\n' + extra.strip('\n') + '\n', encoding='utf-8')

(DOCS / 'PROJECT_HANDOFF_STAGE1_v63.md').write_text(handoff, encoding='utf-8')
(DOCS / 'NEXT_CHAT_BOOTSTRAP_v63.txt').write_text(bootstrap, encoding='utf-8')

# Refresh unversioned entrypoints to v63
(DOCS / 'PROJECT_HANDOFF_STAGE1.md').write_text(handoff, encoding='utf-8')
(DOCS / 'NEXT_CHAT_BOOTSTRAP.txt').write_text(bootstrap, encoding='utf-8')
for stem in [
    'PHILOSOPHY_AND_DEFINITIONS_STAGE1',
    'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1',
    'BACKUP_AND_REJECTED_PATHS_STAGE1',
    'GLOBAL_OVERVIEW_APPENDIX',
    'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1',
    'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1',
    'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1',
    'RESIDUAL_CONDITION_ATLAS_STAGE1',
]:
    (DOCS / f'{stem}.md').write_text((DOCS / f'{stem}_v63.md').read_text(encoding='utf-8'), encoding='utf-8')

manifest = {
    'version': 'v63',
    'mainline_architecture': 'frozen v62 raw/process-only overview-first candidate',
    'historical_benchmark_reference': 'v59 stack frozen N288 harder benchmark',
    'fresh_farther_unseen_scale_result': 'N384 harder seeds 7-14 clean under frozen v62 candidate',
    'next_authoritative_task': 'change nuisance/case grammar under the frozen v62 candidate before opening Stage 2 as mainline',
    'new_files': [
        'outputs/stage1_raw_process_only_farther_unseen_scale_n384_harder_seedexp_frozen_v62_candidate/STAGE1_RAW_PROCESS_ONLY_FARTHER_UNSEEN_SCALE_N384_HARDER_SEEDEXP_FROZEN_V62_CANDIDATE_REPORT.md',
        'outputs/stage1_raw_process_only_farther_unseen_scale_n384_harder_seedexp_frozen_v62_candidate/stage1_raw_process_only_farther_unseen_scale_n384_harder_seedexp_frozen_v62_candidate_analysis.json',
        'docs/PROJECT_HANDOFF_STAGE1_v63.md',
        'docs/PHILOSOPHY_AND_DEFINITIONS_STAGE1_v63.md',
        'docs/RESIDUAL_CONDITION_ATLAS_STAGE1_v63.md'
    ],
    'packages': {
        'restart_full': 'cell_sphere_core_stage1_restart_full_v63.zip',
        'handoff_bundle': 'cell_sphere_core_stage1_handoff_bundle_v63.zip',
        'reports_only': 'cell_sphere_core_stage1_reports_only_v63.zip'
    }
}
(ROOT / 'MANIFEST_v63.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
