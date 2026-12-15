# q4b mamo mamo_complex-171 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 461962.0 | CHEAP answer 461872.0 | SPEC answer None (status ok) | THINK right: False

## Problem
In the bustling world of retail, SupplyChain Solutions is faced with a critical challenge of efficiently supplying seven diverse retail stores. To achieve this goal, the company is considering opening up to six potential distribution centers, each with its unique operating costs and capacities. However, the logistical conundrum doesn't end there, as transporting goods from these centers to the stores incurs varying costs. The ultimate aim for SupplyChain Solutions is to ensure that each retail store's demand is met, while simultaneously minimizing the total operational and transportation expenses. Let's delve into the specifics of this optimization problem.

Given Data:
- Number of Potential Distribution Centers: 6
- Number of Retail Stores to be Supplied: 7

Opening Costs for Each Distribution Center (in dollars):
- Center 1: $151,000
- Center 2: $192,000
- Center 3: $114,000
- Center 4: $171,000
- Center 5: $160,000
- Center 6: $120,000

Transportation Cost Per Unit from Each Distribution Center to Retail Stores (in dollars):
- From Center 1: $2 to Store 1, $3 to Store 2, $3 to Store 3, $3 to Store 4, $5 to Store 5, $4 to Store 6, $3 to Store 7
- From Center 2: $5 to Store 1, $2 to Store 2, $4 to Store 3, $2 to Store 4, $4 to Store 5, $5 to Store 6, $1 to Store 7
- From Center 3: $4 to Store 1, $2 to Store 2, $5 to Store 3, $4 to Store 4, $1 to Store 5, $1 to Store 6, $3 to Store 7
- From Center 4: $3 to Store 1, $2 to Store 2, $4 to Store 3, $4 to Store 4, $3 to Store 5, $4 to Store 6, $4 to Store 7
- From Center 5: $1 to Store 1, $3 to Store 2, $5 to Store 3, $3 to Store 4, $5 to Store 5, $1 to Store 6, $2 to Store 7
- From Center 6: $4 to Store 1, $1 to Store 2, $4 to Store 3, $2 to Store 4, $2 to Store 5, $1 to Store 6, $2 to Store 7

Demand of Each Retail Store (in units):
- Store 1: 964 units
- Store 2: 739 units
- Store 3: 491 units
- Store 4: 766 units
- Store 5: 854 units
- Store 6: 827 units
- Store 7: 908 units

Supply Capacity of Each Distribution Center (in units):
- Center 1: 1575 units
- Center 2: 834 units
- Center 3: 1005 units
- Center 4: 1904 units
- Center 5: 1825 units
- Center 6: 1821 units

The puzzle that SupplyChain Solutions needs to solve involves choosing which distribution centers to open and determining the most cost-efficient way to supply each retail store from these centers. The goal is to cover the demand at each store without exceeding the supply capacity of the chosen distribution centers, all while keeping an eye on minimizing the sum of opening and transportation costs.

Question:
What is the optimal total cost for SupplyChain Solutions to open the necessary distribution centers and transport goods to meet all seven retail stores' demands? This cost should include both the opening costs of the distribution centers and the transportation costs of supplying the stores.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Define the problem
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Number of distribution centers and retail stores
    num_centers = 6
    num_stores = 7

    # Opening costs for each distribution center
    opening_costs = [151000, 192000, 114000, 171000, 160000, 120000]

    # Transportation costs per unit from each center to each store
    transport_costs = [
        [2, 3, 3, 3, 5, 4, 3],  # Center 1
        [5, 2, 4, 2, 4, 5, 1],  # Center 2
        [4, 2, 5, 4, 1, 1, 3],  # Center 3
        [3, 2, 4, 4, 3, 4, 4],  # Center 4
        [1, 3, 5, 3, 5, 1, 2],  # Center 5
        [4, 1, 4, 2, 2, 1, 2]   # Center 6
    ]

    # Demand of each retail store
    demands = [964, 739, 491, 766, 854, 827, 908]

    # Supply capacity of each distribution center
    supplies = [1575, 834, 1005, 1904, 1825, 1821]

    # Create variables
    # x[i] is 1 if center i is opened, 0 otherwise
    x = [solver.NumVar(0, 1, f"x_{i}") for i in range(num_centers)]

    # y[i][j] is the amount shipped from center i to store j
    y = [[solver.NumVar(0, solver.infinity(), f"y_{i}_{j}") for j in range(num_stores)] for i in range(num_centers)]

    # Objective function: minimize total cost (opening + transportation)
    objective = solver.Objective()
    for i in range(num_centers):
        objective.SetCoefficient(x[i], opening_costs[i])
    for i in range(num_centers):
        for j in range(num_stores):
            objective.SetCoefficient(y[i][j], transport_costs[i][j])
    objective.SetMinimization()

    # Constraints: supply from centers cannot exceed their capacity
    for i in range(num_centers):
        solver.Add(sum(y[i][j] for j in range(num_stores)) <= supplies[i] * x[i])

    # Constraints: demand of each store is met
    for j in range(num_stores):
        solver.Add(sum(y[i][j] for i in range(num_centers)) == demands[j])

    # Solve the problem
    result = solver.Solve()

    if result == solver.OPTIMAL:
        # Calculate total cost
        total_cost = 0
        for i in range(num_centers):
            total_cost += x[i].solution_value() * opening_costs[i]
        for i in range(num_centers):
            for j in range(num_stores):
                total_cost += y[i][j].solution_value() * transport_costs[i][j]
        print(int(total_cost))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
**Formulation:**

**Variables and domains:**
- $ x_i $: Binary variable indicating whether to open distribution center $ i $ (1 if opened, 0 otherwise), for $ i = 1, 2, ..., 6 $.
- $ y_{ij} $: Non-negative variable representing the amount of goods shipped from distribution center $ i $ to retail store $ j $, for $ i = 1, 2, ..., 6 $, $ j = 1, 2, ..., 7 $.

**Objective and direction:**
- Minimize total cost:  
  $ \text{Minimize} \quad \sum_{i=1}^{6} \text{OpeningCost}_i x_i + \sum_{i=1}^{6} \sum_{j=1}^{7} \text{TransportCost}_{ij} y_{ij} $

**Constraints:**
- **Supply constraints:**  
  $ \sum_{i=1}^{6} y_{ij} = \text{Demand}_j $ for each retail store $ j = 1, 2, ..., 7 $

- **Demand constraints:**  
  $ \sum_{j=1}^{7} y_{ij} \leq \text{Capacity}_i x_i $ for each distribution center $ i = 1, 2, ..., 6 $

- **Non-negativity and integrality constraints:**  
  $ x_i \in \{0, 1\} $ for all $ i $, and $ y_{ij} \geq 0 $ for all $ i, j $

**Reported value:**
- Optimal total cost (in dollars) to open distribution centers and transport goods to meet all seven retail stores' demands.



## SPEC code
```python
from ortools.linear_solver import pywraplp

# Data
opening_costs = [151000, 192000, 114000, 171000, 160000, 120000]
transport_costs = [
    [2, 3, 3, 3, 5, 4, 3],  # Center 1
    [5, 2, 4, 2, 4, 5, 1],  # Center 2
    [4, 2, 5, 4, 1, 1, 3],  # Center 3
    [3, 2, 4, 4, 3, 4, 4],  # Center 4
    [1, 3, 5, 3, 5, 1, 2],  # Center 5
    [4, 1, 4, 2, 2, 1, 2]   # Center 6
]
demand = [964, 739, 491, 766, 854, 827, 908]
capacity = [1575, 834, 1005, 1904, 1825, 1821]

# Create solver
solver = pywraplp.Solver.CreateSolver('SCIP')

# Variables
num_centers = len(opening_costs)
num_stores = len(demand)

x = [solver.BoolVar(f'x_{i+1}') for i in range(num_centers)]
y = [[solver.NumVar(0, solver.infinity(), f'y_{i+1}_{j+1}') for j in range(num_stores)] for i in range(num_centers)]

# Objective
objective = solver.Objective()
for i in range(num_centers):
    objective.SetCoefficient(x[i], opening_costs[i])
for i in range(num_centers):
    for j in range(num_stores):
        objective.SetCoefficient(y[i][j], transport_costs[i][j])
objective.SetMinimization()

# Supply constraints
for j in range(num_stores):
    solver.Add(sum(y[i][j] for i in range(num_centers)) == demand[j])

# Demand constraints
for i in range(num_centers):
    solver.Add(sum(y[i][j] for j in range(num_stores)) <= capacity[i] * x[i])

# Solve
status = solver.Solve()

# Check solution
if status == solver.OPTIMAL:
    print(f"Optimal total cost: ${objective.Value():.2f}")
else:
    print("No Best Solution")

```

## SPEC stdout / error (tail)
Optimal total cost: $461962.00


