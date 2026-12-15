# q8b mamo_complex-160 seed 1 (mamo) group FIXED
gold 394198.0 | CHEAP answer 4778.0 | THINK answer 394198.0

## Problem
The nationwide retail chain, MarketHub, is in the process of restructuring its distribution network to efficiently cater to the demands of its five retail stores spread across different regions. The strategic decision involves selecting from eight potential distribution centers, each with its unique operational costs and capacities. The goal is to ensure that each retail store's demand is met with the lowest possible total cost, a comprehensive figure that includes the opening costs of the distribution centers and the transportation costs of the goods.

Given Data:
- Number of Potential Distribution Centers: 8
- Number of Retail Stores Needing Supply: 5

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
- From Center 1: $3 to Store 1, $3 to Store 2, $5 to Store 3, $4 to Store 4, $3 to Store 5
- From Center 2: $5 to Store 1, $2 to Store 2, $4 to Store 3, $2 to Store 4, $4 to Store 5
- From Center 3: $5 to Store 1, $1 to Store 2, $4 to Store 3, $2 to Store 4, $5 to Store 5
- From Center 4: $4 to Store 1, $1 to Store 2, $1 to Store 3, $3 to Store 4, $3 to Store 5
- From Center 5: $2 to Store 1, $4 to Store 2, $4 to Store 3, $3 to Store 4, $4 to Store 5
- From Center 6: $4 to Store 1, $1 to Store 2, $3 to Store 3, $5 to Store 4, $3 to Store 5
- From Center 7: $5 to Store 1, $1 to Store 2, $2 to Store 3, $4 to Store 4, $1 to Store 5
- From Center 8: $4 to Store 1, $2 to Store 2, $2 to Store 3, $1 to Store 4, $2 to Store 5

Demand of Each Retail Store (in units):
- Store 1: 964 units
- Store 2: 739 units
- Store 3: 491 units
- Store 4: 766 units
- Store 5: 854 units

Supply Capacity of Each Distribution Center (in units):
- Center 1: 1308 units
- Center 2: 1575 units
- Center 3: 834 units
- Center 4: 1005 units
- Center 5: 1904 units
- Center 6: 1825 units
- Center 7: 1821 units
- Center 8: 1365 units

MarketHub aims to optimize the balance between maintaining an efficient supply chain and minimizing costs. The challenge is to select the right combination of distribution centers to open and manage the flow of goods to the stores in a way that meets all the demand while keeping both opening and transportation costs as low as possible.

Question:
What is the optimal total cost for MarketHub to open distribution centers and transport goods to fully satisfy the demands of all five retail stores, including both the opening costs of the centers and the transportation costs of supplying the stores?

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    # Define data
    num_centers = 8
    num_stores = 5

    # Opening costs for each distribution center
    opening_costs = [151000, 192000, 114000, 171000, 160000, 120000, 182000, 186000]
    
    # Transportation cost per unit from each center to each store
    transportation_costs = [
        [3, 3, 5, 4, 3],   # Center 1
        [5, 2, 4, 2, 4],   # Center 2
        [5, 1, 4, 2, 5],   # Center 3
        [4, 1, 1, 3, 3],   # Center 4
        [2, 4, 4, 3, 4],   # Center 5
        [4, 1, 3, 5, 3],   # Center 6
        [5, 1, 2, 4, 1],   # Center 7
        [4, 2, 2, 1, 2]    # Center 8
    ]
    
    # Demand of each retail store
    demand = [964, 739, 491, 766, 854]
    
    # Supply capacity of each distribution center
    capacities = [1308, 1575, 834, 1005, 1904, 1825, 1821, 1365]

    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Decision variables
    # x[i] = 1 if we open center i, 0 otherwise
    x = [solver.IntVar(0, 1, f'open_{i}') for i in range(num_centers)]
    
    # y[i][j] = amount shipped from center i to store j
    y = [[solver.NumVar(0, capacities[i], f'ship_{i}_{j}') for j in range(num_stores)] for i in range(num_centers)]

    # Objective: minimize total cost = sum(opening costs) + sum(transportation costs)
    objective = solver.Objective()
    for i in range(num_centers):
        objective.SetCoefficient(x[i], opening_costs[i])
        for j in range(num_stores):
            objective.SetCoefficient(y[i][j], transportation_costs[i][j])
    objective.SetMinimization()

    # Constraints
    # 1. Each store's demand must be met
    for j in range(num_stores):
        constraint = solver.Constraint(demand[j], demand[j])
        for i in range(num_centers):
            constraint.SetCoefficient(y[i][j], 1)
    
    # 2. Each center's supply cannot exceed its capacity
    for i in range(num_centers):
        constraint = solver.Constraint(0, capacities[i])
        for j in range(num_stores):
            constraint.SetCoefficient(y[i][j], 1)

    # Solve the problem
    result_status = solver.Solve()

    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
    else:
        # Compute total cost
        total_cost = 0
        for i in range(num_centers):
            total_cost += x[i].solution_value() * opening_costs[i]
            for j in range(num_stores):
                total_cost += y[i][j].solution_value() * transportation_costs[i][j]
        print(f"{total_cost:.2f}")

if __name__ == '__main__':
    main()

```

## THINK reasoning (5002 tokens)
Okay, let's tackle this problem. So, MarketHub needs to decide which distribution centers to open and how to transport goods to their stores to minimize total costs. The problem is a classic facility location problem with transportation costs. 

First, I need to model this as a linear program. Let me think about the variables. 

We have binary variables for each distribution center indicating whether it's opened or not. Let's call that x_i for center i. Then, for each store j and center i, we need a variable y_ij representing the amount of goods transported from center i to store j. 

The objective function is the sum of the opening costs of the centers (x_i multiplied by their cost) plus the sum of the transportation costs for each unit transported (y_ij multiplied by the transportation cost from i to j). 

Constraints: 

1. For each store j, the total supply from all centers must meet the demand. So sum over all i of y_ij = demand_j for each store j. 

2. For each center i, if it's opened (x_i = 1), then the total amount transported from it can't exceed its capacity. So sum over all j of y_ij ≤ capacity_i * x_i. 

3. Also, since y_ij can't be negative, they must be ≥ 0. 

Wait, but in linear programming, variables can be non-negative. So y_ij ≥ 0. 

But since the problem is about selecting centers, we need to model the capacity constraint properly. If a center is not opened (x_i=0), then the sum of y_ij for that center must be zero. But since x_i is binary, the capacity constraint would be sum y_ij ≤ capacity_i * x_i. That way, if x_i is 0, the sum y_ij must be 0. 

So, the constraints are:

For each store j: sum_i y_ij = demand_j

For each center i: sum_j y_ij ≤ capacity_i * x_i

And x_i ∈ {0,1} for all i.

But since the problem is to minimize the total cost, which includes both opening and transportation costs, this seems correct.

Now, how to implement this in OR-Tools with SCIP. 

First, I need to import the necessary modules. The user mentioned using pywraplp and SCIP. So, the solver is SCIP. 

Let me outline the steps:

1. Create the solver. 

2. Define variables: x_i (binary) for each of the 8 centers. 

3. Define variables y_ij for each center i and store j (5 stores). 

4. Set up the objective function: sum(opening_cost[i] * x_i) + sum(transportation_cost[i][j] * y_ij for all i and j)

5. Add constraints for each store's demand. 

6. Add constraints for each center's capacity. 

Then, solve the problem and output the optimal cost.

But wait, the problem has 8 centers and 5 stores. So the y variables are 8*5=40 variables. 

Now, for the code structure:

First, I'll need to read the data. Let's list all the data:

Opening costs: list of 8 numbers.

Transportation costs: for each center, a list of 5 numbers (for each store). 

Demands: list of 5 numbers.

Capacities: list of 8 numbers.

So, in code:

We can create lists for each of these.

Then, create variables:

For x variables, each is a binary variable. 

For y variables, each is a continuous variable (non-negative).

Now, the code steps:

Import the necessary modules. 

Create the solver. 

Initialize the variables.

Set up the objective function.

Add constraints.

Then solve and output.

But wait, the OR-Tools solver may have some limitations. Let me check.

In OR-Tools, the pywraplp module allows creating variables. For the binary variables, we can set their type to INTEGER, and then set the lower and upper bounds to 0 and 1. 

For the y variables, they are continuous variables, non-negative.

So, code steps:

First, the solver:

solver = pywraplp.Solver.CreateSolver('SCIP')

Then, for each center, create a binary variable x_i.

Then, for each center i and store j, create a variable y_ij.

Then, the objective is sum(opening_cost[i] * x_i) + sum(transportation_cost[i][j] * y_ij for all i,j)

Then, for each store j, the sum over i of y_ij must equal demand[j].

For each center i, the sum over j of y_ij must be <= capacity[i] * x_i.

So, in code:

Let me think about how to loop through these.

Let me outline the code:

import the necessary modules.

Then, define the data.

Then create the variables.

Let me write the code step by step.

First, the data:

opening_costs = [151000, 192000, 114000, 171000, 160000, 120000, 182000, 186000]

transportation_costs = [
    [3,3,5,4,3],  # Center 1
    [5,2,4,2,4],  # Center 2
    [5,1,4,2,5],  # Center 3
    [4,1,1,3,3],  # Center 4
    [2,4,4,3,4],  # Center 5
    [4,1,3,5,3],  # Center 6
    [5,1,2,4,1],  # Center 7
    [4,2,2,1,2],  # Center 8
]

demands = [964, 739, 491, 766, 854]

capacities = [1308, 1575, 834, 1005, 1904, 1825, 1821, 1365]

Then, create the solver.

solver = pywraplp.Solver.CreateSolver('SCIP')

Then, create variables for x (binary) and y (continuous).

num_centers = 8
num_stores = 5

x = [solver.IntVar(0, 1, f'x_{i}') for i in range(num_centers)]

y = [[solver.NumVar(0, solver.infinity(), f'y_{i}_{j}') for j in range(num_stores)] for i in range(num_centers)]

Then, the objective function.

objective_terms = []
for i in range(num_centers):
    objective_terms.append(opening_costs[i] * x[i])

for i in range(num_centers):
    for j in range(num_stores):
        objective_terms.append(transportation_costs[i][j] * y[i][j])

objective = solver.Objective()
objective.SetType(solver.LINEAR)
for term in objective_terms:
    objective.SetCoefficient(term, 1)
objective.SetMinimization()

Wait, no. Wait, the objective is the sum of all the terms. So perhaps better to build the objective as:

objective = solver.Objective()
for i in range(num_centers):
    objective.SetCoefficient(x[i], opening_costs[i])
for i in range(num_centers):
    for j in range(num_stores):
        objective.SetCoefficient(y[i][j], transportation_costs[i][j])

But the way to do this is to loop through each term. 

Alternatively, the code could be written as:

for i in range(num_centers):
    objective.MutateCoefficient(x[i], opening_costs[i])
for i in range(num_centers):
    for j in range(num_stores):
        objective.MutateCoefficient(y[i][j], transportation_costs[i][j])

But in OR-Tools, the objective is created as a linear objective, and coefficients are set via SetCoefficient or MutateCoefficient. 

But in the code, I need to make sure that the objective is correctly set. 

Once that's done, then the constraints.

For each store j, sum over all centers i of y[i][j] equals demand[j].

For j in 0 to 4:

constraint = solver.Constraint(demands[j], demands[j])
for i in range(num_centers):
    constraint.SetCoefficient(y[i][j], 1)

Similarly, for each center i, sum over j of y[i][j] <= capacities[i] * x[i]

So, for each center i:

constraint = solver.Constraint(0, capacities[i])
for j in range(num_stores):
    constraint.SetCoefficient(y[i][j], 1)
constraint.SetCoefficient(x[i], -capacities[i]) ? Wait, no. Wait, the constraint is sum_j y_ij <= capacity_i * x_i. 

Which can be written as sum_j y_ij - capacity_i * x_i <= 0. 

So, the constraint is sum_j y_ij - capacity_i * x_i <= 0. 

But in OR-Tools, the way to add this is to create a constraint with the left-hand side being sum_j y_ij - capacity_i * x_i, which is <= 0. 

So, for each center i:

constraint = solver.Constraint(-solver.infinity(), 0)
for j in range(num_stores):
    constraint.SetCoefficient(y[i][j], 1)
constraint.SetCoefficient(x[i], -capacities[i])

Wait, no. Let me think again. The constraint is sum_j y_ij <= capacity_i * x_i. 

Which can be written as sum_j y_ij - capacity_i * x_i <= 0. 

So, the left-hand side is sum_j y_ij - capacity_i * x_i. 

So, the constraint is sum_j y_ij - capacity_i * x_i <= 0. 

Thus, in OR-Tools, we can create a constraint with upper bound 0, and add coefficients for each term. 

So, for each i:

constraint = solver.Constraint(-solver.infinity(), 0)
for j in range(num_stores):
    constraint.SetCoefficient(y[i][j], 1)
constraint.SetCoefficient(x[i], -capacities[i])

Wait, but the coefficient for x[i] is -capacity_i. Because sum_j y_ij - capacity_i * x_i <= 0. 

Yes. So, that's how to model the capacity constraints.

So, putting all together.

Once all constraints are added, solve the problem.

Then, check if the solution is feasible. If it is, output the objective value. Else, output "No Best Solution".

But how to check if the solution is feasible? Well, if the solver returns a solution status of OPTIMAL, then it's feasible. Otherwise, if it's INFEASIBLE or UNBOUNDED, then we need to print "No Best Solution".

Wait, but the problem is to find the optimal solution. So, if the problem is infeasible, then there's no solution. So, in that case, output "No Best Solution".

So, in the code:

status = solver.Solve()

if status == pywraplp.Solver.OPTIMAL:
    print(solver.Objective().Value())
else:
    print("No Best Solution")

But wait, what about unbounded? For example, if the problem is unbounded, then the solver would return UNBOUNDED. So, in that case, also print "No Best Solution".

So, the code would check if the status is not OPTIMAL, then print the message.

But in this problem, is there a possibility of unbounded? Well, the problem is to meet the demands. The constraints ensure that the sum of y_ij for each store is equal to the demand. So, the problem is feasible if the total capacity of the centers is sufficient to meet the total demand. 

Wait, but if the sum of the capacities of all centers is less than the total demand, then the problem is infeasible. So, the code needs to check that. 

But the problem says that MarketHub is restructuring, so perhaps the capacities are sufficient. However, in the code, we should not assume that. So, the code must check the status.

But let's proceed.

Now, let's code all this.

But wait, in the code, the variables are created. Let me check if the code is correct.

Now, in Python, the code would be:

import sys
from ortools.linear_solver import pywraplp

def main():
    opening_costs = [151000, 192000, 114000, 171000, 160000, 120000, 182000, 186000]
    transportation_costs = [
        [3,3,5,4,3],  # Center 1
        [5,2,4,2,4],  # Center 2
        [5,1,4,2,5],  # Center 3
        [4,1,1,3,3],  # Center 4
        [2,4,4,3,4],  # Center 5
        [4,1,3,5,3],  # Center 6
        [5,1,2,4,1],  # Center 7
        [4,2,2,1,2],  # Center 8
    ]
    demands = [964, 739, 491, 766, 854]
    capacities = [1308, 1575, 834, 1005, 1904, 1825, 1821, 1365]

    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("Solver not available.")
        return

    num_centers = len(opening_costs)
    num_stores = len(demands)

    # Create variables for x (binary) and y (continuous)
    x = [solver.IntVar(0, 1, f'x_{i}') for i in range(num_centers)]
    y = [[solver.NumVar(0, solver.infinity(), f'y_{i}_{j}') for j in range(num_stores)] for i in range(num_centers)]

    # Objective function
    objective = solver.Objective()
    for i in range(num_centers):
        objective.SetCoefficient(x[i], opening_costs[i])
    for i in range(num_centers):
        for j in range(num_stores):
            objective.SetCoefficient(y[i][j], transportation_costs[i][j])
    objective.SetMinimization()

    # Constraints for store demand
    for j in range(num_stores):
        constraint = solver.Constraint(demands[j], demands[j])
        for i in range(num_centers):
            constraint.SetCoefficient(y[i][j], 1)

    # Constraints for center capacity
    for i in range(num_centers):
        constraint = solver.Constraint(0, capacities[i])
        for j in range(num_stores):
            constraint.SetCoefficient(y[i][j], 1)
        constraint.SetCoefficient(x[i], -capacities[i])

    # Solve
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(f"{objective.Value():.2f}")
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

Wait, but in the capacity constraints, the code is creating a constraint with upper bound capacities[i], but the left-hand side is sum y_ij - capacities[i] * x_i. Wait, no. Wait, the constraint is sum y_ij <= capacities[i] * x_i. 

But in the code, the constraint is set to have upper bound capacities[i], but that's not correct. Because the code for the capacity constraint is:

constraint = solver.Constraint(0, capacities[i])

But that would be for sum y_ij <= capacities[i], but that's not correct. Wait, no. Let me re-express the constraint.

The correct constraint is sum_j y_ij <= capacities[i] * x_i.

So, sum_j y_ij - capacities[i] * x_i <= 0. 

So, the left-hand side is sum_j y_ij - capacities[i] * x_i. 

So, the constraint is that this expression is <= 0. 

But in the code, the current setup is:

constraint = solver.Constraint(0, capacities[i])

But that would be for sum_j y_ij <= capacities[i], which is not correct. 

Wait, no. The code for the capacity constraint is:

constraint = solver.Constraint(0, capacities[i])

But that would be sum_j y_ij <= capacities[i], but that's not right. Because the actual constraint is sum_j y_ij <= capacities[i] * x_i. 

Ah, here's a mistake. 

The code for the capacity constraint is wrong. 

So, the correct way to model sum_j y_ij <= capacities[i] * x_i is to create a constraint that sum_j y_ij - capacities[i] * x_i <= 0. 

So, the code should be:

for each center i:

constraint = solver.Constraint(-solver.infinity(), 0)

for j in range(num_stores):

    constraint.SetCoefficient(y[i][j], 1)

constraint.SetCoefficient(x[i], -capacities[i])

Because the left-hand side is sum_j y_ij - capacities[i] * x_i, which must be <= 0. 

But in the previous code, the constraint was set to have upper bound capacities[i], which is incorrect. 

So, the code for the capacity constraints was wrong. 

This is a critical error. So, the code needs to be fixed.

So, the correct code for the capacity constraints is:

for i in range(num_centers):
    constraint = solver.Constraint(-solver.infinity(), 0)
    for j in range(num_stores):
        constraint.SetCoefficient(y[i][j], 1)
    constraint.SetCoefficient(x[i], -capacities[i])

But wait, the constraint is sum_j y_ij - capacities[i] * x_i <= 0. 

So, the left-hand side is sum_j y_ij - capacities[i] * x_i. 

Thus, the constraint is that this expression is <= 0. 

In OR-Tools, the constraint is created with a lower bound and upper bound. So, the lower bound is -infinity and upper bound is 0. 

Yes. 

So, in the code, the previous code for the capacity constraints was wrong. So, that's a mistake. 

So, the code needs to be adjusted. 

Let me correct that part.

So, in the code, the capacity constraints should be:

for i in range(num_centers):
    constraint = solver.Constraint(-solver.infinity(), 0)
    for j in range(num_stores):
        constraint.SetCoefficient(y[i][j], 1)
    constraint.SetCoefficient(x[i], -capacities[i])

This way, the constraint sum_j y_ij - capacities[i] * x_i <= 0 is enforced. 

This is crucial for the code to be correct. 

So, that's a correction. 

Another possible mistake is in the objective function. 

Let me check the code again. 

The objective is sum(opening_costs[i] * x_i) + sum(transportation_costs[i][j] * y_ij for all i,j). 

Yes, the code sets the coefficients for x and y correctly. 

Another possible mistake is the use of solver.infinity() for the y variables. 

But the y variables are allowed to be any non-negative value, so the upper bound is infinity, which is correct. 

Now, let me think about the total demand. 

Total demand is sum(demands) = 964 + 739 + 491 + 766 + 854 = let's calculate:

964 + 739 = 1703 

1703 + 491 = 2194 

2194 + 766 = 2960 

2960 + 854 = 3814 units. 

Total capacity of all centers is sum(capacities) = 

1308 + 1575 = 2883 

+ 834 = 3717 

+ 1005 = 4722 

+ 1904 = 6626 

+ 1825 = 8451 

+ 1821 = 10272 

+ 1365 = 11637. 

Which is way larger than 3814. So, there's enough capacity. So the problem is feasible. 

So, the code should find a solution. 

Another thing to check is that the variables are correctly defined. 

Now, the code should be fixed with the capacity constraints. 

Let me re-code that part.

So, in the code:

    # Constraints for center capacity
    for i in range(num_centers):
        constraint = solver.Constraint(-solver.infinity(), 0)
        for j in range(num_stores):
            constraint.SetCoefficient(y[i][j], 1)
        constraint.SetCoefficient(x[i], -capacities[i])

Yes. 

Now, the code should work. 

Another possible issue is that the solver might take a long time. But given that the problem is small (8 centers, 5 stores, 40 variables), it's manageable. 

Another thing: the transportation costs are per unit, and the variables y_ij are in units. So the product is correct. 

Now, let me think about the output. The problem says to print only the optimal objective value. 

But in the code, the objective is printed with two decimal places. However, the problem says to print the exact value, but the actual value may have decimal points. 

But in the code, the opening costs are in dollars, and transportation costs are in dollars per unit. So the total cost is in dollars. 

But since all the variables are integers (the y_ij is in units, which are integers?), but the code allows them to be real numbers. Wait, the problem says that the demand is in units, and the capacity is in units. So, the variables y_ij can be real numbers? But since the demand is integer, and the sum of y_ij for each store must equal the demand, which is integer. 

But in reality, the y_ij must be integers. However, the problem may allow fractional units. But the problem does not specify that the transportation must be integer. So, the code allows y_ij to be real numbers. 

But the problem may have an optimal solution with fractional y_ij. However, the code uses continuous variables. 

But since the problem is to minimize cost, and the transportation cost is per unit, it's possible that the optimal solution uses fractional units. However, the problem may not require integer y_ij. 

So, the code is correct as is. 

So, the code should work. 

Now, testing the code. 

But since I can't run it right now, I'll proceed. 

Another thing: the code uses SCIP as the solver, which is correct. 

So, the final code should be as follows, with the corrected capacity constraints.

## THINK code
```python
import sys
from ortools.linear_solver import pywraplp

def main():
    opening_costs = [151000, 192000, 114000, 171000, 160000, 120000, 182000, 186000]
    transportation_costs = [
        [3,3,5,4,3],  # Center 1
        [5,2,4,2,4],  # Center 2
        [5,1,4,2,5],  # Center 3
        [4,1,1,3,3],  # Center 4
        [2,4,4,3,4],  # Center 5
        [4,1,3,5,3],  # Center 6
        [5,1,2,4,1],  # Center 7
        [4,2,2,1,2],  # Center 8
    ]
    demands = [964, 739, 491, 766, 854]
    capacities = [1308, 1575, 834, 1005, 1904, 1825, 1821, 1365]

    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("Solver not available.")
        return

    num_centers = len(opening_costs)
    num_stores = len(demands)

    # Create variables for x (binary) and y (continuous)
    x = [solver.IntVar(0, 1, f'x_{i}') for i in range(num_centers)]
    y = [[solver.NumVar(0, solver.infinity(), f'y_{i}_{j}') for j in range(num_stores)] for i in range(num_centers)]

    # Objective function
    objective = solver.Objective()
    for i in range(num_centers):
        objective.SetCoefficient(x[i], opening_costs[i])
    for i in range(num_centers):
        for j in range(num_stores):
            objective.SetCoefficient(y[i][j], transportation_costs[i][j])
    objective.SetMinimization()

    # Constraints for store demand
    for j in range(num_stores):
        constraint = solver.Constraint(demands[j], demands[j])
        for i in range(num_centers):
            constraint.SetCoefficient(y[i][j], 1)

    # Constraints for center capacity
    for i in range(num_centers):
        constraint = solver.Constraint(-solver.infinity(), 0)
        for j in range(num_stores):
            constraint.SetCoefficient(y[i][j], 1)
        constraint.SetCoefficient(x[i], -capacities[i])

    # Solve
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(f"{objective.Value():.2f}")
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```
