# Stage-1 appendix-level Phi-family / k-canonicalization diagnostics — round 1

## Why this study exists
The frozen raw/process-only `Phi_main` now stays clean across:
- the frozen `N288 harder` benchmark
- farther unseen scale `N384 harder`
- the first farther grammar family (`early_sharp / mid_balanced / late_soft`) through seed expansion
- the second farther grammar family (`early_balanced / mid_soft / late_sharp`) through seed expansion

This is the first point where appendix-level `Phi-family / k-canonicalization diagnostics` can be opened **without** being confused for emergency rescue or hidden mainline replacement.

## Governance status
This study is **appendix-only**.
It does **not**:
- change the frozen Stage-1 mainline
- promote any new mapping into `Phi_main`
- justify physical-core rewrite
- justify Stage-2 substrate replacement

It does:
- test whether lightweight `k`-family canonicalizations preserve semantic recoverability on a farther unseen grammar family
- provide relation evidence about whether profile-conditioned reparameterization is stable enough to study further

## Frozen reference candidate
The reference remains the v62 raw/process-only candidate:
- gate keys:
  - `process_state_diagnostics.active_summary.mean_static_index`
  - `interface_lineage_diagnostics.tracks.local_propagation_track.active_mean_signed_polarity`
- nontranslation key:
  - `state_memory_diagnostics.peak_memory_trace_strength`
- sign key:
  - `interface_lineage_diagnostics.tracks.discrete_channel_track.active_family_axis_balance.dynamic_phasic_family.x`

## Diagnostic panel
- scale: `N384`
- grammar family: `early_balanced / mid_soft / late_sharp`
- seeds: `15-22`
- total target cases: `80`

## Diagnostic k-family
### `k0_raw_standardized`
Featurewise standardization only on the current four process-derived coordinates.

### `k1_profile_centered`
Subtract profile-conditioned background offsets before standardization.
Interpretation: a light-weight grammar-aware reparameterization.

### `k2_profile_centered_gate_radial`
Apply `k1`, then radially normalize the two coarse gate coordinates.
Interpretation: preserve gate direction while suppressing gate-magnitude drift.

## Reciprocal seed-split evaluation
Two reciprocal seed splits were evaluated:
- train `15-18` -> test `19-22`
- train `19-22` -> test `15-18`

### Result summary
All three `k` variants remain:
- overall `1.000`
- translation `1.000`

on both reciprocal seed splits.

## Geometry / relation summary
### Full-panel compactness and separation
- `k0_raw_standardized`
  - max intra radius: `1.292325`
  - min inter-centroid distance: `2.580106`
  - margin ratio: `1.996484`
- `k1_profile_centered`
  - max intra radius: `1.144414`
  - min inter-centroid distance: `1.775925`
  - margin ratio: `1.551820`
- `k2_profile_centered_gate_radial`
  - max intra radius: `1.126692`
  - min inter-centroid distance: `1.759728`
  - margin ratio: `1.561854`

### Reading
- `k1` and `k2` slightly tighten the largest within-class radius on this panel.
- Neither produces a recoverability gain over `k0` because the frozen panel is already clean.
- Therefore the correct reading is **relation evidence**, not **promotion evidence**.

## Authoritative conclusion
Appendix-level `Phi-family / k-canonicalization diagnostics` may now proceed as a governed parallel branch.
But the correct governance stance remains:
- keep the frozen Stage-1 mainline unchanged
- treat `k` as a diagnostic canonicalization family, not as a new mechanism
- require broader cross-family comparison before any stronger claim is made

## Next authoritative task
Run the same appendix diagnostic family on the first farther grammar family and compare both N384 grammar families inside one shared `Phi-family / k` notebook.
