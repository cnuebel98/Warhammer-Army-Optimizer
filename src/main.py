import itertools
import os

from pymoo.optimize import minimize

from MOEA import Problem, get_algorithm, get_fixed_ty_benchmark
from Callback import MyCallback
import Units

# CONFIG
results_dir = "new_results"
os.makedirs(results_dir, exist_ok=True)

seeds = [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30]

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

# RUN SINGLE EXPERIMENT

def run_experiment(config, seed, n_eval = 50000):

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

# Run all Experiments
def run_all_experiments():

    combinations = list(itertools.product(
        algorithms,
        pop_sizes,
        crossover_probs,
        mutation_probs
    ))

    total = len(combinations) * len(seeds)
    counter = 0

    for (alg, pop, cx, mut) in combinations:

        config = {
            "algorithm": alg,
            "pop_size": pop,
            "crossover_prob": cx,
            "mutation_prob": mut
        }

        for seed in seeds:
            counter += 1
            print(f"[{counter}/{total}] Running {config} seed={seed}")
            run_experiment(config, seed)

if __name__ == "__main__":
    run_all_experiments()
