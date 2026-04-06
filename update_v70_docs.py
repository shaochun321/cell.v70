from __future__ import annotations
import json, shutil
from pathlib import Path
BASE = Path('/mnt/data')
ROUND2_JSON = BASE/'stage1_phi_family_k_canonicalization_diagnostics_round2_analysis.json'
REPORT = BASE/'STAGE1_PHI_FAMILY_K_CANONICALIZATION_DIAGNOSTICS_ROUND2_REPORT.md'
obj = json.loads(ROUND2_JSON.read_text())
f1, f2 = obj['families']

def copy_append(src_name: str, dst_name: str, appendix: str):
    text = (BASE/src_name).read_text(encoding='utf-8')
    (BASE/dst_name).write_text(text + '\n\n' + appendix.strip() + '\n', encoding='utf-8')

handoff = f'''# PROJECT HANDOFF — STAGE 1 (v70)

## Current authoritative status
- frozen mainline reference: **v62 raw/process-only candidate**
- frozen benchmark status: **N288 harder clean**
- farther unseen scale status: **N384 harder clean**
- first farther grammar family (`early_sharp / mid_balanced / late_soft`): **clean through seed expansion**
- second farther grammar family (`early_balanced / mid_soft / late_sharp`): **clean through seed expansion**
- appendix branch status: **Phi-family / k-canonicalization diagnostics are now open as a governed parallel notebook**

## What v70 actually did
- kept the frozen v62 process-only mainline unchanged
- reconstructed a fixed first farther grammar-family raw panel at `N384` because the earlier raw root was not preserved as a reusable directory
- ran the same appendix-level `Phi-family / k-canonicalization diagnostics` on that reconstructed first family
- compared the first and second farther grammar families inside one shared notebook

## What v70 established
- `k0_raw_standardized` remains reciprocal-split clean on the reconstructed first farther grammar family: `1.000 / 1.000`
- `k1_profile_centered` falls to `0.900 / 0.900` on the reconstructed first farther grammar family
- `k2_profile_centered_gate_radial` returns the first farther grammar family to `1.000 / 1.000`
- the second farther grammar family from v69 remains reciprocal-split clean under `k0`, `k1`, and `k2`
- therefore appendix-level `k` work is now justified as **comparative relation diagnostics**, but current `k1` is not a promotable replacement even in appendix language

## Current honest boundary
v70 does **not**:
- replace the frozen Stage-1 mainline
- justify physical-core rewrite
- justify Stage-2 substrate replacement
- prove that the reconstructed first-family panel is a byte-for-byte replay of the earlier v65/v66 raw panel

## Authoritative next task
**Run cross-family transfer diagnostics**:
- fit each `k` variant on one farther grammar family
- test it on the other farther grammar family
- keep the frozen Stage-1 mainline unchanged throughout
'''
(BASE/'PROJECT_HANDOFF_STAGE1_v70.md').write_text(handoff, encoding='utf-8')

bootstrap = '''# NEXT CHAT BOOTSTRAP — v70

Read in this order:
1. `PROJECT_HANDOFF_STAGE1_v70.md`
2. `PHILOSOPHY_AND_DEFINITIONS_STAGE1_v70.md`
3. `DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v70.md`
4. `BACKUP_AND_REJECTED_PATHS_STAGE1_v70.md`
5. `GLOBAL_OVERVIEW_APPENDIX_STAGE1_v70.md`
6. `READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v70.md`
7. `RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v70.md`
8. `GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v70.md`
9. `RESIDUAL_CONDITION_ATLAS_STAGE1_v70.md`
10. latest reports:
   - `STAGE1_RAW_PROCESS_ONLY_FARTHER_UNSEEN_SCALE_N384_SECOND_GRAMMAR_SEEDEXP_FROZEN_V62_CANDIDATE_REPORT.md`
   - `STAGE1_PHI_FAMILY_K_CANONICALIZATION_DIAGNOSTICS_ROUND1_REPORT.md`
   - `STAGE1_PHI_FAMILY_K_CANONICALIZATION_DIAGNOSTICS_ROUND2_REPORT.md`

Current authoritative status:
- frozen mainline reference: **v62 raw/process-only candidate**
- `N288 harder`: **clean**
- `N384 harder`: **clean**
- first farther grammar family: **clean through seed expansion**
- second farther grammar family: **clean through seed expansion**
- appendix `Phi-family / k` notebook: **open, but diagnostic only**

Immediate next task:
- run **cross-family transfer diagnostics** for the `k` variants
- keep the frozen Stage-1 mainline unchanged
- do not narrate appendix `k` work as mechanism promotion
'''
(BASE/'NEXT_CHAT_BOOTSTRAP_v70.txt').write_text(bootstrap, encoding='utf-8')

copy_append('PHILOSOPHY_AND_DEFINITIONS_STAGE1_v69.md','PHILOSOPHY_AND_DEFINITIONS_STAGE1_v70.md', '''## v70 appendix-boundary note
The first farther grammar family now has an appendix-level `k`-diagnostic comparison against the second farther grammar family. Current reading:
- `k0` remains clean on both farther grammar families
- `k1_profile_centered` is **not** uniformly stable across families
- `k2_profile_centered_gate_radial` repairs that instability on the reconstructed first-family panel
Therefore `k` remains a diagnostic canonicalization family, not a promoted mechanism.

## v70 ontology note on reconstructed families
When an older raw panel is no longer preserved as a reusable directory, a later appendix study may reconstruct a family under an explicit fixed parameterization. Such a reconstructed panel is valid for governed diagnostics, but it must not be narrated as a byte-for-byte replay of the original raw study.''')

copy_append('DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v69.md','DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v70.md', '''## V70 — Phi-family / k round 2 across both farther grammar families
- kept the frozen v62 raw/process-only candidate unchanged
- reconstructed the first farther N384 grammar family under an explicit fixed parameterization because its earlier raw root was not preserved as a reusable directory
- ran the same appendix `k0 / k1 / k2` reciprocal seed-split diagnostics on that reconstructed family
- compared the reconstructed first family against the v69 second-family round-1 notebook
- outcome: `k0` remains clean on both families; `k1` drops to `0.900 / 0.900` on the reconstructed first family; `k2` returns that family to `1.000 / 1.000`
- consequence: appendix `k` work is now justified as a comparative notebook, but `k1` is explicitly demoted as a non-uniform family transform rather than a stable cross-family upgrade''')

copy_append('BACKUP_AND_REJECTED_PATHS_STAGE1_v69.md','BACKUP_AND_REJECTED_PATHS_STAGE1_v70.md', '''## V70 caution — appendix canonicalization is not yet a promotable replacement
The round-2 comparison across two farther grammar families strengthens the rule that appendix canonicalization work should stay out of the mainline for now.
Why:
- `k0` already stays clean on both families
- `k1_profile_centered` is not uniform across families
- `k2` can repair the first-family drop, but this is still relation evidence rather than a demonstrated mainline gain
Retain appendix `k` work as a governed notebook and cross-family probe, not as a replacement for frozen Stage-1 coordinates.''')

copy_append('GLOBAL_OVERVIEW_APPENDIX_STAGE1_v69.md','GLOBAL_OVERVIEW_APPENDIX_STAGE1_v70.md', '''## V70 appendix note — comparative k-family diagnostics across farther grammar families
The appendix now contains a two-family N384 notebook:
- first farther grammar family (`early_sharp / mid_balanced / late_soft`), reconstructed under explicit fixed parameterization
- second farther grammar family (`early_balanced / mid_soft / late_sharp`)
Reading:
- the frozen Stage-1 overview/process coordinates remain sufficient on both families under `k0`
- profile-centered canonicalization (`k1`) is not family-uniform
- gate-radial normalization on top of profile-centering (`k2`) restores clean reciprocal-split performance on the reconstructed first family
This supports using appendix `k` work as a relation probe into profile-conditioned drift, not as proof that the mainline overview basis must be replaced.''')

copy_append('READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v69.md','READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v70.md', '''## V70 governance note — appendix transform success must not be narrated as mainline deficiency
A transform family that is opened only after the frozen mainline is already clean on multiple farther panels is governance-safe only if it remains clearly labeled as appendix diagnostics.
The round-2 `k` comparison is the model case:
- `k0` is already clean on both farther families
- `k1` fails uniformly enough to prove appendix transforms can also overfit family-specific structure
- `k2` recovers the reconstructed first family, but that does not create a right to narrate the frozen mainline as deficient
Governance consequence: appendix transforms may produce relation evidence; they do not automatically outrank a simpler clean mainline.''')

copy_append('RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v69.md','RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v70.md', '''## V70 relation note — family-sensitive canonicalization without residual emergence
The round-2 appendix notebook produces an informative negative datum:
- no new farther residual family appears on either N384 grammar family under frozen Stage-1 coordinates
- yet `k1_profile_centered` destabilizes the reconstructed first family while remaining clean on the second
This is relation evidence that family-conditioned canonicalization itself can introduce distortion. Therefore appendix `k` transforms should be studied as possible relation operators, not assumed to be monotone improvements.''')

copy_append('GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v69.md','GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v70.md', '''## V70 geometric-relation note — canonicalization family comparison
The appendix now has a genuine cross-family geometric note:
- the same `k1_profile_centered` canonicalization is not stable across the two farther N384 grammar families
- adding gate-radial normalization (`k2`) restores the reconstructed first family to reciprocal-split cleanliness
This weakly supports the idea that some profile-conditioned drift lives more in gate-magnitude geometry than in gate-direction geometry. It still does not justify promoting geometric canonicalization ideas into mechanism.''')

copy_append('RESIDUAL_CONDITION_ATLAS_STAGE1_v69.md','RESIDUAL_CONDITION_ATLAS_STAGE1_v70.md', '''## V70 atlas note
No new named farther residual family is opened by the round-2 appendix notebook.
Practical consequence:
- the current atlas remains unchanged
- the new information is about family-conditioned canonicalization stability, not about a new semantic miss family''')

manifest = {
    'version': 'v70',
    'mainline_reference': 'v62 raw/process-only candidate',
    'new_files': [
        'STAGE1_PHI_FAMILY_K_CANONICALIZATION_DIAGNOSTICS_ROUND2_REPORT.md',
        'stage1_phi_family_k_canonicalization_diagnostics_round2_analysis.json',
        'PROJECT_HANDOFF_STAGE1_v70.md',
        'NEXT_CHAT_BOOTSTRAP_v70.txt',
        'PHILOSOPHY_AND_DEFINITIONS_STAGE1_v70.md',
        'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v70.md',
        'BACKUP_AND_REJECTED_PATHS_STAGE1_v70.md',
        'GLOBAL_OVERVIEW_APPENDIX_STAGE1_v70.md',
        'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v70.md',
        'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v70.md',
        'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v70.md',
        'RESIDUAL_CONDITION_ATLAS_STAGE1_v70.md'
    ],
    'authoritative_next_task': 'cross-family transfer diagnostics for appendix k-variants while keeping the frozen Stage-1 mainline unchanged',
    'important_boundary': 'the first farther grammar family panel in round 2 was reconstructed under an explicit fixed parameterization because the older raw root was not preserved'
}
(BASE/'MANIFEST_v70.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
print('[OK] wrote v70 docs')
