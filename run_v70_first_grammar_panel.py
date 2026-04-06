from __future__ import annotations
import argparse, os, sys
from pathlib import Path
THIS_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = THIS_DIR
os.environ.setdefault('MPLCONFIGDIR', str(PROJECT_ROOT / '.mplconfig'))
SRC_DIR = PROJECT_ROOT / 'src'
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))
from cell_sphere_core.engine.main_loop import GravityConfig, run_gravity
REQUIRED = ['summary.json','interface_trace.json','interface_network_trace.json','interface_temporal_trace.json']

def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument('--outdir', type=str, default='/mnt/data/v70_n384_first_grammar_panel')
    p.add_argument('--num-cells', type=int, nargs='+', default=[384])
    p.add_argument('--seeds', type=int, nargs='+', default=[15,16,17,18,19,20,21,22])
    p.add_argument('--t-end', type=float, default=0.12)
    p.add_argument('--dt', type=float, default=0.001)
    p.add_argument('--record-every', type=int, default=10)
    p.add_argument('--sensor-record-every', type=int, default=10)
    return p.parse_args()

def build_cases():
    return {
        'baseline': {'disable_gravity': True},
        'translation_x_pos_early_sharp': {
            'disable_gravity': True, 'vestibular_motion': 'translation', 'vestibular_linear_axis': 'x', 'vestibular_linear_sign': 1.0,
            'vestibular_linear_accel': 380.0, 'vestibular_onset_fraction': 0.20, 'vestibular_duration_fraction': 0.22,
        },
        'translation_x_pos_mid_balanced': {
            'disable_gravity': True, 'vestibular_motion': 'translation', 'vestibular_linear_axis': 'x', 'vestibular_linear_sign': 1.0,
            'vestibular_linear_accel': 300.0, 'vestibular_onset_fraction': 0.42, 'vestibular_duration_fraction': 0.44,
        },
        'translation_x_pos_late_soft': {
            'disable_gravity': True, 'vestibular_motion': 'translation', 'vestibular_linear_axis': 'x', 'vestibular_linear_sign': 1.0,
            'vestibular_linear_accel': 220.0, 'vestibular_onset_fraction': 0.64, 'vestibular_duration_fraction': 0.52,
        },
        'translation_x_neg_early_sharp': {
            'disable_gravity': True, 'vestibular_motion': 'translation', 'vestibular_linear_axis': 'x', 'vestibular_linear_sign': -1.0,
            'vestibular_linear_accel': 380.0, 'vestibular_onset_fraction': 0.20, 'vestibular_duration_fraction': 0.22,
        },
        'translation_x_neg_mid_balanced': {
            'disable_gravity': True, 'vestibular_motion': 'translation', 'vestibular_linear_axis': 'x', 'vestibular_linear_sign': -1.0,
            'vestibular_linear_accel': 300.0, 'vestibular_onset_fraction': 0.42, 'vestibular_duration_fraction': 0.44,
        },
        'translation_x_neg_late_soft': {
            'disable_gravity': True, 'vestibular_motion': 'translation', 'vestibular_linear_axis': 'x', 'vestibular_linear_sign': -1.0,
            'vestibular_linear_accel': 220.0, 'vestibular_onset_fraction': 0.64, 'vestibular_duration_fraction': 0.52,
        },
        'rotation_z_pos_early_sharp': {
            'disable_gravity': True, 'vestibular_motion': 'rotation', 'vestibular_rotation_axis': 'z', 'vestibular_rotation_sign': 1.0,
            'vestibular_angular_accel': 3800.0, 'vestibular_onset_fraction': 0.20, 'vestibular_duration_fraction': 0.22,
        },
        'rotation_z_pos_mid_balanced': {
            'disable_gravity': True, 'vestibular_motion': 'rotation', 'vestibular_rotation_axis': 'z', 'vestibular_rotation_sign': 1.0,
            'vestibular_angular_accel': 3000.0, 'vestibular_onset_fraction': 0.42, 'vestibular_duration_fraction': 0.44,
        },
        'rotation_z_pos_late_soft': {
            'disable_gravity': True, 'vestibular_motion': 'rotation', 'vestibular_rotation_axis': 'z', 'vestibular_rotation_sign': 1.0,
            'vestibular_angular_accel': 2200.0, 'vestibular_onset_fraction': 0.64, 'vestibular_duration_fraction': 0.52,
        },
    }

def main():
    args = parse_args()
    outdir = Path(args.outdir)
    cases = build_cases()
    for n in args.num_cells:
        for seed in args.seeds:
            seed_dir = outdir / f'N{n}' / f'seed_{seed}'
            seed_dir.mkdir(parents=True, exist_ok=True)
            for case_name, params in cases.items():
                case_dir = seed_dir / case_name
                if case_dir.exists() and all((case_dir / r).exists() for r in REQUIRED):
                    print(f'[skip] {n} seed {seed} {case_name}')
                    continue
                case_dir.mkdir(parents=True, exist_ok=True)
                print(f'[run] {n} seed {seed} {case_name}', flush=True)
                cfg = GravityConfig(num_cells=n, rng_seed=seed, t_end=args.t_end, dt=args.dt, record_every=args.record_every, sensor_record_every=args.sensor_record_every, **params)
                run_gravity(cfg, outdir=case_dir, save_outputs=True)
                print(f'[done] {n} seed {seed} {case_name}', flush=True)
if __name__ == '__main__':
    main()
