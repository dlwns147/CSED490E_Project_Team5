# q8b mamo_complex-175 seed 1 (mamo) group FIXED
gold 608437.0 | CHEAP answer 10051.0 | THINK answer 608437.0

## Problem
LogiSphere Inc. is at a crossroads in determining the most cost-efficient strategy to supply nine retail stores with goods from a selection of five potential distribution centers. Each center has a unique opening cost and a maximum supply capacity. The challenge is further complicated by the variable transportation costs from these centers to the retail stores. LogiSphere's goal is to fulfill the demand at each retail store while minimizing the total cost, which encompasses the opening costs of the distribution centers and the transportation costs of the goods.

**Given Data:**

- **Number of Potential Distribution Centers:** 5
- **Number of Retail Stores Needing Supply:** 9

**Opening Costs for Each Distribution Center (in dollars):**
- Center 1: $151,000
- Center 2: $192,000
- Center 3: $114,000
- Center 4: $171,000
- Center 5: $160,000

**Transportation Cost Per Unit from Each Distribution Center to Retail Stores (in dollars):**
- From Center 1 to Stores: $5 to Store 1, $2 to Store 2, $3 to Store 3, $3 to Store 4, $3 to Store 5, $5 to Store 6, $4 to Store 7, $3 to Store 8, $5 to Store 9
- From Center 2 to Stores: $2 to Store 1, $4 to Store 2, $2 to Store 3, $4 to Store 4, $5 to Store 5, $1 to Store 6, $4 to Store 7, $2 to Store 8, $5 to Store 9
- From Center 3 to Stores: $4 to Store 1, $1 to Store 2, $1 to Store 3, $3 to Store 4, $3 to Store 5, $2 to Store 6, $4 to Store 7, $4 to Store 8, $3 to Store 9
- From Center 4 to Stores: $4 to Store 1, $4 to Store 2, $1 to Store 3, $3 to Store 4, $5 to Store 5, $3 to Store 6, $5 to Store 7, $1 to Store 8, $2 to Store 9
- From Center 5 to Stores: $4 to Store 1, $1 to Store 2, $4 to Store 3, $2 to Store 4, $2 to Store 5, $1 to Store 6, $2 to Store 7, $5 to Store 8, $2 to Store 9

**Demand of Each Retail Store (in units):**
- Store 1: 739 units
- Store 2: 491 units
- Store 3: 766 units
- Store 4: 854 units
- Store 5: 827 units
- Store 6: 908 units
- Store 7: 434 units
- Store 8: 605 units
- Store 9: 480 units

**Supply Capacity of Each Distribution Center (in units):**
- Center 1: 1825 units
- Center 2: 1821 units
- Center 3: 1365 units
- Center 4: 1929 units
- Center 5: 1502 units

**Question:**

What is the optimal total cost for LogiSphere Inc. to open distribution centers and transport goods in order to meet all the retail stores' demands? This cost includes both the opening costs of the centers and the transportation costs of supplying the stores.

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    # Initialize solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Number of distribution centers and retail stores
    num_centers = 5
    num_stores = 9

    # Opening costs for each distribution center
    opening_costs = [151000, 192000, 114000, 171000, 160000]

    # Transportation costs from each center to each store
    transport_costs = [
        [5, 2, 3, 3, 3, 5, 4, 3, 5],  # Center 1
        [2, 4, 2, 4, 5, 1, 4, 2, 5],  # Center 2
        [4, 1, 1, 3, 3, 2, 4, 4, 3],  # Center 3
        [4, 4, 1, 3, 5, 3, 5, 1, 2],  # Center 4
        [4, 1, 4, 2, 2, 1, 2, 5, 2]   # Center 5
    ]

    # Demand of each retail store
    demands = [739, 491, 766, 854, 827, 908, 434, 605, 480]

    # Supply capacity of each distribution center
    capacities = [1825, 1821, 1365, 1929, 1502]

    # Decision variables
    # x[i][j] = amount of goods transported from center i to store j
    x = {}
    for i in range(num_centers):
        for j in range(num_stores):
            x[i, j] = solver.NumVar(0, solver.infinity(), f'x_{i}_{j}')

    # y[i] = 1 if center i is opened, 0 otherwise
    y = {}
    for i in range(num_centers):
        y[i] = solver.BoolVar(f'y_{i}')

    # Objective function: minimize total cost (opening + transportation)
    objective = solver.Objective()
    objective.SetMinimization()

    # Add opening costs to objective
    for i in range(num_centers):
        objective.SetCoefficient(y[i], opening_costs[i])

    # Add transportation costs to objective
    for i in range(num_centers):
        for j in range(num_stores):
            objective.SetCoefficient(x[i, j], transport_costs[i][j])

    # Constraints
    # Each store's demand must be met
    for j in range(num_stores):
        constraint = solver.Constraint(demands[j], solver.infinity())
        for i in range(num_centers):
            constraint.SetCoefficient(x[i, j], 1)

    # Each center's supply cannot exceed its capacity
    for i in range(num_centers):
        constraint = solver.Constraint(0, capacities[i])
        for j in range(num_stores):
            constraint.SetCoefficient(x[i, j], 1)

    # Solve the problem
    status = solver.Solve()

    # Check if a solution exists
    if status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    # Calculate the total cost
    total_cost = objective.Value()

    # Print the optimal total cost
    print(total_cost)

if __name__ == '__main__':
    main()

```

## THINK reasoning (5622 tokens)
Okay, I need to solve this problem where LogiSphere Inc. wants to minimize the total cost of opening distribution centers and transporting goods to meet the demands of nine retail stores. Let me think about how to model this as a linear program.

First, the problem is a facility location problem with transportation costs. The decision variables would be which centers to open and how much to ship from each open center to each store. 

Let me outline the steps:

1. **Define Variables:**
   - Binary variables for opening centers: Let's say y_i = 1 if center i is opened, 0 otherwise.
   - Flow variables: x_ij = amount shipped from center i to store j. But only if y_i is 1.

2. **Objective Function:**
   Minimize the sum of opening costs (sum y_i * opening_cost_i) plus the sum of transportation costs (sum x_ij * transportation_cost_ij for all i,j).

3. **Constraints:**
   - For each store j, the total supply from all centers must meet the demand: sum (x_ij for all i) = demand_j.
   - For each center i, if it's opened (y_i=1), the total shipped from it can't exceed its capacity: sum (x_ij for all j) ≤ capacity_i * y_i. Wait, but if y_i is 0, then the sum should be 0. So maybe the constraint is sum x_ij ≤ capacity_i * y_i. That way, if y_i is 0, the sum is 0 (since capacity_i * 0 is 0). But if y_i is 1, then the sum can be up to capacity_i.

But how to model that? Because in linear programming, variables can't be multiplied directly. So the constraints would be:

For each center i: sum_j x_ij ≤ capacity_i * y_i.

But since y_i is binary, this is a standard way to model the capacity constraint. Also, we need to ensure that x_ij ≥ 0.

Another thing: the transportation cost is per unit. So the total transportation cost for each center i to store j is x_ij multiplied by the transportation cost per unit.

Now, the problem is to find the combination of centers to open and the flow of goods that satisfies the demand, without exceeding capacities, and minimizes the total cost.

Now, how to implement this in OR-Tools with SCIP?

OR-Tools uses a solver, and for mixed-integer linear programming (MILP), we can model this. Let me think about the steps in code.

First, import the necessary modules. The user mentioned using pywraplp and SCIP. So the code would start with:

from ortools.linear_solver import pywraplp

Then, create the solver. The solver should be SCIP. So:

solver = pywraplp.Solver.CreateSolver('SCIP')

Then, define the variables.

Let me think about the variables:

For each center (5 centers), a binary variable y_i.

For each center i and store j (9 stores), a continuous variable x_ij.

But since the centers can be opened or not, and x_ij is only allowed if the center is opened. However, in the constraints, we have that sum x_ij for each center i is <= capacity_i * y_i. So that automatically ensures that if y_i is 0, the sum x_ij must be 0. So the variables x_ij can be non-zero even if y_i is 0, but the constraint would prevent that. Wait, no. Because if y_i is 0, then the capacity_i * y_i is 0, so sum x_ij must be <= 0. Since x_ij is non-negative, that implies sum x_ij is 0. So that's correct.

So, the variables:

centers = 5, stores = 9.

So:

num_centers = 5
num_stores = 9

Then, for each center, create a binary variable y_i.

Then, for each center and store, create a variable x_ij.

But in OR-Tools, variables can be created with the solver.

So:

y = [solver.IntVar(0, 1, 'y%i' % i) for i in range(num_centers)]

x = []
for i in range(num_centers):
    x.append([solver.NumVar(0, solver.infinity(), 'x%i%i' % (i, j)) for j in range(num_stores)])

Wait, but for each center i, the variable x_ij can be up to the capacity of the center. But that's handled by the constraint sum x_ij <= capacity_i * y_i.

Now, the objective function is:

Total cost = sum (opening_cost_i * y_i) + sum (transportation_cost_ij * x_ij for all i and j)

So, the objective is to minimize that.

Then, the constraints:

For each store j, sum over i (x_ij) = demand_j.

For each center i, sum over j (x_ij) <= capacity_i * y_i.

Also, all x_ij >= 0.

So, in code:

For each store j in 0..8:

constraint = solver.Constraint(demand[j], solver.infinity())
for i in 0..4:
    constraint.SetCoefficient(x[i][j], 1)

Then, for each center i:

constraint = solver.Constraint(0, capacity[i])
for j in 0..8:
    constraint.SetCoefficient(x[i][j], 1)
constraint.SetCoefficient(y[i], -capacity[i]) ? Wait, no. Wait, the constraint is sum x_ij <= capacity_i * y_i.

Which can be rewritten as sum x_ij - capacity_i * y_i <= 0.

But how to model that in OR-Tools. Because the variables are x_ij and y_i.

So, for each center i:

sum_x = sum(x[i][j] for j in 0..8)
constraint = solver.Constraint(0, solver.infinity())
constraint.SetCoefficient(sum_x, 1)
constraint.SetCoefficient(y[i], -capacity[i])
constraint.SetBounds(0, solver.infinity())

Wait, maybe I need to model sum x_ij <= capacity_i * y_i. So, sum x_ij - capacity_i * y_i <= 0.

So, the constraint is sum x_ij - capacity_i * y_i <= 0.

But how to express that in the solver. Because the variables are x_ij and y_i.

So, for each i, we can create a constraint:

sum x_ij for j in 0..8 - capacity_i * y_i <= 0.

In code, for each i:

constraint = solver.Constraint(-solver.infinity(), 0)
for j in range(num_stores):
    constraint.SetCoefficient(x[i][j], 1)
constraint.SetCoefficient(y[i], -capacity[i])

Wait, the left side is sum x_ij - capacity_i * y_i. The constraint is that this is <= 0. So, the constraint is set with upper bound 0.

So the code would be:

for i in range(num_centers):
    constraint = solver.Constraint(-solver.infinity(), 0)
    for j in range(num_stores):
        constraint.SetCoefficient(x[i][j], 1)
    constraint.SetCoefficient(y[i], -capacity[i])

Yes, that seems right.

Now, the objective function:

objective = solver.Objective()
objective.SetMinimization()

for i in range(num_centers):
    objective.SetCoefficient(y[i], opening_cost[i])

for i in range(num_centers):
    for j in range(num_stores):
        objective.SetCoefficient(x[i][j], transportation_cost[i][j])

Wait, but the transportation cost is per unit. So, for each x_ij, multiply by the transportation cost from center i to store j.

Yes.

Now, the data:

The opening costs are given as:

opening_costs = [151000, 192000, 114000, 171000, 160000]

Transportation costs per unit from each center to each store:

Let me parse the transportation cost data.

From the problem statement:

Transportation Cost Per Unit from Each Distribution Center to Retail Stores (in dollars):

- Center 1: $5 to Store 1, $2 to Store 2, $3 to Store 3, $3 to Store 4, $3 to Store 5, $5 to Store 6, $4 to Store 7, $3 to Store 8, $5 to Store 9
- Center 2: $2 to Store 1, $4 to Store 2, $2 to Store 3, $4 to Store 4, $5 to Store 5, $1 to Store 6, $4 to Store 7, $2 to Store 8, $5 to Store 9
- Center 3: $4 to Store 1, $1 to Store 2, $1 to Store 3, $3 to Store 4, $3 to Store 5, $2 to Store 6, $4 to Store 7, $4 to Store 8, $3 to Store 9
- Center 4: $4 to Store 1, $4 to Store 2, $1 to Store 3, $3 to Store 4, $5 to Store 5, $3 to Store 6, $5 to Store 7, $1 to Store 8, $2 to Store 9
- Center 5: $4 to Store 1, $1 to Store 2, $4 to Store 3, $2 to Store 4, $2 to Store 5, $1 to Store 6, $2 to Store 7, $5 to Store 8, $2 to Store 9

So, for each center, the list of transportation costs for each store. Let's index stores from 0 to 8 (since there are 9 stores). So for center 1, the transportation costs are [5, 2, 3, 3, 3, 5, 4, 3, 5].

Similarly for others.

So, the transportation cost matrix would be a 5x9 matrix.

Let me create that in code.

transportation_cost = [
    [5, 2, 3, 3, 3, 5, 4, 3, 5],  # Center 1
    [2, 4, 2, 4, 5, 1, 4, 2, 5],  # Center 2
    [4, 1, 1, 3, 3, 2, 4, 4, 3],  # Center 3
    [4, 4, 1, 3, 5, 3, 5, 1, 2],  # Center 4
    [4, 1, 4, 2, 2, 1, 2, 5, 2],  # Center 5
]

Then, the demand for each store is:

demand = [739, 491, 766, 854, 827, 908, 434, 605, 480]

And the supply capacities:

capacity = [1825, 1821, 1365, 1929, 1502]

So, putting all together.

Now, the code steps:

- Create the variables y and x as described.

- Add the constraints for each store's demand.

- Add the constraints for each center's capacity.

- Set the objective function.

- Solve the problem.

But wait, the problem says that the solver is SCIP. So, when creating the solver, we need to specify that. However, OR-Tools' SCIP is a solver, but the default solver might be something else. Wait, the user says to use the solver SCIP. So, in the code, when creating the solver, we need to make sure that it's using SCIP. However, in OR-Tools, the solver name is 'SCIP' (or 'GLOP' for other solvers). So, the code would be:

solver = pywraplp.Solver.CreateSolver('SCIP')

But I need to check if SCIP is available. If not, the code may fail, but the user probably expects that.

Now, after solving, we need to check if the problem is feasible. If it's not feasible, print 'No Best Solution'. Otherwise, print the optimal objective value.

But how to check if the problem is feasible? Well, in OR-Tools, after solving, we can check if the solver is optimal. If the solver returns a solution, then it's feasible. But sometimes, the problem could be infeasible or unbounded. So, the code should check for that.

But for this problem, since the variables are constrained to meet the demands and the capacities, I think it's feasible. But perhaps not. Let me think: the total demand is the sum of all the stores' demands. Let me compute that.

Total demand = 739 + 491 + 766 + 854 + 827 + 908 + 434 + 605 + 480.

Let me compute that:

Let me add them step by step:

Store 1: 739

Store 2: 491 → total 1230

Store 3: 766 → 1996

Store 4: 854 → 2850

Store 5: 827 → 3677

Store 6: 908 → 4585

Store 7: 434 → 5019

Store 8: 605 → 5624

Store 9: 480 → 6104 units total demand.

Now, the total capacity of all centers is 1825 + 1821 + 1365 + 1929 + 1502 = ?

Let me compute:

1825 + 1821 = 3646

3646 + 1365 = 5011

5011 + 1929 = 6940

6940 + 1502 = 8442 units total capacity.

So total demand is 6104, which is less than the total capacity. So, the problem is feasible. Therefore, the answer should not be 'No Best Solution'.

But in code, we need to check for that. So after solving, if the solver status is not optimal, then print the message.

Now, the code:

Once the model is built, solve it:

status = solver.Solve()

Then, check if status is pywraplp.Solver.OPTIMAL.

If not, print 'No Best Solution'.

Else, print the objective value.

But how to get the objective value? The objective is set as a minimization, so the value is objective.Value().

Putting all together.

Now, code:

But first, I need to make sure that the variables are correctly set up.

Now, let me write the code step by step.

First, import:

from ortools.linear_solver import pywraplp

Then, define the data.

opening_costs = [151000, 192000, 114000, 171000, 160000]

transportation_cost = [
    [5, 2, 3, 3, 3, 5, 4, 3, 5],  # Center 1
    [2, 4, 2, 4, 5, 1, 4, 2, 5],  # Center 2
    [4, 1, 1, 3, 3, 2, 4, 4, 3],  # Center 3
    [4, 4, 1, 3, 5, 3, 5, 1, 2],  # Center 4
    [4, 1, 4, 2, 2, 1, 2, 5, 2],  # Center 5
]

demand = [739, 491, 766, 854, 827, 908, 434, 605, 480]

capacity = [1825, 1821, 1365, 1929, 1502]

num_centers = 5
num_stores = 9

Then, create the solver:

solver = pywraplp.Solver.CreateSolver('SCIP')

if not solver:
    print("Solver not available.")
    exit()

Then, create variables.

y = [solver.IntVar(0, 1, f'y_{i}') for i in range(num_centers)]

x = []
for i in range(num_centers):
    x.append([solver.NumVar(0, solver.infinity(), f'x_{i}_{j}') for j in range(num_stores)])

Then, set up the constraints.

For each store j, the sum of x[i][j] over all i must be equal to demand[j].

for j in range(num_stores):
    constraint = solver.Constraint(demand[j], demand[j])
    for i in range(num_centers):
        constraint.SetCoefficient(x[i][j], 1)

Wait, the constraint is that the sum must be exactly equal to the demand. So the lower and upper bounds are both demand[j].

Then, for each center i, the sum of x[i][j] over j must be <= capacity[i] * y[i].

for i in range(num_centers):
    constraint = solver.Constraint(0, solver.infinity())
    for j in range(num_stores):
        constraint.SetCoefficient(x[i][j], 1)
    constraint.SetCoefficient(y[i], -capacity[i])

Wait, no. The constraint is sum x[i][j] - capacity[i] * y[i] <= 0. So, the constraint is:

sum x[i][j] <= capacity[i] * y[i]

Which can be written as:

sum x[i][j] - capacity[i] * y[i] <= 0.

But how to model that. The code above creates a constraint with lower bound 0 and upper bound infinity, but that's not correct. Wait, the constraint is sum x[i][j] <= capacity[i] * y[i].

Which can be written as sum x[i][j] - capacity[i] * y[i] <= 0.

So, the left-hand side is sum x[i][j] - capacity[i] * y[i], which must be <= 0.

So, the constraint is:

sum x[i][j] - capacity[i] * y[i] <= 0.

Which in the code would be:

constraint = solver.Constraint(-solver.infinity(), 0)

for j in range(num_stores):
    constraint.SetCoefficient(x[i][j], 1)
constraint.SetCoefficient(y[i], -capacity[i])

Yes. So in code:

for i in range(num_centers):
    constraint = solver.Constraint(-solver.infinity(), 0)
    for j in range(num_stores):
        constraint.SetCoefficient(x[i][j], 1)
    constraint.SetCoefficient(y[i], -capacity[i])

Then, the objective function:

objective = solver.Objective()
objective.SetMinimization()

for i in range(num_centers):
    objective.SetCoefficient(y[i], opening_costs[i])

for i in range(num_centers):
    for j in range(num_stores):
        objective.SetCoefficient(x[i][j], transportation_cost[i][j])

Then, solve:

status = solver.Solve()

if status != pywraplp.Solver.OPTIMAL:
    print("No Best Solution")
else:
    print(objective.Value())

Wait, but the objective is in dollars. So the value is the total cost.

But wait, the opening costs are in dollars, and transportation costs are per unit, so the objective is sum (opening costs) + sum (transportation costs).

Yes.

Now, testing this code.

But in code, the variables are correctly set up? Let me check.

Yes.

But wait, in the code, for the store constraints, the code uses:

constraint = solver.Constraint(demand[j], demand[j])

But the demand is the exact value. However, in OR-Tools, the constraints are added as equality. So the code is correct.

Now, possible issues:

- The capacity constraints. Are they correctly modeled?

Yes. For each center, the sum of x_ij must be <= capacity_i * y_i. Which is modeled by the constraint sum x_ij - capacity_i * y_i <= 0. So the code is correct.

Another thing: the variables x_ij can be fractional, but since the problem allows any amount (as long as it's non-negative), that's acceptable.

Now, the code should work.

But I need to make sure that the transportation cost is correctly parsed.

Yes, the transportation_cost is a list of lists, where each sublist corresponds to a center, and each element in the sublist is the cost to the store.

Now, let me think about possible errors.

For example, the transportation cost for center 3 to store 2 is 1, which is correct.

Another thing: the code uses the variable names as 'x_i_j' and 'y_i'.

But in code, the variables are created with the correct indices.

Now, the code may take some time to solve, but given that it's a small problem (5 centers, 9 stores), it's manageable.

Now, the code is written. But the user says to write the program in a single code block, and to print only the optimal objective value, or 'No Best Solution' if no solution exists.

So, the code should be enclosed in a code block.

Now, I need to write the code with all these steps.

Wait, but in the code, the transportation cost is in dollars per unit, and the opening cost is in dollars. So the objective function is in dollars.

So, the code should be correct.

Now, let me write the code.

But in the code, the demand for each store is stored as integers, and the variables x_ij are continuous variables. So the code should handle that.

Now, the code:

from ortools.linear_solver import pywraplp

# Define data
opening_costs = [151000, 192000, 114000, 171000, 160000]
transportation_cost = [
    [5, 2, 3, 3, 3, 5, 4, 3, 5],  # Center 1
    [2, 4, 2, 4, 5, 1, 4, 2, 5],  # Center 2
    [4, 1, 1, 3, 3, 2, 4, 4, 3],  # Center 3
    [4, 4, 1, 3, 5, 3, 5, 1, 2],  # Center 4
    [4, 1, 4, 2, 2, 1, 2, 5, 2],  # Center 5
]
demand = [739, 491, 766, 854, 827, 908, 434, 605, 480]
capacity = [1825, 1821, 1365, 1929, 1502]
num_centers = 5
num_stores = 9

# Create solver
solver = pywraplp.Solver.CreateSolver('SCIP')
if not solver:
    print("Solver not available.")
    exit()

# Create variables
y = [solver.IntVar(0, 1, f'y_{i}') for i in range(num_centers)]
x = []
for i in range(num_centers):
    x.append([solver.NumVar(0, solver.infinity(), f'x_{i}_{j}') for j in range(num_stores)])

# Add constraints for store demands
for j in range(num_stores):
    constraint = solver.Constraint(demand[j], demand[j])
    for i in range(num_centers):
        constraint.SetCoefficient(x[i][j], 1)

# Add constraints for center capacities
for i in range(num_centers):
    constraint = solver.Constraint(-solver.infinity(), 0)
    for j in range(num_stores):
        constraint.SetCoefficient(x[i][j], 1)
    constraint.SetCoefficient(y[i], -capacity[i])

# Set objective function
objective = solver.Objective()
objective.SetMinimization()

for i in range(num_centers):
    objective.SetCoefficient(y[i], opening_costs[i])
for i in range(num_centers):
    for j in range(num_stores):
        objective.SetCoefficient(x[i][j], transportation_cost[i][j])

# Solve
status = solver.Solve()

if status != pywraplp.Solver.OPTIMAL:
    print("No Best Solution")
else:
    print(objective.Value())

Wait, but in the code, the transportation_cost is in dollars per unit, and the x_ij is the number of units, so multiplying them gives the total transportation cost in dollars. The opening costs are in dollars. So the objective function is correct.

But let me check for possible errors.

For example, in the code, the solver is SCIP. However, sometimes the SCIP solver may not be available. But the problem says to use SCIP, so assuming it's available.

Now, the code should output the optimal total cost.

But when I run this code, what would be the result?

Well, I can't run it here, but perhaps I can think about the possible optimal solution.

But the user wants the code to be written. So this code should be correct.

Now, possible issues:

- The code uses the same variable names for the constraints. But the code is correct.

Another thing: the code uses the transportation cost as integers, but the variables x_ij are continuous. So the code should handle that.

Thus, the code should be correct.

## THINK code
```python
from ortools.linear_solver import pywraplp

# Define data
opening_costs = [151000, 192000, 114000, 171000, 160000]
transportation_cost = [
    [5, 2, 3, 3, 3, 5, 4, 3, 5],  # Center 1
    [2, 4, 2, 4, 5, 1, 4, 2, 5],  # Center 2
    [4, 1, 1, 3, 3, 2, 4, 4, 3],  # Center 3
    [4, 4, 1, 3, 5, 3, 5, 1, 2],  # Center 4
    [4, 1, 4, 2, 2, 1, 2, 5, 2],  # Center 5
]
demand = [739, 491, 766, 854, 827, 908, 434, 605, 480]
capacity = [1825, 1821, 1365, 1929, 1502]
num_centers = 5
num_stores = 9

# Create solver
solver = pywraplp.Solver.CreateSolver('SCIP')
if not solver:
    print("Solver not available.")
    exit()

# Create variables
y = [solver.IntVar(0, 1, f'y_{i}') for i in range(num_centers)]
x = []
for i in range(num_centers):
    x.append([solver.NumVar(0, solver.infinity(), f'x_{i}_{j}') for j in range(num_stores)])

# Add constraints for store demands
for j in range(num_stores):
    constraint = solver.Constraint(demand[j], demand[j])
    for i in range(num_centers):
        constraint.SetCoefficient(x[i][j], 1)

# Add constraints for center capacities
for i in range(num_centers):
    constraint = solver.Constraint(-solver.infinity(), 0)
    for j in range(num_stores):
        constraint.SetCoefficient(x[i][j], 1)
    constraint.SetCoefficient(y[i], -capacity[i])

# Set objective function
objective = solver.Objective()
objective.SetMinimization()

for i in range(num_centers):
    objective.SetCoefficient(y[i], opening_costs[i])
for i in range(num_centers):
    for j in range(num_stores):
        objective.SetCoefficient(x[i][j], transportation_cost[i][j])

# Solve
status = solver.Solve()

if status != pywraplp.Solver.OPTIMAL:
    print("No Best Solution")
else:
    print(objective.Value())

```
