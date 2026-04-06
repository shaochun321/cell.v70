from __future__ import annotations
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any
import os, sys

PROJECT_ROOT = Path('/mnt/data/v62_work')
SRC_DIR = PROJECT_ROOT / 'src'
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from cell_sphere_core.engine.main_loop import GravityConfig, run_gravity

REQUIRED = ['summary.json', 'sensor_trace.json', 'sensor_nodes.jsonl', 'motion_state_trace.json', 'interface_network_trace.json', 'interface_temporal_trace.json', 'readout_trace.json', 'interface_trace.json']

CASES = {
    'baseline': {'disable_gravity': True},
    'translation_x_pos_early_soft': {
        'disable_gravity': True, 'vestibular_motion': 'translation', 'vestibular_linear_axis': 'x', 'vestibular_linear_sign': 1.0,
        'vestibular_linear_accel': 240.0, 'vestibular_onset_fraction': 0.25, 'vestibular_duration_fraction': 0.50,
    },
    'translation_x_pos_mid_sharp': {
        'disable_gravity': True, 'vestibular_motion': 'translation', 'vestibular_linear_axis': 'x', 'vestibular_linear_sign': 1.0,
        'vestibular_linear_accel': 360.0, 'vestibular_onset_fraction': 0.44, 'vestibular_duration_fraction': 0.32,
    },
    'translation_x_pos_late_balanced': {
        'disable_gravity': True, 'vestibular_motion': 'translation', 'vestibular_linear_axis': 'x', 'vestibular_linear_sign': 1.0,
        'vestibular_linear_accel': 300.0, 'vestibular_onset_fraction': 0.58, 'vestibular_duration_fraction': 0.46,
    },
    'translation_x_neg_early_soft': {
        'disable_gravity': True, 'vestibular_motion': 'translation', 'vestibular_linear_axis': 'x', 'vestibular_linear_sign': -1.0,
        'vestibular_linear_accel': 240.0, 'vestibular_onset_fraction': 0.25, 'vestibular_duration_fraction': 0.50,
    },
    'translation_x_neg_mid_sharp': {
        'disable_gravity': True, 'vestibular_motion': 'translation', 'vestibular_linear_axis': 'x', 'vestibular_linear_sign': -1.0,
        'vestibular_linear_accel': 360.0, 'vestibular_onset_fraction': 0.44, 'vestibular_duration_fraction': 0.32,
    },
    'translation_x_neg_late_balanced': {
        'disable_gravity': True, 'vestibular_motion': 'translation', 'vestibular_linear_axis': 'x', 'vestibular_linear_sign': -1.0,
        'vestibular_linear_accel': 300.0, 'vestibular_onset_fraction': 0.58, 'vestibular_duration_fraction': 0.46,
    },
    'rotation_z_pos_early_soft': {
        'disable_gravity': True, 'vestibular_motion': 'rotation', 'vestibular_rotation_axis': 'z', 'vestibular_rotation_sign': 1.0,
        'vestibular_angular_accel': 2400.0, 'vestibular_onset_fraction': 0.25, 'vestibular_duration_fraction': 0.50,
    },
    'rotation_z_pos_mid_sharp': {
        'disable_gravity': True, 'vestibular_motion': 'rotation', 'vestibular_rotation_axis': 'z', 'vestibular_rotation_sign': 1.0,
        'vestibular_angular_accel': 3600.0, 'vestibular_onset_fraction': 0.44, 'vestibular_duration_fraction': 0.32,
    },
    'rotation_z_pos_late_balanced': {
        'disable_gravity': True, 'vestibular_motion': 'rotation', 'vestibular_rotation_axis': 'z', 'vestibular_rotation_sign': 1.0,
        'vestibular_angular_accel': 3000.0, 'vestibular_onset_fraction': 0.58, 'vestibular_duration_fraction': 0.46,
    },
}

def run_one(task: tuple[int, int, str, Path, bool]) -> tuple[int, int, str, str]:
    n, seed, case_name, outdir, force = task
    case_dir = outdir / f'N{n}' / f'seed_{seed}' / case_name
    case_dir.mkdir(parents=True, exist_ok=True)
    if (not force) and all((case_dir / r).exists() for r in REQUIRED):
        return (n, seed, case_name, 'cached')
    params = CASES[case_name]
    cfg = GravityConfig(
        num_cells=n,
        rng_seed=seed,
        t_end=0.12,
        dt=0.001,
        record_every=10,
        sensor_record_every=10,
        **params,
    )
    run_gravity(cfg, outdir=case_dir, save_outputs=True)
    return (n, seed, case_name, 'built')


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--outdir', type=Path, required=True)
    ap.add_argument('--num-cells', type=int, nargs='+', required=True)
    ap.add_argument('--seeds', type=int, nargs='+', required=True)
    ap.add_argument('--workers', type=int, default=min(6, os.cpu_count() or 4))
    ap.add_argument('--force', action='store_true')
    args = ap.parse_args()
    tasks = [(n, seed, case_name, args.outdir, args.force) for n in args.num_cells for seed in args.seeds for case_name in CASES]
    built = cached = 0
    errors: list[dict[str, Any]] = []
    with ProcessPoolExecutor(max_workers=args.workers) as ex:
        futs = [ex.submit(run_one, t) for t in tasks]
        for fut in as_completed(futs):
            try:
                _, _, _, status = fut.result()
                if status == 'built':
                    built += 1
                else:
                    cached += 1
            except Exception as e:
                errors.append({'error': repr(e)})
    required_missing = []
    for n in args.num_cells:
        for seed in args.seeds:
            for case_name in CASES:
                case_dir = args.outdir / f'N{n}' / f'seed_{seed}' / case_name
                missing = [r for r in REQUIRED if not (case_dir / r).exists()]
                if missing:
                    required_missing.append({'scale': n, 'seed': seed, 'case_name': case_name, 'missing': missing})
    print({'tasks': len(tasks), 'built': built, 'cached': cached, 'errors': errors, 'required_missing_count': len(required_missing), 'required_missing_examples': required_missing[:10]})

if __name__ == '__main__':
    main()
