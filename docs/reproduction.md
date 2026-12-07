# Reproduction

This page describes how to rerun every experiment and what each step writes.

## Environment

You need Python 3.11 or later.
The file `requirements.txt` pins the versions of numpy, scipy, matplotlib, pytest and pypdf.
The package under `src/` is not installed, because `tasks.py` puts it on the import path.

On Windows, in PowerShell:

```
py -3.11 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

On Linux:

```
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

The commands below are written as `python tasks.py ...`.
Use the interpreter of the environment, `.venv\Scripts\python` on Windows or `.venv/bin/python` on Linux.

## One command

```
python tasks.py all
```

This runs the unit tests, then every experiment in the order of the table below, then the checks.
It stops at the first step that fails.
The run on mixtures takes most of the time, several hours on a laptop with eight cores.
The experiments use up to eight worker processes.

```
python tasks.py all --quick
```

This runs a small configuration of every step in about ten minutes.
It writes to folders named `quick` inside `results/` and `figures/`, and it leaves the full results as they are.

## The steps

| Command | What it does | What it writes |
|---|---|---|
| `python tasks.py test` | runs the unit tests | nothing |
| `python tasks.py validate` | measures the weak and strong orders of every integrator on problems with known solutions | `results/validation/` |
| `python tasks.py gaussian` | computes the exact errors of every method on Gaussian targets, for every grid, width and budget, and the tables of observed orders | `results/order/dial_*.json`, `stopping_*.json`, `gaussian_orders.json`, `results/order/tables/` |
| `python tasks.py crosscheck` | compares the backward recursion with Monte Carlo sampling on two mixtures | `results/order/mixture_monte_carlo.json` |
| `python tasks.py grids` | computes time grids for a fixed budget, in closed form and by numerical optimization, and compares them with usual grids | `results/grids/` |
| `python tasks.py control` | compares step-size control with fixed grids at equal budgets | `results/grids/adaptive.json` |
| `python tasks.py mixtures` | computes the weak errors of every method on mixtures by the backward recursion | `results/order/mixtures_*.json`, `mixture_orders.json` |
| `python tasks.py findings` | collects the quoted numbers and the tables, and writes the findings of the README | `results/findings/`, `README.md` |
| `python tasks.py figures` | draws the figures from the result files | `figures/` |
| `python tasks.py manifest` | records the software versions and a hash of every JSON result file | `results/manifest.json` |
| `python tasks.py check` | checks the published files | nothing |

The command `python tasks.py tables` rebuilds the tables from the result files without rerunning an experiment.
[time-grids.md](time-grids.md) lists the files that the steps `grids` and `control` write.
The run on mixtures keeps the cases that its result files already hold and computes only the missing ones.
To recompute all of them, delete `results/order/mixtures_*.json` first.

## What is deterministic

The errors on Gaussian targets and the weak errors on mixtures are computed without sampling.
The parts that draw samples use fixed seeds.
A second run on the same machine with the same library versions gives the same result files, and `results/manifest.json` lets you compare them by hash.
On another platform or with other library versions the last digits of some numbers can differ.

## The checks

The command `python tasks.py check` reads every published file.
It fails when the findings in the README differ from `results/findings/order.json`.
It also checks the form of the text files and the metadata of the images and PDFs.

## The demo

```
python -m pip install -r demo/requirements.txt
streamlit run demo/app.py
```

The page that shows the cloud of samples computes everything while you use it.
The pages that compare the samplers and the time grids read `results/order/dial_vp_eta*.json` and `results/grids/grids_vp.json`.
They compute the error of your own run and of the closed-form grid while you use them.
