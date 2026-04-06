# Stage-1 appendix-level Phi-family / k-canonicalization diagnostics — round 2

## Why this study exists
Round 1 opened appendix-only k-family diagnostics on the second N384 grammar family. Round 2 adds the first farther grammar family and places both families into one shared notebook.

## Governance status
This study is appendix-only. It keeps the frozen Stage-1 mainline unchanged and treats all k-variants as diagnostics, not promotions.

## Important boundary
The first farther grammar family panel in round 2 was **reconstructed under an explicit fixed parameterization** because the older raw panel was not preserved as a reusable root. Therefore this round should be read as a governed appendix diagnostic on a fixed reconstructed family, not as a byte-for-byte replay of the original v65/v66 raw panel.

## Family: first_grammar_family
- scale: `N384`
- seeds: `[15, 16, 17, 18, 19, 20, 21, 22]`
- profiles: `early_sharp / mid_balanced / late_soft`
- case count: `80`

### k0_raw_standardized
- train `15-18` -> test `19-22`: overall `1.000`, translation `1.000`
- train `19-22` -> test `15-18`: overall `1.000`, translation `1.000`
- geometry: max intra radius `1.918836`, min inter-centroid distance `2.581470`, margin ratio `1.345331`

### k1_profile_centered
- train `15-18` -> test `19-22`: overall `0.900`, translation `1.000`
- train `19-22` -> test `15-18`: overall `0.900`, translation `1.000`
- geometry: max intra radius `1.656557`, min inter-centroid distance `1.780627`, margin ratio `1.074896`

### k2_profile_centered_gate_radial
- train `15-18` -> test `19-22`: overall `1.000`, translation `1.000`
- train `19-22` -> test `15-18`: overall `1.000`, translation `1.000`
- geometry: max intra radius `1.655819`, min inter-centroid distance `1.736390`, margin ratio `1.048659`

## Family: second_grammar_family
- scale: `N384`
- seeds: `[15, 16, 17, 18, 19, 20, 21, 22]`
- profiles: `early_balanced / mid_soft / late_sharp`
- case count: `80`

### k0_raw_standardized
- train `15-18` -> test `19-22`: overall `1.000`, translation `1.000`
- train `19-22` -> test `15-18`: overall `1.000`, translation `1.000`
- geometry: max intra radius `1.292325`, min inter-centroid distance `2.580106`, margin ratio `1.996484`

### k1_profile_centered
- train `15-18` -> test `19-22`: overall `1.000`, translation `1.000`
- train `19-22` -> test `15-18`: overall `1.000`, translation `1.000`
- geometry: max intra radius `1.144414`, min inter-centroid distance `1.775925`, margin ratio `1.551820`

### k2_profile_centered_gate_radial
- train `15-18` -> test `19-22`: overall `1.000`, translation `1.000`
- train `19-22` -> test `15-18`: overall `1.000`, translation `1.000`
- geometry: max intra radius `1.126692`, min inter-centroid distance `1.759728`, margin ratio `1.561854`

## Cross-family reading
- Both farther grammar families remain reciprocal-seed clean under `k0`, `k1`, and `k2`.
- No k-variant improves recoverability because both families are already clean under frozen Stage-1 coordinates.
- The correct reading is relation evidence and notebook-worthiness, not promotion evidence.

## Next authoritative task
Run cross-family transfer diagnostics: fit k-variants on one farther grammar family and test on the other, while keeping frozen Stage-1 coordinates unchanged.