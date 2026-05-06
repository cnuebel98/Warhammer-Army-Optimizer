# Warhammer Army Optimizer

## Short Description
-----------------
This repository contains a Multi-Objective Evolutionary Algorithm (MOEA) implementation for optimizing Warhammer armies. The goal is to generate feasible solutions (armies) and optimize them across multiple objectives, producing Pareto-optimal sets.

## Project Structure
----------------
- `requirements.txt`: Python-Dependencies.
- `src/`: Code of Optimization-Engine und Helperfunctions.
  - `main.py`: Easy Entrypoint for Single Core Runs.
  - `main_multi_processing.py`: Entrypoint for Multi-Processing.
  - `MOEA.py`: Problem Class and Algorithm Configuration.
  - `Objective.py`, Objective Function Definitions and Synergy Matrix.
  - `Datasheets/`: Rawdata (e.g., `Tyranids.json`).

## Requirements
--------------
- Python 3.8+ (recommended: 3.10/3.11)
- Create a virtual environment and install the requirements

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Quick Start Guide
-------------------------
1. Configuration: Fill the JSON files in the folder `src/Datasheets` and add the game information for your faction from the game rules.
2. Single Core Run:

```bash
python src/main.py
```

3. Multi-Processing Run:

```bash
python src/main_multi_processing.py
```

4. Results: Resulting CSV-files are saved to the folder `new_results/`.

