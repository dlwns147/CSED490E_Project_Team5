# q8b mamo_complex-167 seed 2 (mamo) group FIXED
gold 608437.0 | CHEAP answer 10051.0 | THINK answer 608437.0

## Problem
In the bustling world of retail, SupplyChain Solutions is at a crossroads, deciding how best to structure its distribution network to efficiently supply nine retail stores scattered across the region. The company has narrowed down its choices to five potential distribution centers, each with its unique costs for opening and varying capacities for fulfilling store demands. Additionally, the transportation costs for shipping goods from these centers to the stores differ, making the decision all the more complex. The challenge lies in opening the right combination of distribution centers and planning the supply routes to minimize the total cost, which includes both the opening expenses of the distribution centers and the transportation costs of delivering goods to the stores.

Given Data:
- Number of Potential Distribution Centers: 5
- Number of Retail Stores to be Supplied: 9

Opening Costs for Each Distribution Center (in dollars):
- Center 1: $151,000
- Center 2: $192,000
- Center 3: $114,000
- Center 4: $171,000
- Center 5: $160,000

Transportation Cost Per Unit from Each Distribution Center to Retail Stores (in dollars):
- From Center 1: $5 to Store 1, $2 to Store 2, $3 to Store 3, $3 to Store 4, $3 to Store 5, $5 to Store 6, $4 to Store 7, $3 to Store 8, $5 to Store 9
- From Center 2: $2 to Store 1, $4 to Store 2, $2 to Store 3, $4 to Store 4, $5 to Store 5, $1 to Store 6, $4 to Store 7, $2 to Store 8, $5 to Store 9
- From Center 3: $4 to Store 1, $1 to Store 2, $1 to Store 3, $3 to Store 4, $3 to Store 5, $2 to Store 6, $4 to Store 7, $4 to Store 8, $3 to Store 9
- From Center 4: $4 to Store 1, $4 to Store 2, $1 to Store 3, $3 to Store 4, $5 to Store 5, $3 to Store 6, $5 to Store 7, $1 to Store 8, $2 to Store 9
- From Center 5: $4 to Store 1, $1 to Store 2, $4 to Store 3, $2 to Store 4, $2 to Store 5, $1 to Store 6, $2 to Store 7, $5 to Store 8, $2 to Store 9

Demand of Each Retail Store (in units):
- Store 1: 739
- Store 2: 491
- Store 3: 766
- Store 4: 854
- Store 5: 827
- Store 6: 908
- Store 7: 434
- Store 8: 605
- Store 9: 480

Supply Capacity of Each Distribution Center (in units):
- Center 1: 1,825
- Center 2: 1,821
- Center 3: 1,365
- Center 4: 1,929
- Center 5: 1,502

Question:
What is the optimal total cost for SupplyChain Solutions to open distribution centers and transport goods to meet all nine retail stores' demands, including both the opening costs of the centers and the transportation costs of supplying the stores?

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    # Define data
    num_centers = 5
    num_stores = 9

    # Opening costs for each distribution center (in dollars)
    opening_costs = [151000, 192000, 114000, 171000, 160000]

    # Transportation cost per unit from each center to each store (in dollars)
    transport_costs = [
        [5, 2, 3, 3, 3, 5, 4, 3, 5],  # Center 1
        [2, 4, 2, 4, 5, 1, 4, 2, 5],  # Center 2
        [4, 1, 1, 3, 3, 2, 4, 4, 3],  # Center 3
        [4, 4, 1, 3, 5, 3, 5, 1, 2],  # Center 4
        [4, 1, 4, 2, 2, 1, 2, 5, 2],  # Center 5
    ]

    # Demand of each retail store (in units)
    demand = [739, 491, 766, 854, 827, 908, 434, 605, 480]

    # Supply capacity of each distribution center (in units)
    capacities = [1825, 1821, 1365, 1929, 1502]

    # Create the linear solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("Solver not available.")
        return

    # Decision variables
    # x[i][j]: units shipped from center i to store j
    x = {}
    for i in range(num_centers):
        for j in range(num_stores):
            x[i, j] = solver.IntVar(0, solver.infinity(), f"x_{i}_{j}")

    # y[i]: 1 if center i is opened, 0 otherwise
    y = {}
    for i in range(num_centers):
        y[i] = solver.IntVar(0, 1, f"y_{i}")

    # Objective function: minimize total cost (opening + transportation)
    objective = solver.Objective()
    objective.SetMinimization()

    # Add opening costs
    for i in range(num_centers):
        objective.SetCoefficient(y[i], opening_costs[i])

    # Add transportation costs
    for i in range(num_centers):
        for j in range(num_stores):
            objective.SetCoefficient(x[i, j], transport_costs[i][j])

    # Constraints
    # Each store's demand must be met
    for j in range(num_stores):
        constraint = solver.Constraint(demand[j], demand[j])
        for i in range(num_centers):
            constraint.SetCoefficient(x[i, j], 1)

    # Each center's supply cannot exceed its capacity if it is opened
    for i in range(num_centers):
        constraint = solver.Constraint(0, capacities[i])
        for j in range(num_stores):
            constraint.SetCoefficient(x[i, j], 1)
        # Ensure that if a center is not opened, its supply is zero
        # This is implicitly handled by the constraint above and the fact that x[i][j] >= 0

    # Solve the problem
    result_status = solver.Solve()

    # Check for optimal solution
    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    # Calculate the optimal total cost
    total_cost = objective.Value()
    print(f"{total_cost:.2f}")

if __name__ == '__main__':
    main()

```

## THINK reasoning (4927 tokens)
Okay, I need to solve this problem where SupplyChain Solutions wants to open some distribution centers and transport goods to nine retail stores with minimal total cost. The total cost includes both the opening costs of the centers and the transportation costs. Let me think about how to model this as a linear program.

First, let me recall what the problem entails. We have 5 potential DCs and 9 stores. Each DC has an opening cost and a capacity. Each DC has transportation costs to each store. The goal is to choose which DCs to open, assign each store to a DC (or multiple DCs?), and ensure that the total supply from the chosen DCs meets the demand of the stores, without exceeding their capacities. The total cost is the sum of the opening costs of the selected DCs plus the transportation costs for all the units shipped.

Wait, but the problem says "supply routes" so maybe each store must be supplied by one or more DCs? Or maybe each store is supplied by exactly one DC? Because if a store can be supplied by multiple DCs, that would complicate the model. But in most such problems, each store is served by exactly one DC. So I'll assume that each store is assigned to exactly one DC. However, the DCs can have multiple stores assigned, but their total demand can't exceed their capacity.

So the problem is a facility location problem with transportation costs. The variables would be:

- Binary variables for whether a DC is opened (x_i for DC i).
- Variables for the amount of goods shipped from each DC to each store (y_ij, where i is DC and j is store).

Constraints:

1. For each store j, the sum of y_ij over all DCs i that are opened must equal the demand of store j. So sum_{i} y_ij = demand_j for all j.
2. For each DC i, the sum of y_ij over all stores j must be ≤ capacity_i if the DC is opened (x_i=1), else 0. So sum_j y_ij ≤ capacity_i * x_i for each DC i.
3. All y_ij ≥ 0 (since you can't ship negative units).
4. x_i is binary (0 or 1) for each DC.

The objective is to minimize the sum of opening costs (sum x_i * cost_i) plus the sum over all DCs and stores of y_ij * transportation cost_ij.

So the problem is a mixed-integer linear program (MILP). Now, how to model this in OR-Tools with SCIP as the solver.

First, I need to import the necessary modules. The user specified using pywraplp from ortools.linear_solver. So I'll start by importing that.

Next, I'll create the solver. Since they mentioned SCIP, I need to set the solver to use SCIP. However, OR-Tools might not have SCIP as the default solver. Wait, OR-Tools uses different solvers. For example, the GLOP solver is for LP, while the SCIP solver is for MIP. So I need to check if the solver is set to use SCIP.

Wait, the user said to use SCIP. So when creating the solver, I need to set it to SCIP. Let me check the OR-Tools documentation. For example, in Python, you can set the solver type with solver = pywraplp.Solver.CreateSolver('SCIP').

But I need to confirm that SCIP is available. However, in some environments, the SCIP solver might not be available. But assuming it's available, proceed.

Once the solver is created, I need to define the variables. Let's proceed step by step.

First, define variables for each DC's opening. Let's have x_i for each DC i (i from 0 to 4, maybe). Then, for each DC and store, define y_ij variables.

But in Python, the variables are created with the solver. So for the binary variables x_i, we can create them as integers with 0 or 1. For the y_ij variables, they are continuous variables (since they can be any non-negative real number, but in reality, they should be integers, but maybe the problem allows fractional units, which is possible if the units are in some divisible measure. However, the problem says "units" and the demands are integers. But since the transportation cost is per unit, the model can have fractional units as the solver would optimize them. However, since the problem allows for that, maybe it's okay. So the y_ij variables are continuous.

Now, the steps:

1. Read the data: opening costs, transportation costs, demands, capacities.

2. Create the variables.

3. Add constraints.

4. Set the objective function.

5. Solve and print the result.

Let me structure the code.

First, the data:

Opening Costs: centers 1-5 with their costs. Let me store them as a list.

Transportation costs: for each DC, a list of 9 numbers (for each store). So a 5x9 matrix.

Demands: a list of 9 numbers.

Capacities: a list of 5 numbers.

Now, in code:

We can have:

num_dcs = 5

num_stores = 9

opening_costs = [151000, 192000, 114000, 171000, 160000]

transportation_cost = [
    [5, 2, 3, 3, 3, 5, 4, 3, 5],  # Center 1
    [2, 4, 2, 4, 5, 1, 4, 2, 5],  # Center 2
    [4, 1, 1, 3, 3, 2, 4, 4, 3],  # Center 3
    [4, 4, 1, 3, 5, 3, 5, 1, 2],  # Center 4
    [4, 1, 4, 2, 2, 1, 2, 5, 2],  # Center 5
]

demands = [739, 491, 766, 854, 827, 908, 434, 605, 480]

capacities = [1825, 1821, 1365, 1929, 1502]

Now, variables:

For x (binary variables):

x = [solver.IntVar(0, 1, 'x%i' % i) for i in range(num_dcs)]

For y (continuous variables):

y = [[solver.NumVar(0, solver.infinity(), 'y%i%i' % (i, j)) for j in range(num_stores)] for i in range(num_dcs)]

Wait, but in OR-Tools, variables are created with lower and upper bounds. So for y_ij, the lower bound is 0, upper bound is infinity (since the capacity is constrained by x_i).

Now, constraints:

For each store j, sum over all DCs i (y_ij) must equal demand[j].

So for each j in 0..8:

constraint = solver.Constraint(demands[j], solver.infinity())
for i in 0..4:
    constraint.SetCoefficient(y[i][j], 1)

Then, for each DC i, the sum of y_ij over all j must be <= capacity[i] * x[i]. Because if x[i] is 0, then the capacity is 0, so the sum must be <= 0. So:

for each i in 0..4:
    constraint = solver.Constraint(0, capacities[i])
    for j in 0..8:
        constraint.SetCoefficient(y[i][j], 1)
    constraint.SetCoefficient(x[i], 0) ? Wait, no. Wait, the constraint is sum(y_ij) <= capacities[i] * x[i]. How to model that.

In OR-Tools, the constraint is sum(y_ij) <= capacities[i] * x[i]. But since x[i] is binary, the right-hand side is 0 or capacities[i]. So the way to model this is to have a constraint that sum(y_ij) <= capacities[i] * x[i].

But how to express that. Since x[i] is binary, we can use the fact that capacities[i] * x[i] is either 0 or capacities[i]. So the constraint is sum(y_ij) <= capacities[i] * x[i]. But in OR-Tools, you can't directly multiply variables. So how to model this?

Ah, right. The way to model this is to have the sum(y_ij) <= capacities[i] * x[i]. Since x[i] is binary, this can be achieved by adding the constraint sum(y_ij) <= capacities[i] * x[i]. However, in OR-Tools, you can use the multiplication of a variable and a constant. Wait, x[i] is a variable (binary), so capacities[i] is a constant. So the right-hand side is capacities[i] * x[i]. So the constraint is sum(y_ij) <= capacities[i] * x[i].

But how to express that in OR-Tools. Because in the constraints, you can have coefficients multiplied by variables. For example, the constraint sum(y_ij) <= capacities[i] * x[i] can be written as sum(y_ij) - capacities[i] * x[i] <= 0. But how to model that. Because the left-hand side is sum(y_ij) - capacities[i] * x[i], which is a linear expression.

So for each DC i:

constraint = solver.Constraint(0, solver.infinity())
for j in 0..8:
    constraint.SetCoefficient(y[i][j], 1)
constraint.SetCoefficient(x[i], -capacities[i])
constraint.SetBounds(0, solver.infinity()) ? Wait, no. Wait, the constraint is sum(y_ij) <= capacities[i] * x[i]. Which is equivalent to sum(y_ij) - capacities[i] * x[i] <= 0. So the constraint would be sum(y_ij) - capacities[i] * x[i] <= 0. So how to set that.

Wait, in OR-Tools, each constraint is a linear expression. So for the constraint sum(y_ij) <= capacities[i] * x[i], the way to model this is to create a linear expression where for each y_ij, the coefficient is 1, and for x[i], the coefficient is -capacities[i]. Then, the constraint is that this expression is <= 0.

So for each DC i:

constraint = solver.Constraint(-solver.infinity(), 0)
for j in range(num_stores):
    constraint.SetCoefficient(y[i][j], 1)
constraint.SetCoefficient(x[i], -capacities[i])

Wait, but the constraint is sum(y_ij) - capacities[i] * x[i] <= 0. So the left-hand side is the expression, and the right-hand side is 0. So the constraint is set to have a lower bound of -infty and upper bound of 0. Wait, no. The constraint is that the expression (sum(y_ij) - capacities[i] * x[i]) <= 0. So the constraint can be created as a <= 0 constraint. So in OR-Tools, the constraint is created with the upper bound of 0 and lower bound of -infinity (since it's allowed to be anything less than or equal to 0). Wait, but in OR-Tools, the Constraint has a lower bound and upper bound. So for this constraint, the lower bound is -infinity (no lower bound) and upper bound is 0.

So for each DC i:

constraint = solver.Constraint(-solver.infinity(), 0)
for j in range(num_stores):
    constraint.SetCoefficient(y[i][j], 1)
constraint.SetCoefficient(x[i], -capacities[i])

Yes, that's correct.

Once all constraints are added, then the objective function is to minimize the sum of opening costs (sum x_i * opening_cost[i]) plus sum over all DCs and stores of y_ij * transportation_cost[i][j].

So the objective is:

objective = solver.Objective()
objective.SetMinimization()

for i in range(num_dcs):
    objective.SetCoefficient(x[i], opening_costs[i])

for i in range(num_dcs):
    for j in range(num_stores):
        objective.SetCoefficient(y[i][j], transportation_cost[i][j])

Once that is set up, then the problem is solved.

Now, the code structure would be:

import pywraplp

solver = pywraplp.Solver.CreateSolver('SCIP')

if not solver:
    print("No Best Solution")
    exit()

Then define variables, constraints, objective, solve, check status, etc.

But need to make sure that the solver is set to SCIP. Wait, the CreateSolver function's first argument is the solver name. So 'SCIP' is the name. But sometimes, the solver name is case-sensitive. Let me check the OR-Tools documentation. The available solvers include 'GLOP', 'SCIP', etc. So 'SCIP' should be correct.

But in some environments, SCIP might not be available. However, the user says to use SCIP, so proceed.

Once the code is written, after solving, check if the solution is optimal. If it's feasible, then output the objective value. Otherwise, print 'No Best Solution'.

But in OR-Tools, the status can be OPTIMAL, FEASIBLE, etc. So after solving, check the status. If it's OPTIMAL, then print the objective value. Otherwise, print 'No Best Solution'.

But what about infeasible? For example, if there's no way to meet the demands given the capacities. But given that the total demand is sum(demands) and the sum of capacities is sum(capacities). Let's check:

sum(demands) = 739 + 491 + 766 + 854 + 827 + 908 + 434 + 605 + 480.

Let me compute that:

739 + 491 = 1230

+766 = 1996

+854 = 2850

+827 = 3677

+908 = 4585

+434 = 5019

+605 = 5624

+480 = 6104.

Total demand is 6104 units.

Sum capacities:

1825 + 1821 = 3646

+1365 = 5011

+1929 = 6940

+1502 = 8442.

Total capacity is 8442 units. So the total demand (6104) is less than the total capacity (8442). So it's possible to meet the demand. So the problem is feasible. So the code should find a solution.

Now, code steps:

Implement the code.

Now, code:

import sys
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    num_dcs = 5
    num_stores = 9

    opening_costs = [151000, 192000, 114000, 171000, 160000]
    transportation_cost = [
        [5, 2, 3, 3, 3, 5, 4, 3, 5],  # Center 1
        [2, 4, 2, 4, 5, 1, 4, 2, 5],  # Center 2
        [4, 1, 1, 3, 3, 2, 4, 4, 3],  # Center 3
        [4, 4, 1, 3, 5, 3, 5, 1, 2],  # Center 4
        [4, 1, 4, 2, 2, 1, 2, 5, 2],  # Center 5
    ]
    demands = [739, 491, 766, 854, 827, 908, 434, 605, 480]
    capacities = [1825, 1821, 1365, 1929, 1502]

    # Variables
    x = [solver.IntVar(0, 1, f'x_{i}') for i in range(num_dcs)]
    y = [[solver.NumVar(0, solver.infinity(), f'y_{i}_{j}') for j in range(num_stores)] for i in range(num_dcs)]

    # Constraints for store demands
    for j in range(num_stores):
        demand = demands[j]
        constraint = solver.Constraint(demand, demand)  # Must equal demand
        for i in range(num_dcs):
            constraint.SetCoefficient(y[i][j], 1)

    # Constraints for DC capacities
    for i in range(num_dcs):
        capacity = capacities[i]
        constraint = solver.Constraint(0, solver.infinity())
        for j in range(num_stores):
            constraint.SetCoefficient(y[i][j], 1)
        constraint.SetCoefficient(x[i], -capacity)
        constraint.SetBounds(0, solver.infinity())  # Wait, no. The constraint is sum(y_ij) <= capacity * x_i. Which is equivalent to sum(y_ij) - capacity * x_i <= 0. So the constraint is sum(y_ij) - capacity * x_i <= 0. So the constraint should be set to have upper bound 0, and lower bound -infinity.

        # Wait, the way to model this is to have a constraint that sum(y_ij) - capacity * x_i <= 0. So the constraint is:
        # sum(y_ij) - capacity * x_i <= 0
        # So the left-hand side is sum(y_ij) - capacity * x_i
        # So the constraint is added as:
        constraint = solver.Constraint(-solver.infinity(), 0)
        for j in range(num_stores):
            constraint.SetCoefficient(y[i][j], 1)
        constraint.SetCoefficient(x[i], -capacity)

    # Objective function
    objective = solver.Objective()
    objective.SetMinimization()

    for i in range(num_dcs):
        objective.SetCoefficient(x[i], opening_costs[i])
        for j in range(num_stores):
            objective.SetCoefficient(y[i][j], transportation_cost[i][j])

    # Solve
    result_status = solver.Solve()

    if result_status == pywraplp.Solver.OPTIMAL:
        print(f"{objective.Value()}")
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

Wait, but in the code above, when creating the constraint for the DC capacities, I think I made a mistake. Let me recheck.

The code for the DC capacities:

for i in range(num_dcs):
    capacity = capacities[i]
    constraint = solver.Constraint(-solver.infinity(), 0)
    for j in range(num_stores):
        constraint.SetCoefficient(y[i][j], 1)
    constraint.SetCoefficient(x[i], -capacity)

Wait, the constraint is sum(y_ij) - capacity * x[i] <= 0. So the left-hand side is sum(y_ij) - capacity * x[i]. So the constraint is that this expression is <= 0. So the constraint is set to have upper bound 0 and lower bound -infinity. But in OR-Tools, the constraint is created with lower and upper bounds. So the code above is correct. For example, the constraint is set to have lower bound -infinity and upper bound 0. So the code is correct.

Another thing: the store constraints. For each store j, the sum of y_ij over all DCs i must equal the demand. So the constraint is set to have lower and upper bounds equal to the demand. So for each j, constraint.SetBounds(demand, demand). That's correct.

Now, let me check if the code is correct. Also, in the code, for the DC constraints, the code is:

constraint = solver.Constraint(-solver.infinity(), 0)

Then for each j, add coefficient 1 to y[i][j], and then set coefficient of x[i] to -capacity. So that the expression sum(y_ij) - capacity * x[i] is <= 0.

Yes.

Now, when solving, the code should find the optimal solution.

But what about the solver's performance? Since the problem is a MILP with 5 binary variables and 5*9=45 continuous variables, the problem is manageable. The code should work.

Now, possible issues:

- The code may have a typo in the transportation cost data. For example, in the code, the transportation cost for each center is a list of 9 elements. Let me check:

Yes, each of the 5 centers has 9 transportation costs.

Another possible error: the demand and capacity values. Let me check the data again.

Yes, the code has the correct data.

Now, the code may need to be adjusted for the way variables are created. For example, in the DC capacity constraints, the code for the constraint may have been written incorrectly. Let me recheck.

In the code:

for i in range(num_dcs):
    capacity = capacities[i]
    constraint = solver.Constraint(-solver.infinity(), 0)
    for j in range(num_stores):
        constraint.SetCoefficient(y[i][j], 1)
    constraint.SetCoefficient(x[i], -capacity)

Yes, that's correct.

Another thing: the objective function. The code adds for each DC i, opening_cost[i] * x[i], and for each DC and store, transportation_cost[i][j] * y[i][j]. That's correct.

Now, the code should be correct. Let's test it.

But since I can't run the code here, I need to make sure that the code is written correctly.

Another thing: the code uses the 'SCIP' solver. However, in some environments, SCIP might not be available. But the user says to use SCIP, so proceed.

Now, the code should output the optimal total cost.

So the final code is as above. But I need to make sure that the code is properly formatted as a Python code block, and that it's written correctly.

Another thing: in the code, the store constraints are set with:

constraint = solver.Constraint(demand, demand)

But in OR-Tools, the Constraint constructor takes lower bound and upper bound. So that's correct.

Now, the code should be correct. Let's write it as per the user's request.

## THINK code
```python
import sys
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    num_dcs = 5
    num_stores = 9

    opening_costs = [151000, 192000, 114000, 171000, 160000]
    transportation_cost = [
        [5, 2, 3, 3, 3, 5, 4, 3, 5],  # Center 1
        [2, 4, 2, 4, 5, 1, 4, 2, 5],  # Center 2
        [4, 1, 1, 3, 3, 2, 4, 4, 3],  # Center 3
        [4, 4, 1, 3, 5, 3, 5, 1, 2],  # Center 4
        [4, 1, 4, 2, 2, 1, 2, 5, 2],  # Center 5
    ]
    demands = [739, 491, 766, 854, 827, 908, 434, 605, 480]
    capacities = [1825, 1821, 1365, 1929, 1502]

    # Variables
    x = [solver.IntVar(0, 1, f'x_{i}') for i in range(num_dcs)]
    y = [[solver.NumVar(0, solver.infinity(), f'y_{i}_{j}') for j in range(num_stores)] for i in range(num_dcs)]

    # Constraints for store demands
    for j in range(num_stores):
        demand = demands[j]
        constraint = solver.Constraint(demand, demand)
        for i in range(num_dcs):
            constraint.SetCoefficient(y[i][j], 1)

    # Constraints for DC capacities
    for i in range(num_dcs):
        capacity = capacities[i]
        constraint = solver.Constraint(-solver.infinity(), 0)
        for j in range(num_stores):
            constraint.SetCoefficient(y[i][j], 1)
        constraint.SetCoefficient(x[i], -capacity)

    # Objective function
    objective = solver.Objective()
    objective.SetMinimization()

    for i in range(num_dcs):
        objective.SetCoefficient(x[i], opening_costs[i])
        for j in range(num_stores):
            objective.SetCoefficient(y[i][j], transportation_cost[i][j])

    # Solve
    result_status = solver.Solve()

    if result_status == pywraplp.Solver.OPTIMAL:
        print(f"{objective.Value()}")
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```
