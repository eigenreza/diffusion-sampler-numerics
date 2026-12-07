"""Command-line entry point for tests, experiments and checks.

Run `python tasks.py <command>`. Every table and figure of the project is
produced by a command in this file from the code under `src/`.
"""

from __future__ import annotations

import argparse
import runpy
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT))


def command_check(_: argparse.Namespace) -> int:
    """Check the published tree: typography, dates, paths, metadata, prose length."""
    from tools.hygiene import run_checks

    findings = run_checks(ROOT)
    extra = ROOT / "_admin" / "checks.py"
    if extra.exists():
        findings.extend(runpy.run_path(str(extra))["run"](ROOT))
    failures = [f for f in findings if f.level == "fail"]
    warnings = [f for f in findings if f.level == "warn"]
    for finding in failures + warnings:
        print(finding.format())
    print(f"check: {len(failures)} failure(s), {len(warnings)} warning(s)")
    return 1 if failures else 0


def command_test(args: argparse.Namespace) -> int:
    """Run the unit tests."""
    return subprocess.call([sys.executable, "-m", "pytest", *args.pytest_args], cwd=ROOT)


def command_validate(args: argparse.Namespace) -> int:
    """Measure the strong and weak orders of every integrator on problems with known solutions."""
    from sampler_numerics.experiments import validation

    return validation.main(ROOT, quick=args.quick)


def command_gaussian(args: argparse.Namespace) -> int:
    """Exact errors of every method on Gaussian targets of shrinking width, and the tables of observed orders."""
    from sampler_numerics.experiments import gaussian_dial, gaussian_dial_tables

    return gaussian_dial.main(ROOT, quick=args.quick) or gaussian_dial_tables.main(ROOT, quick=args.quick)


def command_mixtures(args: argparse.Namespace) -> int:
    """Weak errors of every method on one-dimensional mixtures, by the backward recursion."""
    from sampler_numerics.experiments import mixture_dial

    return mixture_dial.main(ROOT, quick=args.quick, reduced=getattr(args, "reduced", False))


def command_crosscheck(args: argparse.Namespace) -> int:
    """Compare the backward recursion with Monte Carlo sampling on two mixtures."""
    from sampler_numerics.experiments import mixture_monte_carlo

    return mixture_monte_carlo.main(ROOT, quick=args.quick)


def command_grids(args: argparse.Namespace) -> int:
    """Grids for a fixed number of score evaluations: closed forms, numerical optima and usual schedules."""
    from sampler_numerics.experiments import grid_exact, grid_mixtures, grid_optimisation, grid_scale, grid_tables

    return (
        grid_optimisation.main(ROOT, quick=args.quick)
        or grid_scale.main(ROOT, quick=args.quick)
        or grid_exact.main(ROOT, quick=args.quick)
        or grid_tables.main(ROOT, quick=args.quick)
        or grid_mixtures.main(ROOT, quick=args.quick)
    )


def command_control(args: argparse.Namespace) -> int:
    """Step-size control against fixed grids at equal numbers of score evaluations."""
    from sampler_numerics.experiments import adaptive_grids

    return adaptive_grids.main(ROOT, quick=args.quick)


def command_tables(args: argparse.Namespace) -> int:
    """Rebuild every table from the result files."""
    from sampler_numerics.experiments import adaptive_grids, gaussian_dial_tables, grid_tables, mixture_dial

    return (
        gaussian_dial_tables.main(ROOT, quick=args.quick)
        or mixture_dial.tables(ROOT, quick=args.quick)
        or grid_tables.main(ROOT, quick=args.quick)
        or adaptive_grids.tables(ROOT, quick=args.quick)
    )


def command_findings(args: argparse.Namespace) -> int:
    """Collect the tables and the numbers quoted in the papers and the README from the result files."""
    from sampler_numerics.experiments import findings

    return findings.main(ROOT, quick=args.quick)


def command_figures(args: argparse.Namespace) -> int:
    """Draw the figures from the result files."""
    from sampler_numerics.experiments import figures

    return figures.main(ROOT, quick=args.quick)


def command_manifest(_: argparse.Namespace) -> int:
    """Record the software versions and the hash of every result file."""
    from sampler_numerics.reporting import write_manifest

    write_manifest(ROOT / "results")
    return 0


# The run on mixtures takes most of the time, so it comes after the short experiments.
EXPERIMENTS = (command_validate, command_gaussian, command_crosscheck, command_grids, command_control, command_mixtures, command_findings, command_figures, command_manifest)


def command_all(args: argparse.Namespace) -> int:
    """Run the tests, then every experiment, then the checks."""
    for step in (command_test, *EXPERIMENTS, command_check):
        code = step(args)
        if code != 0:
            return code
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)

    commands.add_parser("check", help=command_check.__doc__).set_defaults(run=command_check)

    test = commands.add_parser("test", help=command_test.__doc__)
    test.add_argument("pytest_args", nargs="*", default=[])
    test.set_defaults(run=command_test)

    for name, command in (
        ("validate", command_validate),
        ("gaussian", command_gaussian),
        ("mixtures", command_mixtures),
        ("crosscheck", command_crosscheck),
        ("grids", command_grids),
        ("control", command_control),
        ("tables", command_tables),
        ("findings", command_findings),
        ("figures", command_figures),
    ):
        sub = commands.add_parser(name, help=command.__doc__)
        sub.add_argument("--quick", action="store_true", help="a small configuration, written to a separate folder")
        if name == "mixtures":
            sub.add_argument("--reduced", action="store_true", help="four widths and three grid families only")
        sub.set_defaults(run=command)

    commands.add_parser("manifest", help=command_manifest.__doc__).set_defaults(run=command_manifest)

    everything = commands.add_parser("all", help=command_all.__doc__)
    everything.add_argument("--quick", action="store_true", help="a small configuration, written to a separate folder")
    everything.set_defaults(run=command_all, pytest_args=[], reduced=False)

    args = parser.parse_args()
    return args.run(args)


if __name__ == "__main__":
    raise SystemExit(main())
