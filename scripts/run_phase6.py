"""Run the staged Phase 6 training-only search and final evaluation."""

from __future__ import annotations

import argparse

from vanguard.models.phase6_reporting import generate_phase6_figures, write_phase6_report
from vanguard.models.phase6_workflow import run_phase6_workflow


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw-trials", type=int, default=30)
    parser.add_argument("--temporal-trials", type=int, default=5)
    args = parser.parse_args()
    result = run_phase6_workflow(
        raw_trials_per_model=args.raw_trials,
        temporal_trials_per_model=args.temporal_trials,
    )
    figures = generate_phase6_figures(result)
    report = write_phase6_report(result, figures)
    print(f"Report: {report}")
    print(f"Experiments: {len(result['experiment_results'])}")
    print(f"Figures: {len(figures)}")


if __name__ == "__main__":
    main()
