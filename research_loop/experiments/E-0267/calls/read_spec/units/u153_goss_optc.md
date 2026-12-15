# goss optc optc-22 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 13033.0 | CHEAP answer NBS | SPEC answer NBS (status ok) | THINK right: False

## Problem
Imagine you are managing a supply chain network for a company that operates across six key locations (nodes). Each location has specific supply and demand requirements, and your goal is to optimize the flow of goods between these locations while minimizing the total cost, which includes both fixed costs for establishing connections and variable costs for shipping goods.

#### Supply and Demand:
- **Location 0** has a demand of 116 units.
- **Location 1** has a demand of 134 units.
- **Location 2** has no net supply or demand (balance is 0).
- **Location 3** has a demand of 141 units.
- **Location 4** has a demand of 8 units.
- **Location 5** has a demand of 101 units.

#### Costs and Capacities:
To establish a connection between any two locations, there is a fixed cost. Additionally, shipping goods between locations incurs a variable cost per unit. Each connection also has a maximum capacity, limiting the amount of goods that can be shipped.

Here are the specific costs and capacities for each possible connection:

- **Fixed Costs (for establishing connections):**
  - From Location 0: To Location 1 costs 1972, to Location 2 costs 2030, to Location 3 costs 2048, to Location 4 costs 1951, to Location 5 costs 2043.
  - From Location 1: To Location 0 costs 1993, to Location 2 costs 2029, to Location 3 costs 1975, to Location 4 costs 1967, to Location 5 costs 2026.
  - From Location 2: To Location 0 costs 2042, to Location 1 costs 1973, to Location 3 costs 2001, to Location 4 costs 2034, to Location 5 costs 2035.
  - From Location 3: To Location 0 costs 2007, to Location 1 costs 1968, to Location 2 costs 2004, to Location 4 costs 1996, to Location 5 costs 1969.
  - From Location 4: To Location 0 costs 1973, to Location 1 costs 1955, to Location 2 costs 2038, to Location 3 costs 1953, to Location 5 costs 2000.
  - From Location 5: To Location 0 costs 1999, to Location 1 costs 2031, to Location 2 costs 2011, to Location 3 costs 1965, to Location 4 costs 1984.

- **Variable Costs (per unit shipped):**
  - From Location 0: To Location 1 costs 21, to Location 2 costs 19, to Location 3 costs 20, to Location 4 costs 21, to Location 5 costs 21.
  - From Location 1: To Location 0 costs 21, to Location 2 costs 19, to Location 3 costs 21, to Location 4 costs 19, to Location 5 costs 20.
  - From Location 2: To Location 0 costs 20, to Location 1 costs 20, to Location 3 costs 21, to Location 4 costs 21, to Location 5 costs 20.
  - From Location 3: To Location 0 costs 19, to Location 1 costs 19, to Location 2 costs 20, to Location 4 costs 19, to Location 5 costs 20.
  - From Location 4: To Location 0 costs 20, to Location 1 costs 19, to Location 2 costs 20, to Location 3 costs 20, to Location 5 costs 19.
  - From Location 5: To Location 0 costs 21, to Location 1 costs 20, to Location 2 costs 20, to Location 3 costs 19, to Location 4 costs 21.

- **Maximum Capacities (units that can be shipped):**
  - From Location 0: To Location 1 can handle up to 137 units, to Location 2 up to 154 units, to Location 3 up to 189 units, to Location 4 up to 188 units, to Location 5 up to 247 units.
  - From Location 1: To Location 0 up to 163 units, to Location 2 up to 197 units, to Location 3 up to 242 units, to Location 4 up to 191 units, to Location 5 up to 135 units.
  - From Location 2: To Location 0 up to 226 units, to Location 1 up to 155 units, to Location 3 up to 182 units, to Location 4 up to 189 units, to Location 5 up to 160 units.
  - From Location 3: To Location 0 up to 179 units, to Location 1 up to 232 units, to Location 2 up to 210 units, to Location 4 up to 146 units, to Location 5 up to 241 units.
  - From Location 4: To Location 0 up to 238 units, to Location 1 up to 164 units, to Location 2 up to 238 units, to Location 3 up to 218 units, to Location 5 up to 195 units.
  - From Location 5: To Location 0 up to 237 units, to Location 1 up to 191 units, to Location 2 up to 165 units, to Location 3 up to 133 units, to Location 4 up to 191 units.

#### Objective:
Your task is to determine which connections to establish and how much to ship between locations to meet all demand requirements while minimizing the total cost. The total cost includes both the fixed costs of establishing connections and the variable costs of shipping goods.

#### Constraints:
1. **Capacity Constraints:** The amount of goods shipped between any two locations cannot exceed the maximum capacity of that connection.
2. **Flow Balance:** The total amount of goods entering a location minus the total amount leaving must equal the net supply or demand at that location.
3. **Binary Decisions:** For each connection, you must decide whether to establish it (yes or no), which incurs the fixed cost.

By carefully analyzing these factors, you aim to find the most cost-effective way to manage the supply chain network, ensuring all locations receive the goods they need without exceeding capacity limits or incurring unnecessary costs.

## CHEAP code
```python
import sys
from ortools.linear_solver import pywraplp

def main():
    # Node data
    n = 6
    # Demands (positive means demand, negative means supply)
    # As given, all are positive, so the problem is infeasible.
    demand = [116, 134, 0, 141, 8, 101]

    # Fixed costs, variable costs, capacities
    fixed = [
        [0, 1972, 2030, 2048, 1951, 2043],
        [1993, 0, 2029, 1975, 1967, 2026],
        [2042, 1973, 0, 2001, 2034, 2035],
        [2007, 1968, 2004, 0, 1996, 1969],
        [1973, 1955, 2038, 1953, 0, 2000],
        [1999, 2031, 2011, 1965, 1984, 0]
    ]

    var_cost = [
        [0, 21, 19, 20, 21, 21],
        [21, 0, 19, 21, 19, 20],
        [20, 20, 0, 21, 21, 20],
        [19, 19, 20, 0, 19, 20],
        [20, 19, 20, 20, 0, 19],
        [21, 20, 20, 19, 21, 0]
    ]

    cap = [
        [0, 137, 154, 189, 188, 247],
        [163, 0, 197, 242, 191, 135],
        [226, 155, 0, 182, 189, 160],
        [179, 232, 210, 0, 146, 241],
        [238, 164, 238, 218, 0, 195],
        [237, 191, 165, 133, 191, 0]
    ]

    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Variables
    x = {}  # flow
    y = {}  # binary link usage
    for i in range(n):
        for j in range(n):
            if i == j: continue
            x[i, j] = solver.NumVar(0, solver.infinity(), f'x_{i}_{j}')
            y[i, j] = solver.IntVar(0, 1, f'y_{i}_{j}')

    # Capacity constraints
    for i in range(n):
        for j in range(n):
            if i == j: continue
            solver.Add(x[i, j] <= cap[i][j] * y[i, j])

    # Flow balance
    for i in range(n):
        inflow = solver.Sum(x[j, i] for j in range(n) if j != i)
        outflow = solver.Sum(x[i, j] for j in range(n) if j != i)
        solver.Add(inflow - outflow == demand[i])

    # Objective
    obj = solver.Sum(fixed[i][j] * y[i, j] + var_cost[i][j] * x[i, j]
                     for i in range(n) for j in range(n) if i != j)
    solver.Minimize(obj)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(solver.Objective().Value()))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables**  
  \(x_{ij}\) – flow from node \(i\) to node \(j\) (continuous, \(0 \le x_{ij} \le \text{cap}_{ij}\)).  
  \(y_{ij}\) – binary variable, 1 if the link \(i\to j\) is opened (domain \(\{0,1\}\)).  

- **Objective** (minimize)  
  \(\displaystyle \sum_{i\neq j}\bigl(\text{fixed}_{ij}\,y_{ij} + \text{var}_{ij}\,x_{ij}\bigr)\).

- **Constraints**  
  1. Capacity: \(x_{ij}\le \text{cap}_{ij}\,y_{ij}\) for all \(i\neq j\).  
  2. Flow balance:  
     \(\displaystyle \sum_{j\neq i}x_{ji}-\sum_{j\neq i}x_{ij}=b_i\)  
     where \(b=[-116,-134,0,-141,-8,-101]\) (negative for demand).  

- **Reported value** – optimal objective value (total cost).

---



## SPEC code
```python
import sys
from ortools.linear_solver import pywraplp

# Data
fixed = {
    (0,1):1972,(0,2):2030,(0,3):2048,(0,4):1951,(0,5):2043,
    (1,0):1993,(1,2):2029,(1,3):1975,(1,4):1967,(1,5):2026,
    (2,0):2042,(2,1):1973,(2,3):2001,(2,4):2034,(2,5):2035,
    (3,0):2007,(3,1):1968,(3,2):2004,(3,4):1996,(3,5):1969,
    (4,0):1973,(4,1):1955,(4,2):2038,(4,3):1953,(4,5):2000,
    (5,0):1999,(5,1):2031,(5,2):2011,(5,3):1965,(5,4):1984,
}

var_cost = {
    (0,1):21,(0,2):19,(0,3):20,(0,4):21,(0,5):21,
    (1,0):21,(1,2):19,(1,3):21,(1,4):19,(1,5):20,
    (2,0):20,(2,1):20,(2,3):21,(2,4):21,(2,5):20,
    (3,0):19,(3,1):19,(3,2):20,(3,4):19,(3,5):20,
    (4,0):20,(4,1):19,(4,2):20,(4,3):20,(4,5):19,
    (5,0):21,(5,1):20,(5,2):20,(5,3):19,(5,4):21,
}

capacity = {
    (0,1):137,(0,2):154,(0,3):189,(0,4):188,(0,5):247,
    (1,0):163,(1,2):197,(1,3):242,(1,4):191,(1,5):135,
    (2,0):226,(2,1):155,(2,3):182,(2,4):189,(2,5):160,
    (3,0):179,(3,1):232,(3,2):210,(3,4):146,(3,5):241,
    (4,0):238,(4,1):164,(4,2):238,(4,3):218,(4,5):195,
    (5,0):237,(5,1):191,(5,2):165,(5,3):133,(5,4):191,
}

balance = [-116,-134,0,-141,-8,-101]  # demand (negative) or supply (positive)

nodes = range(6)
edges = [(i,j) for i in nodes for j in nodes if i!=j]

solver = pywraplp.Solver.CreateSolver('SCIP')
if not solver:
    print('No Best Solution')
    sys.exit(0)

# Variables
x = {}
y = {}
for i,j in edges:
    x[i,j] = solver.NumVar(0.0, capacity[i,j], f'x_{i}_{j}')
    y[i,j] = solver.IntVar(0, 1, f'y_{i}_{j}')

# Capacity linking constraints
for i,j in edges:
    solver.Add(x[i,j] <= capacity[i,j] * y[i,j])

# Flow balance constraints
for i in nodes:
    inflow = solver.Sum(x[j,i] for j in nodes if j!=i)
    outflow = solver.Sum(x[i,j] for j in nodes if j!=i)
    solver.Add(inflow - outflow == balance[i])

# Objective
obj = solver.Sum(fixed[i,j]*y[i,j] + var_cost[i,j]*x[i,j] for i,j in edges)
solver.Minimize(obj)

status = solver.Solve()

if status == pywraplp.Solver.OPTIMAL:
    print(int(obj.Value()))
else:
    print('No Best Solution')

```

## SPEC stdout / error (tail)
No Best Solution


