# AI Lab

Fourteen standalone Python 3 programs organized by lab week. The programs use
the Python standard library and include runnable examples. Each week's
`screenshots/` folder contains PNGs of the source and captured console output.

| Week | Programs |
| --- | --- |
| 1 | [Simple vacuum cleaner agent](week_01/simple_vacuum_cleaner_agent.py) |
| 2 | [Model-based vacuum cleaner agent](week_02/model_based_vacuum_cleaner_agent.py), [8-puzzle using BFS and DFS](week_02/eight_puzzle_bfs_dfs.py) |
| 3 | [8-puzzle using IDDFS](week_03/eight_puzzle_iddfs.py) |
| 4 | [4 queens using hill climbing](week_04/four_queens_hill_climbing.py), [8 queens using simulated annealing](week_04/eight_queens_simulated_annealing.py), [8-puzzle using A*](week_04/eight_puzzle_a_star.py) |
| 5 | [First-order logic to CNF](week_05/first_order_logic_to_cnf.py), [First-order forward reasoning](week_05/fol_forward_reasoning.py) |
| 6 | [Alpha-beta pruning](week_06/alpha_beta_pruning.py), [First-order logic unification](week_06/first_order_logic_unification.py), [Propositional entailment](week_06/propositional_entailment.py), [Propositional resolution](week_06/propositional_resolution.py), [Tic-tac-toe](week_06/tic_tac_toe.py) |

Run commands from the repository root.

```shell
python week_02/eight_puzzle_bfs_dfs.py
python week_06/tic_tac_toe.py
python week_06/tic_tac_toe.py --demo
```

The puzzle programs use 0 for the blank. The queens programs use fixed random
seeds so the examples can be reproduced. The logic programs define their sample
formulas and knowledge bases directly in Python. The CNF output is Skolemized
and equisatisfiable with the input sentence.
