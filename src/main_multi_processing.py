import itertools
import os

from multiprocessing import Pool, cpu_count
from pymoo.optimize import minimize

from MOEA import Problem, get_algorithm, get_fixed_ty_benchmark
from Callback import MyCallback
import Units

# CONFIG
results_dir = "new_results"
os.makedirs(results_dir, exist_ok=True)

seeds = list(range(31))

pop_sizes = [50, 100, 150]
crossover_probs = [0.5, 0.75, 1]
mutation_probs = [0.3, 0.5, 0.7]

algorithms = [
    "nsga_2_mutation_nocx",
    "nsga_2_nomut_2pcx",
    "nsga_2_mutation_nocx_repair",
    "nsga_2_nomut_2pcx_repair",
    "nsga_2_mutation_2pcx",
    "nsga_2_mutation_2pcx_repair",
]

# to skip unnecessary parameter combinations:
def get_param_grid(algorithm):
    
    if "nocx" in algorithm:
        cx_vals = [0.0]
    else:
        cx_vals = crossover_probs

    if "nomut" in algorithm:
        mut_vals = [0.0]
    else:
        mut_vals = mutation_probs
    
    return list(itertools.product(pop_sizes, cx_vals, mut_vals))


# RUN SINGLE EXPERIMENT
def run_experiment(config, seed, n_eval=50000):

    TY = Units.Tyranids("Datasheets/Tyranids.json")
    benchmark = get_fixed_ty_benchmark(TY)

    problem = Problem(TY, benchmark, TY)

    callback = MyCallback(result_dirs=results_dir)

    algorithm = get_algorithm(
        problem,
        mode=config["algorithm"],
        pop_size=config["pop_size"],
        cx_prob=config["crossover_prob"],
        mut_prob=config["mutation_prob"]
    )

    minimize(
        problem,
        algorithm,
        ("n_eval", n_eval),
        seed=seed,
        verbose=True,
        callback=callback
    )

    callback.save_results(config=(config, seed, n_eval))


# TASK WRAPPER (for multiprocessing)
def run_task(args):
    config, seed = args
    run_experiment(config, seed)


# RUN ALL EXPERIMENTS (PARALLEL)
def run_all_experiments():

    tasks = []

    for alg in algorithms:
        param_grid = get_param_grid(alg)

        for (pop, cx, mut) in param_grid:
            config = {
                "algorithm": alg,
                "pop_size": pop,
                "crossover_prob": cx,
                "mutation_prob": mut
            }

            for seed in seeds:
                tasks.append((config, seed))

    total = len(tasks)
    print(f"Total experiments: {total}")

    n_workers = max(1, cpu_count() - 1)
    print(f"Using {n_workers} parallel workers")

    with Pool(n_workers) as pool:
        pool.map(run_task, tasks)


if __name__ == "__main__":
    run_all_experiments()