# q8b mamo_complex-158 seed 1 (mamo) group FIXED
gold 443177.0 | CHEAP answer 6564.0 | THINK answer 443177.0

## Problem
In the bustling world of retail and distribution, a major company, GlobalSupply, is facing a strategic challenge. It needs to efficiently supply its products to eight different retail stores, each with its own demand for goods. To achieve this, GlobalSupply is considering opening up to eight different distribution centers, but each center comes with its own set of opening costs and has a specific capacity limit. Additionally, the cost of transporting goods from these distribution centers to the retail stores varies, adding another layer of complexity to the decision-making process. GlobalSupply's primary objective is to fulfill the demand at each retail store while minimizing the total cost, which includes both the opening costs of the distribution centers and the transportation costs of the goods.

Given Data:
- Number of Potential Distribution Centers: 8
- Number of Retail Stores Needing Supply: 8

Opening Costs for Each Distribution Center (in dollars):
- Center 1: $151,000
- Center 2: $192,000
- Center 3: $114,000
- Center 4: $171,000
- Center 5: $160,000
- Center 6: $120,000
- Center 7: $182,000
- Center 8: $186,000

Transportation Cost Per Unit from Each Distribution Center to Retail Stores (in dollars):
- From Center 1 to Stores: $3 to Store 1, $3 to Store 2, $5 to Store 3, $4 to Store 4, $3 to Store 5, $5 to Store 6, $2 to Store 7, $4 to Store 8
- From Center 2 to Stores: $2 to Store 1, $4 to Store 2, $5 to Store 3, $1 to Store 4, $4 to Store 5, $2 to Store 6, $5 to Store 7, $4 to Store 8
- From Center 3 to Stores: $1 to Store 1, $1 to Store 2, $3 to Store 3, $3 to Store 4, $2 to Store 5, $4 to Store 6, $4 to Store 7, $3 to Store 8
- From Center 4 to Stores: $4 to Store 1, $4 to Store 2, $1 to Store 3, $3 to Store 4, $5 to Store 5, $3 to Store 6, $5 to Store 7, $1 to Store 8
- From Center 5 to Stores: $2 to Store 1, $4 to Store 2, $1 to Store 3, $4 to Store 4, $2 to Store 5, $2 to Store 6, $1 to Store 7, $2 to Store 8
- From Center 6 to Stores: $5 to Store 1, $2 to Store 2, $4 to Store 3, $4 to Store 4, $4 to Store 5, $4 to Store 6, $5 to Store 7, $3 to Store 8
- From Center 7 to Stores: $1 to Store 1, $4 to Store 2, $2 to Store 3, $4 to Store 4, $2 to Store 5, $2 to Store 6, $4 to Store 7, $5 to Store 8
- From Center 8 to Stores: $2 to Store 1, $2 to Store 2, $4 to Store 3, $2 to Store 4, $2 to Store 5, $4 to Store 6, $4 to Store 7, $1 to Store 8

Demand of Each Retail Store (in units):
- Store 1: 695 units
- Store 2: 737 units
- Store 3: 452 units
- Store 4: 616 units
- Store 5: 587 units
- Store 6: 779 units
- Store 7: 892 units
- Store 8: 440 units

Supply Capacity of Each Distribution Center (in units):
- Center 1: 1980 units
- Center 2: 814 units
- Center 3: 864 units
- Center 4: 1320 units
- Center 5: 1952 units
- Center 6: 1447 units
- Center 7: 1886 units
- Center 8: 1962 units

Question:
Considering these details, what is the optimal total cost for GlobalSupply to open distribution centers and transport goods to meet all retail stores' demands? This cost includes both the opening costs of the centers and the transportation costs of supplying the stores.

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    # Define data
    num_centers = 8
    num_stores = 8

    opening_costs = [151000, 192000, 114000, 171000, 160000, 120000, 182000, 186000]
    transportation_costs = [
        [3, 3, 5, 4, 3, 5, 2, 4],  # Center 1
        [2, 4, 5, 1, 4, 2, 5, 4],  # Center 2
        [1, 1, 3, 3, 2, 4, 4, 3],  # Center 3
        [4, 4, 1, 3, 5, 3, 5, 1],  # Center 4
        [2, 4, 1, 4, 2, 2, 1, 2],  # Center 5
        [5, 2, 4, 4, 4, 4, 5, 3],  # Center 6
        [1, 4, 2, 4, 2, 2, 4, 5],  # Center 7
        [2, 2, 4, 2, 2, 4, 4, 1],  # Center 8
    ]
    demand = [695, 737, 452, 616, 587, 779, 892, 440]
    capacity = [1980, 814, 864, 1320, 1952, 1447, 1886, 1962]

    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Decision variables
    # x[i][j] = amount of goods sent from center i to store j
    x = {}
    for i in range(num_centers):
        for j in range(num_stores):
            x[(i, j)] = solver.IntVar(0, capacity[i], f'x_{i}_{j}')

    # y[i] = 1 if center i is opened, 0 otherwise
    y = {}
    for i in range(num_centers):
        y[i] = solver.BoolVar(f'y_{i}')

    # Objective: minimize total cost = opening costs + transportation costs
    objective = solver.Objective()
    objective.SetMinimization()

    # Add opening costs
    for i in range(num_centers):
        objective.SetCoefficient(y[i], opening_costs[i])

    # Add transportation costs
    for i in range(num_centers):
        for j in range(num_stores):
            objective.SetCoefficient(x[(i, j)], transportation_costs[i][j])

    # Constraints: meet demand at each store
    for j in range(num_stores):
        constraint = solver.Constraint(demand[j], demand[j])
        for i in range(num_centers):
            constraint.SetCoefficient(x[(i, j)], 1)

    # Constraints: do not exceed capacity of each center
    for i in range(num_centers):
        constraint = solver.Constraint(0, capacity[i])
        for j in range(num_stores):
            constraint.SetCoefficient(x[(i, j)], 1)

    # Solve the problem
    status = solver.Solve()

    if status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    # Calculate the total cost
    total_cost = objective.Value()
    print(total_cost)

if __name__ == '__main__':
    main()

```

## THINK reasoning (4863 tokens)
Okay, let's tackle this problem. So, GlobalSupply needs to decide which distribution centers to open and how to transport goods to meet the stores' demands with minimal total cost. Hmm, this sounds like a classic facility location problem, maybe a variation of the uncapacitated or capacitated facility location problem. But here, each distribution center has a capacity, so it's definitely a capacitated version. 

First, I need to model this as a linear program. Let me think about the variables. The decision variables would be whether to open a center (binary variables) and how much to ship from each center to each store. But since the centers have capacities, the total shipped from a center can't exceed its capacity if it's open. 

So, variables:
- Let x_i be 1 if we open center i, 0 otherwise.
- Let y_ij be the amount shipped from center i to store j.

The objective is to minimize the sum of opening costs (x_i * opening_cost_i) plus the sum of transportation costs (y_ij * transport_cost_ij) for all i and j.

Constraints:
1. For each store j, the total received from all centers must equal the demand d_j. So sum over i (y_ij) = d_j for all j.
2. For each center i, if it's open (x_i=1), the total shipped from it can't exceed its capacity. So sum over j (y_ij) <= capacity_i * x_i. If x_i is 0, then sum y_ij must be 0. But since x_i is binary, this constraint would ensure that if x_i is 0, the sum is 0 (because the right side is 0). So this is a standard way to model capacity constraints with binary variables.
3. Non-negativity: y_ij >= 0.

But wait, the problem says that the company can open up to eight distribution centers, but maybe they can open fewer. So the variables x_i are binary, and we can choose to open any subset of centers. 

Now, how to model this in OR-Tools. The solver is SCIP, which is a MIP solver. So I need to create a MIP model. 

First, I'll need to set up the solver. Then, create variables for x_i and y_ij. 

Let me outline the steps:

1. Read all the given data: opening costs, transport costs, demand, capacities.
2. Create the variables:
   - x_i for each center (binary)
   - y_ij for each center-store pair (continuous, non-negative)
3. Set up the objective function: sum(opening_cost[i] * x_i) + sum(transport_cost[i][j] * y_ij for all i,j)
4. Add constraints:
   - For each store j: sum(y_ij for all i) = demand[j]
   - For each center i: sum(y_ij for all j) <= capacity[i] * x_i
5. Solve the problem and check for feasibility. If feasible, output the objective value. Else, output "No Best Solution".

But wait, the problem says that the company can open up to eight centers. However, since there are exactly eight stores and eight centers, perhaps the optimal solution would open some subset of the centers. But the model allows opening any number up to eight. 

Now, let's think about the data structure. The opening costs are given as a list, same for transport costs. Let me structure them as lists. For example, transport_cost[i][j] would be the cost from center i to store j. 

But in Python, since the centers and stores are numbered from 1 to 8, perhaps I can index them from 0 to 7. Or maybe 1-based. Let me check the data again. The problem lists centers 1 to 8, and stores 1 to 8. So perhaps in the code, I can use 0-based indices. 

But the code will need to process the data. Let me see:

Opening Costs for Each Distribution Center (in dollars):
- Center 1: $151,000
- Center 2: $192,000
- Center 3: $114,000
- Center 4: $171,000
- Center 5: $160,000
- Center 6: $120,000
- Center 7: $182,000
- Center 8: $186,000

So for centers 0 to 7 (if 0-based), the opening costs would be [151000, 192000, 114000, 171000, 160000, 120000, 182000, 186000]. Similarly for transport costs. 

The transport cost data is given for each center to each store. For example, from Center 1 to Stores: $3 to Store 1, etc. So for center 0 (assuming 0-based), transport cost to store 0 is 3, store 1 is 3, etc. 

So the transport cost matrix can be a 2D list where transport_cost[i][j] is the cost from center i to store j. 

Similarly, the demand for each store is given. Let's create a list for demand, with indexes 0 to 7. 

Capacities for each center are given, same as above. 

Now, the code steps:

First, import the necessary modules. The user specified to use Google OR-Tools with SCIP. So:

from ortools.linear_solver import pywraplp

Then, create the solver. The code should use SCIP. 

Wait, in OR-Tools, the default solver is GLOP for LP, but for MIP, it's SCIP. So the code needs to set the solver to SCIP. 

But the code will need to create a solver instance. Let me check:

solver = pywraplp.Solver.CreateSolver('SCIP')

If the solver is not available, it might return None, but assuming that it's available.

Now, the variables:

For each center i (0-7), create a binary variable x_i.

For each center i and store j, create a continuous variable y_ij >= 0.

Then, the objective function is sum( (opening_cost[i] * x_i) for all i ) + sum( transport_cost[i][j] * y_ij for all i, j )

Constraints:

For each store j, sum over i (y_ij) = demand[j]

For each center i, sum over j (y_ij) <= capacity[i] * x_i

Now, in code:

Initialize the solver. 

Then:

num_centers = 8
num_stores = 8

opening_costs = [151000, 192000, 114000, 171000, 160000, 120000, 182000, 186000]
transport_costs = [
    [3,3,5,4,3,5,2,4],  # Center 1 (0)
    [2,4,5,1,4,2,5,4],  # Center 2 (1)
    [1,1,3,3,2,4,4,3],  # Center 3 (2)
    [4,4,1,3,5,3,5,1],  # Center 4 (3)
    [2,4,1,4,2,2,1,2],  # Center 5 (4)
    [5,2,4,4,4,4,5,3],  # Center 6 (5)
    [1,4,2,4,2,2,4,5],  # Center 7 (6)
    [2,2,4,2,2,4,4,1],  # Center 8 (7)
]
demand = [695, 737, 452, 616, 587, 779, 892, 440]
capacity = [1980, 814, 864, 1320, 1952, 1447, 1886, 1962]

Wait, the transport costs are given for each center to each store. Let me check the first center's transport costs. The first line says:

From Center 1 to Stores: $3 to Store 1, $3 to Store 2, $5 to Store 3, $4 to Store 4, $3 to Store 5, $5 to Store 6, $2 to Store 7, $4 to Store 8. 

So for center 1 (index 0 in 0-based), the transport costs to stores 1-8 (indices 0-7) would be [3,3,5,4,3,5,2,4]. So yes, the first list in transport_costs is correct.

Now, create variables:

x = [solver.IntVar(0, 1, f'x_{i}') for i in range(num_centers)]

y = []
for i in range(num_centers):
    y_i = []
    for j in range(num_stores):
        y_i.append(solver.NumVar(0, solver.infinity(), f'y_{i}_{j}'))
    y.append(y_i)

Then, the objective function:

objective_terms = []
for i in range(num_centers):
    objective_terms.append(opening_costs[i] * x[i])
for i in range(num_centers):
    for j in range(num_stores):
        objective_terms.append(transport_costs[i][j] * y[i][j])
objective = solver.Objective()
objective.SetCoefficient(objective_terms, 1)
objective.SetMinimization()

Wait, no. Wait, the objective function is sum of all those terms. So for each term, we need to add the coefficient. So the code would be:

objective = solver.Objective()
for i in range(num_centers):
    objective.SetCoefficient(x[i], opening_costs[i])
for i in range(num_centers):
    for j in range(num_stores):
        objective.SetCoefficient(y[i][j], transport_costs[i][j])
objective.SetMinimization()

Yes, that's correct. 

Then, the constraints:

For each store j, sum over i of y[i][j] equals demand[j].

for j in range(num_stores):
    constraint = solver.Constraint(demand[j], demand[j])
    for i in range(num_centers):
        constraint.SetCoefficient(y[i][j], 1)

Then, for each center i, sum over j of y[i][j] <= capacity[i] * x[i]

for i in range(num_centers):
    constraint = solver.Constraint(0, capacity[i])
    for j in range(num_stores):
        constraint.SetCoefficient(y[i][j], 1)
    # But the constraint is sum(y_ij) <= capacity[i] * x_i
    # So the right-hand side is capacity[i] * x_i, but how to model that?
    # The constraint is sum(y_ij) <= capacity[i] * x_i
    # Since x_i is binary, when x_i is 0, the RHS is 0, so sum(y_ij) must be 0.
    # So the constraint is sum(y_ij) <= capacity[i] * x_i
    # So in the code, the constraint is sum(y_ij) <= capacity[i] * x_i
    # But in the OR-Tools API, how to set this?

Wait, the way to model this is to have the constraint as sum(y_ij) <= capacity[i] * x_i. So for each center i, the sum of y_ij over j must be <= capacity[i] * x_i. 

But in OR-Tools, the constraint is a linear constraint. So for each i, we can create a constraint that the sum of y[i][j] for j is <= capacity[i] * x[i]. 

But how to model that? Because the right-hand side is a variable multiplied by a coefficient. 

In OR-Tools, the way to model this is to create a linear constraint where the right-hand side is a variable multiplied by a coefficient. 

For example, for the constraint sum(y_ij) <= capacity[i] * x_i, the code would be:

constraint = solver.Constraint(0, solver.infinity())
for j in range(num_stores):
    constraint.SetCoefficient(y[i][j], 1)
constraint.SetCoefficient(x[i], -capacity[i])  # because the constraint is sum(y_ij) - capacity[i] * x_i <= 0
Wait, no. Let me think. 

The constraint is sum(y_ij) <= capacity[i] * x_i. 

This can be rewritten as sum(y_ij) - capacity[i] * x_i <= 0. 

So the left-hand side of the constraint is sum(y_ij) - capacity[i] * x_i, and the right-hand side is 0. 

But in OR-Tools, the Constraint object has a lower bound and upper bound. So for this, the constraint is:

sum(y_ij) - capacity[i] * x_i <= 0

Which is equivalent to:

sum(y_ij) <= capacity[i] * x_i

So in the code, the constraint is:

constraint = solver.Constraint(-solver.infinity(), 0)
for j in range(num_stores):
    constraint.SetCoefficient(y[i][j], 1)
constraint.SetCoefficient(x[i], -capacity[i])

Wait, but how to set the coefficients. Let me think again. 

The constraint is sum(y_ij) - capacity[i] * x_i <= 0. 

Which is equivalent to:

sum(y_ij) <= capacity[i] * x_i

So, the left-hand side is sum(y_ij) - capacity[i] * x_i, which must be <= 0. 

So the constraint is:

sum(y_ij) - capacity[i] * x_i <= 0

So, the coefficients for y_ij are 1, and for x_i is -capacity[i]. 

So the code would be:

for i in range(num_centers):
    constraint = solver.Constraint(-solver.infinity(), 0)
    for j in range(num_stores):
        constraint.SetCoefficient(y[i][j], 1)
    constraint.SetCoefficient(x[i], -capacity[i])

Wait, but the constraint is sum(y_ij) - capacity[i] * x_i <= 0. 

So, the lower bound of the constraint is -infinity, and the upper bound is 0. 

Yes. 

So that's how to model the capacity constraints. 

Once all constraints are added, the solver is called. 

Then, we need to check if the solution is feasible. 

But in OR-Tools, the Solve() function returns the status. 

So after solving, check if the solver is optimal. 

If the solution is optimal, then print the objective value. Else, print "No Best Solution".

But what about infeasible or unbounded? For this problem, since all demands are positive and the capacities are positive, it's possible that the problem is feasible. But perhaps some constraints are conflicting. However, given that the problem allows opening any number of centers (up to 8), and each center has a capacity, it's likely feasible. But the code should check.

So the code steps:

After building the model, call solver.Solve(). 

Check the status. If the status is OPTIMAL, then print the objective value. Else, print "No Best Solution".

But in the code, the objective is minimized, so if the problem is infeasible, the status will be INFEASIBLE, and if it's unbounded, the status will be UNBOUNDED. 

But for this problem, I think it's feasible. 

Now, the code:

Putting it all together. 

But need to make sure that the code is correctly handling the variables and constraints. 

Now, code:

import sys
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("Solver not available")
        return

    num_centers = 8
    num_stores = 8

    opening_costs = [151000, 192000, 114000, 171000, 160000, 120000, 182000, 186000]
    transport_costs = [
        [3,3,5,4,3,5,2,4],  # Center 1 (0)
        [2,4,5,1,4,2,5,4],  # Center 2 (1)
        [1,1,3,3,2,4,4,3],  # Center 3 (2)
        [4,4,1,3,5,3,5,1],  # Center 4 (3)
        [2,4,1,4,2,2,1,2],  # Center 5 (4)
        [5,2,4,4,4,4,5,3],  # Center 6 (5)
        [1,4,2,4,2,2,4,5],  # Center 7 (6)
        [2,2,4,2,2,4,4,1],  # Center 8 (7)
    ]
    demand = [695, 737, 452, 616, 587, 779, 892, 440]
    capacity = [1980, 814, 864, 1320, 1952, 1447, 1886, 1962]

    # Variables
    x = [solver.IntVar(0, 1, f'x_{i}') for i in range(num_centers)]
    y = []
    for i in range(num_centers):
        y_i = []
        for j in range(num_stores):
            y_i.append(solver.NumVar(0, solver.infinity(), f'y_{i}_{j}'))
        y.append(y_i)

    # Objective function
    objective = solver.Objective()
    for i in range(num_centers):
        objective.SetCoefficient(x[i], opening_costs[i])
    for i in range(num_centers):
        for j in range(num_stores):
            objective.SetCoefficient(y[i][j], transport_costs[i][j])
    objective.SetMinimization()

    # Constraints: for each store j, sum y[i][j] = demand[j]
    for j in range(num_stores):
        constraint = solver.Constraint(demand[j], demand[j])
        for i in range(num_centers):
            constraint.SetCoefficient(y[i][j], 1)

    # Constraints: for each center i, sum y[i][j] <= capacity[i] * x[i]
    for i in range(num_centers):
        constraint = solver.Constraint(-solver.infinity(), 0)
        for j in range(num_stores):
            constraint.SetCoefficient(y[i][j], 1)
        constraint.SetCoefficient(x[i], -capacity[i])

    # Solve
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(f"{objective.Value()}")
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

Wait, but the code for the capacity constraints is not correct. Because the constraint is sum(y[i][j]) <= capacity[i] * x[i]. 

The way I wrote it before is:

constraint = solver.Constraint(-solver.infinity(), 0)
for j in range(num_stores):
    constraint.SetCoefficient(y[i][j], 1)
constraint.SetCoefficient(x[i], -capacity[i])

But this is equivalent to sum(y[i][j]) - capacity[i] * x[i] <= 0, which is sum(y[i][j]) <= capacity[i] * x[i]. 

Yes. 

But in the code, the constraint is set to have lower bound -infinity and upper bound 0. So that's correct. 

But let me check for a specific example. Suppose capacity[i] is 1000, x[i] is 1. Then the constraint sum(y[i][j]) <= 1000 * 1 = 1000. 

If x[i] is 0, then sum(y[i][j]) must be <= 0, which implies sum(y[i][j]) = 0. 

Yes. 

So that's correct. 

Now, testing this code. However, since the problem is a MIP, the code may take some time to solve, but given that the number of variables is manageable (8 centers, 8 stores: 8 binary variables and 8*8=64 continuous variables, total of 72 variables). The constraints are 8 (for stores) + 8 (for centers) = 16 constraints. 

But the code is correct. 

Now, what about the data? Let me check the numbers again. 

For example, the demand for store 1 is 695 units. 

Now, the code should compute the optimal solution. 

But since I can't run the code here, I need to make sure that the code is correct. 

Another thing: the transport costs are per unit. So the code correctly multiplies the y_ij (units) by the cost per unit. 

Yes. 

Potential issues:

- The code uses the solver SCIP. But in some environments, the SCIP solver might not be available. However, the problem says to use SCIP, so assuming that it is available.

- The code uses the correct indices for the variables.

Another thing: the objective is to minimize the total cost. The code sets that correctly. 

So, this code should solve the problem. 

But the problem says that the program should print only the optimal objective value, or "No Best Solution". 

Now, in the code, after solving, if the status is not OPTIMAL, it prints "No Best Solution". 

But what if the problem is unbounded? For example, if the problem allows for negative costs. But in this case, all costs are positive, so the problem is bounded. So the only possible status that is not optimal is infeasible. 

But the code checks for status == OPTIMAL. 

So, the code should work. 

Therefore, the final code is as written above.

## THINK code
```python
import sys
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("Solver not available")
        return

    num_centers = 8
    num_stores = 8

    opening_costs = [151000, 192000, 114000, 171000, 160000, 120000, 182000, 186000]
    transport_costs = [
        [3, 3, 5, 4, 3, 5, 2, 4],  # Center 1 (0)
        [2, 4, 5, 1, 4, 2, 5, 4],  # Center 2 (1)
        [1, 1, 3, 3, 2, 4, 4, 3],  # Center 3 (2)
        [4, 4, 1, 3, 5, 3, 5, 1],  # Center 4 (3)
        [2, 4, 1, 4, 2, 2, 1, 2],  # Center 5 (4)
        [5, 2, 4, 4, 4, 4, 5, 3],  # Center 6 (5)
        [1, 4, 2, 4, 2, 2, 4, 5],  # Center 7 (6)
        [2, 2, 4, 2, 2, 4, 4, 1],  # Center 8 (7)
    ]
    demand = [695, 737, 452, 616, 587, 779, 892, 440]
    capacity = [1980, 814, 864, 1320, 1952, 1447, 1886, 1962]

    # Variables
    x = [solver.IntVar(0, 1, f'x_{i}') for i in range(num_centers)]
    y = []
    for i in range(num_centers):
        y_i = []
        for j in range(num_stores):
            y_i.append(solver.NumVar(0, solver.infinity(), f'y_{i}_{j}'))
        y.append(y_i)

    # Objective function
    objective = solver.Objective()
    for i in range(num_centers):
        objective.SetCoefficient(x[i], opening_costs[i])
    for i in range(num_centers):
        for j in range(num_stores):
            objective.SetCoefficient(y[i][j], transport_costs[i][j])
    objective.SetMinimization()

    # Constraints: for each store j, sum y[i][j] = demand[j]
    for j in range(num_stores):
        constraint = solver.Constraint(demand[j], demand[j])
        for i in range(num_centers):
            constraint.SetCoefficient(y[i][j], 1)

    # Constraints: for each center i, sum y[i][j] <= capacity[i] * x[i]
    for i in range(num_centers):
        constraint = solver.Constraint(-solver.infinity(), 0)
        for j in range(num_stores):
            constraint.SetCoefficient(y[i][j], 1)
        constraint.SetCoefficient(x[i], -capacity[i])

    # Solve
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(f"{objective.Value()}")
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```
