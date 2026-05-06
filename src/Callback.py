import pandas as pd
import os
from pymoo.core.callback import Callback

class MyCallback(Callback):
    
    def __init__(self, result_dirs):
        super().__init__()
        self.data = []
        self.result_dirs = result_dirs 
        
        os.makedirs(self.result_dirs, exist_ok=True)
        
    def notify(self, algorithm):
        gen = algorithm.n_gen
        opt = algorithm.opt.get("X")
        obj = algorithm.opt.get("F")
        
        for i in range(len(opt)):
            self.data.append({
                "generation": int(gen),
                "opt": [int(x) for x in opt[i]],
                "obj": [float(x) for x in obj[i]]
            })
            
    def save_results(self, config):
        if not self.data:
            raise ValueError("No data in callback: self.data")
        
        algorithm = config[0]["algorithm"]
        pop_size = config[0]["pop_size"]
        crossover_prob = config[0]["crossover_prob"]
        mutation_prob = config[0]["mutation_prob"]
        seed = config[1]
        n_eval = config[2]
        
        filename = f"results_{algorithm}_{pop_size}_{crossover_prob}_{mutation_prob}_{seed}_{n_eval}.csv"
        filepath = os.path.join(self.result_dirs, filename)
        
        df = pd.DataFrame(self.data)
        
        df.to_csv(filepath, index=False)