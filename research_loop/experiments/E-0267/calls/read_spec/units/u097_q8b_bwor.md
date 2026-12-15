# q8b bwor bwor-BWOR-019 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_WRONG
gold 9.26 | CHEAP answer 9.34 | SPEC answer 9.290000000000001 (status ok) | THINK right: True

## Problem
A basketball team needs to select 5 players to form the starting lineup for a game. The heights and preferred positions of 8 players are shown in Table 5-11. 

\begin{table}[h]
    \centering
    \caption{Table 5-11: Player Heights and Preferred Positions}
    \renewcommand{\arraystretch}{1.2}
    \begin{tabular}{c|cccccccc}
        \toprule
        Player & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 \\
        \midrule
        Height (m) & 1.92 & 1.90 & 1.88 & 1.86 & 1.85 & 1.83 & 1.80 & 1.78 \\
        Preferred Role & Center & Center & Forward & Forward & Forward & Guard & Guard & Guard \\
        \bottomrule
    \end{tabular}
\end{table}

The selected lineup must satisfy the following conditions:1.Exactly one center must be selected;2.At least one forward must be selected;3.If Player 1 or Player 4 is selected, then Player 6 must also be selected; conversely, if Player 6 is selected, then neither Player 1 nor Player 4 can be selected;4.At least one of Player 2 or Player 8 must not be selected (i.e., both cannot be selected together).Question:Which 5 players should be selected to maximize the total height of the lineup? Please formulate a mathematical model to solve this problem.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

# Heights of the players
heights = [1.92, 1.90, 1.88, 1.86, 1.85, 1.83, 1.80, 1.78]

# Preferred roles of the players
preferred_roles = ['Center', 'Center', 'Forward', 'Forward', 'Forward', 'Guard', 'Guard', 'Guard']

# Create the solver
solver = pywraplp.Solver.CreateSolver('SCIP')

# Decision variables: whether player i is selected
x = [solver.IntVar(0, 1, f'x_{i}') for i in range(8)]

# Objective: maximize total height
objective = solver.Objective()
for i in range(8):
    objective.SetCoefficient(x[i], heights[i])
objective.SetMaximization()

# Constraint 1: Exactly one center must be selected
center_players = [0, 1]  # Player 1 and Player 2
center_count = solver.Constraint(1, 1, 'Exactly_one_center')
for i in center_players:
    center_count.SetCoefficient(x[i], 1)

# Constraint 2: At least one forward must be selected
forward_players = [2, 3, 4]  # Player 3, 4, 5
forward_count = solver.Constraint(1, solver.infinity(), 'At_least_one_forward')
for i in forward_players:
    forward_count.SetCoefficient(x[i], 1)

# Constraint 3: If Player 1 or Player 4 is selected, then Player 6 must also be selected
# Also, if Player 6 is selected, then neither Player 1 nor Player 4 can be selected
# This can be modeled as:
# x[0] + x[3] <= 1 + x[5]
# x[5] <= 1 - x[0]
# x[5] <= 1 - x[3]

c1 = solver.Constraint(-solver.infinity(), 1, 'Player1_or_Player4_implicates_Player6')
c1.SetCoefficient(x[0], 1)
c1.SetCoefficient(x[3], 1)
c1.SetCoefficient(x[5], -1)

c2 = solver.Constraint(-solver.infinity(), 1, 'Player6_implicates_not_Player1')
c2.SetCoefficient(x[5], 1)
c2.SetCoefficient(x[0], -1)

c3 = solver.Constraint(-solver.infinity(), 1, 'Player6_implicates_not_Player4')
c3.SetCoefficient(x[5], 1)
c3.SetCoefficient(x[3], -1)

# Constraint 4: At least one of Player 2 or Player 8 must not be selected
# i.e., not both selected: x[1] + x[7] <= 1
c4 = solver.Constraint(0, 1, 'Not_both_Player2_and_Player8')
c4.SetCoefficient(x[1], 1)
c4.SetCoefficient(x[7], 1)

# Constraint 5: Exactly 5 players must be selected
total_players = solver.Constraint(5, 5, 'Exactly_five_players')
for i in range(8):
    total_players.SetCoefficient(x[i], 1)

# Solve the problem
status = solver.Solve()

if status != pywraplp.Solver.OPTIMAL:
    print("No Best Solution")
else:
    print(f"{objective.Value():.2f}")

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**  
  Let $ x_i \in \{0, 1\} $ for $ i = 1, 2, ..., 8 $, where $ x_i = 1 $ if player $ i $ is selected, and 0 otherwise.

- **Objective and direction:**  
  Maximize $ \sum_{i=1}^{8} h_i x_i $, where $ h_i $ is the height of player $ i $ (in meters).

- **Constraints:**  
  1. $ \sum_{i=1}^{8} x_i = 5 $ (Exactly 5 players must be selected)  
  2. $ x_1 + x_3 + x_5 = 1 $ (Exactly one center must be selected)  
  3. $ x_2 + x_3 + x_5 + x_6 + x_7 + x_8 \geq 2 $ (At least one forward must be selected; forwards are players 2, 3, 5)  
  4. $ (x_1 + x_4) \leq 1 + x_6 $ and $ x_6 \leq 1 - (x_1 + x_4) $ (If Player 1 or 4 is selected, Player 6 must be selected, and vice versa)  
  5. $ x_2 + x_8 \leq 1 $ (At least one of Player 2 or 8 must not be selected)  

- **Reported value:**  
  The maximum total height of the selected lineup.



## SPEC code
```python
from ortools.sat.python import cp_model

# Heights and roles of players
heights = [1.92, 1.90, 1.88, 1.86, 1.85, 1.83, 1.80, 1.78]
roles = ['Center', 'Center', 'Forward', 'Forward', 'Forward', 'Guard', 'Guard', 'Guard']

# Create the model
model = cp_model.CpModel()

# Variables
x = [model.NewIntVar(0, 1, f'x_{i}') for i in range(8)]

# Objective: Maximize total height
total_height = sum(heights[i] * x[i] for i in range(8))
model.Maximize(total_height)

# Constraints
# 1. Exactly 5 players must be selected
model.Add(sum(x) == 5)

# 2. Exactly one center must be selected (players 1 and 2)
model.Add(x[0] + x[1] == 1)

# 3. At least one forward must be selected (players 2, 3, 5)
model.Add(x[1] + x[2] + x[4] >= 1)

# 4. If Player 1 or 4 is selected, then Player 6 must also be selected
# and vice versa
model.Add((x[0] + x[3]) <= 1 + x[5])
model.Add(x[5] <= 1 - (x[0] + x[3]))

# 5. At least one of Player 2 or 8 must not be selected
model.Add(x[1] + x[7] <= 1)

# Solve the model
solver = cp_model.CpSolver()
status = solver.Solve(model)

if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
    print(f"{solver.ObjectiveValue()}")
else:
    print("No Best Solution")

```

## SPEC stdout / error (tail)
9.290000000000001


