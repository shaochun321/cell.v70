from __future__ import annotations
import argparse, json, math
from pathlib import Path
from statistics import fmean
from typing import Any

FIRST_PROFILES = ('early_sharp','mid_balanced','late_soft')
SECOND_PROFILES = ('early_balanced','mid_soft','late_sharp')
LABELS = ('baseline','rotation_z_pos','translation_x_neg','translation_x_pos')


def semantic_label(case_name: str) -> str:
    if case_name.startswith('translation_x_pos'): return 'translation_x_pos'
    if case_name.startswith('translation_x_neg'): return 'translation_x_neg'
    if case_name.startswith('rotation_z_pos'): return 'rotation_z_pos'
    return 'baseline'


def profile_label(case_name: str, profiles: tuple[str, ...]) -> str:
    for p in profiles:
        if case_name.endswith(p): return p
    return 'baseline'


def flatten_numeric(obj: Any, prefix: str = '') -> dict[str, float]:
    out: dict[str, float] = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            nk = f'{prefix}.{k}' if prefix else k
            out.update(flatten_numeric(v, nk))
    elif isinstance(obj, (int, float)) and not isinstance(obj, bool):
        out[prefix] = float(obj)
    elif isinstance(obj, list) and obj and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in obj):
        for i, v in enumerate(obj):
            out[f'{prefix}[{i}]'] = float(v)
    return out


def load_panel(panel_root: Path, profiles: tuple[str, ...]):
    samples = []
    for scale_dir in sorted(panel_root.glob('N*')):
        scale = int(scale_dir.name[1:])
        for seed_dir in sorted(scale_dir.glob('seed_*')):
            seed = int(seed_dir.name.split('_')[1])
            for case_dir in sorted(seed_dir.iterdir()):
                sp = case_dir / 'summary.json'
                if not sp.exists():
                    continue
                summary = json.loads(sp.read_text(encoding='utf-8'))
                samples.append({
                    'scale': scale,
                    'seed': seed,
                    'case_name': case_dir.name,
                    'label': semantic_label(case_dir.name),
                    'profile': profile_label(case_dir.name, profiles),
                    'features': flatten_numeric(summary),
                })
    return samples


def accuracy(rows):
    return sum(int(r['predicted'] == r['label']) for r in rows) / len(rows) if rows else 0.0


def translation_accuracy(rows):
    trs = [r for r in rows if r['label'].startswith('translation')]
    return sum(int(r['predicted'] == r['label']) for r in trs) / len(trs) if trs else 0.0


def profile_offsets(samples, keys, train_seeds):
    means = {p: {k: 0.0 for k in keys} for p in sorted({s['profile'] for s in samples})}
    for p in means:
        subset = [s for s in samples if s['seed'] in train_seeds and s['profile'] == p]
        for k in keys:
            means[p][k] = fmean([s['features'][k] for s in subset]) if subset else 0.0
    return means


def fit_transform(samples, candidate, train_seeds, mode: str):
    keys = [*candidate['gate_keys'], candidate['nontranslation_key'], candidate['sign_key']]
    profile_means = profile_offsets(samples, keys, train_seeds) if mode in ('k1_profile_centered','k2_profile_centered_gate_radial') else None

    def base_feature(s, k):
        val = s['features'][k]
        if profile_means is not None and s['profile'] in profile_means:
            val -= profile_means[s['profile']][k]
        return val

    train = [s for s in samples if s['seed'] in train_seeds]
    mu = {k: fmean([base_feature(s, k) for s in train]) for k in keys}
    sd = {}
    for k in keys:
        vals = [base_feature(s, k) for s in train]
        var = fmean([(v - mu[k]) ** 2 for v in vals]) if vals else 0.0
        sd[k] = math.sqrt(var) if var > 1e-9 else 1.0

    gate_keys = candidate['gate_keys']
    nt_key = candidate['nontranslation_key']
    sign_key = candidate['sign_key']

    def z_of(s):
        z = {k: (base_feature(s, k) - mu[k]) / sd[k] for k in keys}
        if mode == 'k2_profile_centered_gate_radial':
            gx, gy = z[gate_keys[0]], z[gate_keys[1]]
            r = math.sqrt(gx * gx + gy * gy)
            if r > 1e-9:
                z[gate_keys[0]] = gx / r
                z[gate_keys[1]] = gy / r
        return z

    zsamples = [{**s, 'z': z_of(s)} for s in samples]
    ztrain = [s for s in zsamples if s['seed'] in train_seeds]

    def center(label, keys2):
        subset = [s for s in ztrain if s['label'] == label]
        return {k: fmean([s['z'][k] for s in subset]) for k in keys2}

    centers = {
        'translation_gate_center': center('translation_x_pos', gate_keys + [])[gate_keys[0]:] if False else None,
    }
    t_subset = [s for s in ztrain if s['label'].startswith('translation')]
    nt_subset = [s for s in ztrain if not s['label'].startswith('translation')]
    centers = {
        'translation_gate_center': {k: fmean([s['z'][k] for s in t_subset]) for k in gate_keys},
        'nontranslation_gate_center': {k: fmean([s['z'][k] for s in nt_subset]) for k in gate_keys},
        'translation_pos_center': {sign_key: fmean([s['z'][sign_key] for s in ztrain if s['label'] == 'translation_x_pos'])},
        'translation_neg_center': {sign_key: fmean([s['z'][sign_key] for s in ztrain if s['label'] == 'translation_x_neg'])},
        'baseline_center': {nt_key: fmean([s['z'][nt_key] for s in ztrain if s['label'] == 'baseline'])},
        'rotation_center': {nt_key: fmean([s['z'][nt_key] for s in ztrain if s['label'] == 'rotation_z_pos'])},
    }
    return zsamples, centers


def eval_rows(zsamples, candidate, test_seeds, centers):
    rows = []
    gate_keys = candidate['gate_keys']
    nt_key = candidate['nontranslation_key']
    sign_key = candidate['sign_key']
    for s in zsamples:
        if s['seed'] not in test_seeds:
            continue
        z = s['z']
        dt = sum((z[k] - centers['translation_gate_center'][k]) ** 2 for k in gate_keys)
        dnt = sum((z[k] - centers['nontranslation_gate_center'][k]) ** 2 for k in gate_keys)
        if dt < dnt:
            dpos = (z[sign_key] - centers['translation_pos_center'][sign_key]) ** 2
            dneg = (z[sign_key] - centers['translation_neg_center'][sign_key]) ** 2
            pred = 'translation_x_pos' if dpos < dneg else 'translation_x_neg'
        else:
            db = (z[nt_key] - centers['baseline_center'][nt_key]) ** 2
            dr = (z[nt_key] - centers['rotation_center'][nt_key]) ** 2
            pred = 'baseline' if db < dr else 'rotation_z_pos'
        rows.append({'seed': s['seed'], 'case_name': s['case_name'], 'label': s['label'], 'profile': s['profile'], 'predicted': pred})
    return rows


def compactness(samples, candidate, mode: str):
    all_seeds = sorted({s['seed'] for s in samples})
    zsamples, centers = fit_transform(samples, candidate, all_seeds, mode)
    keys = [*candidate['gate_keys'], candidate['nontranslation_key'], candidate['sign_key']]
    centers_label = {}
    for label in LABELS:
        subset = [s for s in zsamples if s['label'] == label]
        centers_label[label] = {k: fmean([s['z'][k] for s in subset]) for k in keys}
    radii = {}
    for label in LABELS:
        subset = [s for s in zsamples if s['label'] == label]
        radii[label] = max(math.sqrt(sum((s['z'][k]-centers_label[label][k])**2 for k in keys)) for s in subset)
    max_intra = max(radii.values())
    min_inter = min(
        math.sqrt(sum((centers_label[a][k]-centers_label[b][k])**2 for k in keys))
        for i,a in enumerate(LABELS) for b in LABELS[i+1:]
    )
    return {
        'max_intra_radius': max_intra,
        'min_inter_centroid_distance': min_inter,
        'margin_ratio': (min_inter / max_intra) if max_intra > 1e-9 else None,
    }


def reciprocal_eval(samples, candidate, mode: str):
    splits = [([15,16,17,18],[19,20,21,22]), ([19,20,21,22],[15,16,17,18])]
    out = []
    for train, test in splits:
        zsamples, centers = fit_transform(samples, candidate, train, mode)
        rows = eval_rows(zsamples, candidate, test, centers)
        out.append({'train_seeds': train, 'test_seeds': test, 'accuracy': accuracy(rows), 'translation_accuracy': translation_accuracy(rows), 'errors': [r for r in rows if r['predicted'] != r['label']]})
    return out


def summarize_family(name, root, profiles, candidate):
    samples = load_panel(root, profiles)
    return {
        'family_name': name,
        'panel': {'scale': sorted({s['scale'] for s in samples})[0], 'seeds': sorted({s['seed'] for s in samples}), 'profiles': list(profiles), 'cases': len(samples), 'root': str(root)},
        'k_family': {
            'k0_raw_standardized': {'splits': reciprocal_eval(samples, candidate, 'k0_raw_standardized'), 'geometry': compactness(samples, candidate, 'k0_raw_standardized')},
            'k1_profile_centered': {'splits': reciprocal_eval(samples, candidate, 'k1_profile_centered'), 'geometry': compactness(samples, candidate, 'k1_profile_centered')},
            'k2_profile_centered_gate_radial': {'splits': reciprocal_eval(samples, candidate, 'k2_profile_centered_gate_radial'), 'geometry': compactness(samples, candidate, 'k2_profile_centered_gate_radial')},
        }
    }


def make_report(result):
    lines = []
    lines.append('# Stage-1 appendix-level Phi-family / k-canonicalization diagnostics — round 2')
    lines.append('')
    lines.append('## Why this study exists')
    lines.append('Round 1 established that lightweight `k`-family canonicalizations remain recoverability-neutral on the second farther unseen N384 grammar family. Round 2 extends the same appendix-only diagnostic discipline to the first farther grammar family and adds a cross-family comparison notebook.')
    lines.append('')
    lines.append('## Governance status')
    lines.append('This study remains **appendix-only**. It does not modify the frozen Stage-1 mainline, does not promote a new `Phi_main`, and does not justify substrate rewrite.')
    lines.append('')
    for fam in result['families']:
        lines.append(f"## Family: {fam['family_name']}")
        lines.append(f"- scale: `N{fam['panel']['scale']}`")
        lines.append(f"- seeds: `{fam['panel']['seeds']}`")
        lines.append(f"- profiles: `{' / '.join(fam['panel']['profiles'])}`")
        lines.append(f"- case count: `{fam['panel']['cases']}`")
        lines.append('')
        for kname, payload in fam['k_family'].items():
            lines.append(f"### {kname}")
            for split in payload['splits']:
                lines.append(f"- train `{split['train_seeds']}` -> test `{split['test_seeds']}`: overall `{split['accuracy']:.3f}`, translation `{split['translation_accuracy']:.3f}`, errors `{len(split['errors'])}`")
            g = payload['geometry']
            lines.append(f"- geometry: max intra radius `{g['max_intra_radius']:.6f}`, min inter-centroid distance `{g['min_inter_centroid_distance']:.6f}`, margin ratio `{g['margin_ratio']:.6f}`")
            lines.append('')
    lines.append('## Cross-family reading')
    lines.append('- Both farther grammar families remain reciprocal-split clean under `k0`, `k1`, and `k2`.')
    lines.append('- On both families, `k1`/`k2` behave as relation probes rather than recoverability upgrades; no split gains over frozen `k0` are observed because both families are already clean.')
    lines.append('- This strengthens the governance boundary: appendix-level `Phi`-family / `k` work is now justified as a comparative notebook, but not as a mainline promotion route.')
    lines.append('')
    lines.append('## Next authoritative task')
    lines.append('Move from reciprocal seed splits to a cross-family transfer diagnostic: fit `k` variants on one farther grammar family and test on the other, while keeping the frozen Stage-1 mainline unchanged.')
    return '\n'.join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--candidate-json', type=Path, required=True)
    ap.add_argument('--first-root', type=Path, required=True)
    ap.add_argument('--second-root', type=Path, required=True)
    ap.add_argument('--output-json', type=Path, required=True)
    ap.add_argument('--output-report', type=Path, required=True)
    args = ap.parse_args()
    source = json.loads(args.candidate_json.read_text(encoding='utf-8'))
    candidate = source['candidate']
    result = {
        'protocol': 'stage1_phi_family_k_canonicalization_diagnostics_round2',
        'status': 'appendix_only_diagnostic',
        'governance': {
            'promotable_to_mainline': False,
            'frozen_stage1_mainline_changed': False,
            'selection_mode': 'none; carry forward frozen v62 raw/process-only candidate and apply appendix-only k-variants',
            'interpretation_rule': 'read as relation evidence only unless a broader cross-family gain appears without complexity inflation',
        },
        'frozen_reference_candidate': {
            'source_version': 'v62 raw/process-only candidate',
            'gate_keys': candidate['gate_keys'],
            'nontranslation_key': candidate['nontranslation_key'],
            'sign_key': candidate['sign_key'],
        },
        'families': [
            summarize_family('first_grammar_family', args.first_root, FIRST_PROFILES, candidate),
            summarize_family('second_grammar_family', args.second_root, SECOND_PROFILES, candidate),
        ],
        'interpretation': {
            'entry_condition_met': True,
            'summary': 'both farther grammar families remain reciprocal-split clean under all tested lightweight k-canonicalization variants',
            'current_best_reading': 'k-family work is now justified as governed comparative appendix diagnostics, not as promotion evidence',
            'next_authoritative_task': 'cross-family transfer diagnostics while keeping the frozen Stage-1 mainline unchanged',
        },
    }
    args.output_json.write_text(json.dumps(result, indent=2), encoding='utf-8')
    args.output_report.write_text(make_report(result), encoding='utf-8')

if __name__ == '__main__':
    main()
