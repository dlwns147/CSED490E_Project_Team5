# q4b mamo_complex-139 seed 2 (mamo) group FIXED
gold 446011.0 | CHEAP answer 394417.64 | THINK answer 446010.9999999999

## Problem
SupplyLink, a major supplier, is looking to optimize its distribution network to ensure the efficient supply of goods to its five retail stores from a selection of five potential distribution centers. Each distribution center incurs an initial opening cost and has a limit on how much it can supply. The transportation cost of goods from these centers to the retail stores also varies. The goal is to meet the demand at each retail store at minimal total cost, which includes the opening costs of distribution centers and the transportation cost of the goods.

Given Data:
- Number of Potential Distribution Centers: 5
- Number of Retail Stores Needing Supply: 5

Opening Costs for Each Distribution Center (in dollars):
- Center 1: 151,000
- Center 2: 192,000
- Center 3: 114,000
- Center 4: 171,000
- Center 5: 160,000

Transportation Cost Per Unit from Each Distribution Center to Retail Stores (in dollars):
- From Center 1: $5 to Store 1, $2 to Store 2, $3 to Store 3, $3 to Store 4, $3 to Store 5
- From Center 2: $5 to Store 1, $4 to Store 2, $3 to Store 3, $5 to Store 4, $2 to Store 5
- From Center 3: $4 to Store 1, $2 to Store 2, $4 to Store 3, $5 to Store 4, $1 to Store 5
- From Center 4: $4 to Store 1, $2 to Store 2, $5 to Store 3, $4 to Store 4, $1 to Store 5
- From Center 5: $1 to Store 1, $3 to Store 2, $3 to Store 3, $2 to Store 4, $4 to Store 5

Demand of Each Retail Store (in units):
- Store 1: 589
- Store 2: 962
- Store 3: 966
- Store 4: 643
- Store 5: 904

Supply Capacity of Each Distribution Center (in units):
- Center 1: 1954
- Center 2: 1446
- Center 3: 820
- Center 4: 1640
- Center 5: 966

Question:
What is the minimum total cost that SupplyLink will incur to open distribution centers and transport goods in order to satisfy all retail stores' demands? This total cost includes both the opening costs of the centers and the transportation costs of supplying the stores.

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    # Problem parameters
    num_centers = 5
    num_stores = 5

    # Opening costs for each distribution center
    opening_costs = [151000, 192000, 114000, 171000, 160000]

    # Transportation costs from each center to each store
    transport_costs = [
        [5, 2, 3, 3, 3],  # Center 1
        [5, 4, 3, 5, 2],  # Center 2
        [4, 2, 4, 5, 1],  # Center 3
        [4, 2, 5, 4, 1],  # Center 4
        [1, 3, 3, 2, 4],  # Center 5
    ]

    # Demand for each retail store
    demands = [589, 962, 966, 643, 904]

    # Supply capacity of each distribution center
    supplies = [1954, 1446, 820, 1640, 966]

    # Create solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Variables:
    # x[i][j] = 1 if center i is opened, 0 otherwise
    # y[i][j] = amount of goods shipped from center i to store j
    # x is a binary variable (0 or 1)
    # y is a continuous variable (>=0)

    # Create variables
    x = [solver.NumVar(0, 1, f'x_{i}') for i in range(num_centers)]
    y = [[solver.NumVar(0, solver.infinity(), f'y_{i}_{j}') for j in range(num_stores)] for i in range(num_centers)]

    # Objective function: minimize total cost (opening + transportation)
    objective = solver.Objective()
    for i in range(num_centers):
        objective.SetCoefficient(x[i], opening_costs[i])
    for i in range(num_centers):
        for j in range(num_stores):
            objective.SetCoefficient(y[i][j], transport_costs[i][j])
    objective.SetMinimization()

    # Constraints:
    # 1. Supply constraint for each center: total shipped from center i <= supply i if center is opened
    for i in range(num_centers):
        solver.Add(solver.Sum([y[i][j] for j in range(num_stores)]) <= supplies[i] * x[i])

    # 2. Demand constraint for each store: total received by store j == demand j
    for j in range(num_stores):
        solver.Add(solver.Sum([y[i][j] for i in range(num_centers)]) == demands[j])

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_cost = objective.Value()
        print(f"{total_cost:.2f}")
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## THINK reasoning (5411 tokens)
Okay, I need to solve this problem using Google OR-Tools. Let's see, the problem is about optimizing the distribution network. The goal is to find the minimum total cost, which includes both the opening costs of distribution centers and the transportation costs to the retail stores. 

First, I should model this as a linear programming problem. But since we have to decide whether to open each distribution center or not, this is a mixed-integer linear programming problem. The variables will be binary for whether a center is opened and then the flow of goods from centers to stores.

Let me think about the variables. Let's denote:

- For each distribution center i (from 1 to 5), a binary variable x_i that is 1 if the center is opened, 0 otherwise.
- For each distribution center i and retail store j, a variable y_ij representing the amount of goods transported from center i to store j.

The objective is to minimize the total cost, which is the sum of opening costs for opened centers plus the transportation costs for all the goods transported.

Constraints:

1. For each retail store j, the total amount of goods received from all centers must equal the demand of the store. So sum over i (y_ij) = demand_j for each j.

2. For each distribution center i, the total amount of goods it supplies (sum over j y_ij) must not exceed its capacity. Also, since the center is only opened if x_i is 1, we need to ensure that if x_i is 0, then the sum of y_ij is zero. But maybe it's easier to model it as sum y_ij <= capacity_i * x_i. Because if x_i is 0, then the capacity is multiplied by zero, so the sum can't be more than zero. But since the sum can't be negative, that would enforce that if x_i is 0, then y_ij's are zero. Wait, but maybe that's not sufficient. Because if x_i is 0, then the sum of y_ij must be zero. But the constraint sum y_ij <= capacity_i * x_i would allow sum y_ij to be zero or positive if x_i is 1. But if x_i is 0, then sum y_ij must be zero. So that constraint is correct.

So the constraints would be:

For each store j: sum_i y_ij = demand_j

For each center i: sum_j y_ij <= capacity_i * x_i

Additionally, x_i is binary (0 or 1), and y_ij >= 0.

So that's the model.

Now, how to implement this in OR-Tools. Let's see. The solver is a mixed-integer linear program. So I need to create variables for x_i and y_ij.

But since the problem has 5 centers and 5 stores, the number of y_ij variables is 5*5=25. Plus 5 binary variables for x_i.

So the steps are:

1. Create a solver, probably SCIP or a linear solver. The problem is small, so either should work.

2. Define the variables:

   - x_i: binary variables for each center.

   - y_ij: continuous variables for the flow from center i to store j.

3. Objective function: sum (opening cost_i * x_i) + sum (transportation cost_ij * y_ij) for all i and j.

4. Constraints:

   For each store j: sum_i (y_ij) = demand_j.

   For each center i: sum_j (y_ij) <= capacity_i * x_i.

Also, since y_ij can't be negative, add y_ij >= 0.

Now, how to model this in OR-Tools.

In Python, using the pywraplp module. Let's think about the code structure.

First, import the necessary modules. The code should start by importing the solver.

Then, define the number of centers (5) and stores (5). Let's say centers are 0-4, stores 0-4? Or maybe 1-5? Well, the code can use 0-based indices.

But the problem data is given with centers 1-5 and stores 1-5. So perhaps better to use 0-based or 1-based indices. But in code, it's easier to use 0-based.

But the code will need to read the data correctly.

Let me outline the steps.

First, read the data:

Opening costs for each center: [151000, 192000, 114000, 171000, 160000]

Transportation costs: for each center, the cost to each store. So for center 1 (index 0?), the transportation costs are [5, 2, 3, 3, 3]. But need to check the data.

Wait, the problem says:

Transportation Cost Per Unit from Each Distribution Center to Retail Stores:

From Center 1: $5 to Store 1, $2 to Store 2, $3 to Store 3, $3 to Store 4, $3 to Store 5

Similarly for others.

So, for center i (1-5), the transportation cost to store j (1-5) is given. So in code, we can have a 2D list, where for each center (0-4), the transportation cost for each store (0-4) is stored.

So for example, for center 0 (original center 1), the transportation costs are [5, 2, 3, 3, 3].

Similarly for others.

Then, the demand for each store is [589, 962, 966, 643, 904].

The capacity of each center is [1954, 1446, 820, 1640, 966].

Now, the variables:

For the x variables: 5 binary variables.

For the y variables: 5 centers * 5 stores = 25 variables, continuous, >=0.

So in code:

Initialize the solver. Let's use SCIP, but in the code, the user says to use SCIP. Wait, the problem says to use the solver SCIP. But the code is supposed to use from ortools.linear_solver import pywraplp, and solver SCIP. Wait, maybe the user is referring to using the SCIP solver, but in OR-Tools, the SCIP is not the default. Wait, the OR-Tools has a solver called 'SCIP'?

Wait, the OR-Tools has a solver called 'SCIP' as part of the linear solver. But I need to check.

Actually, in the OR-Tools, the available solvers include the 'SCIP' solver, but I think it's not the default. The code may need to use the 'SCIP' solver. Wait, the problem says to use SCIP. So in the code, I need to create a solver with the SCIP solver.

But in the code, the way to create the solver is:

solver = pywraplp.Solver.CreateSolver('scip')

But I need to check if that is correct. Alternatively, maybe the user wants to use the 'GLOP' solver. But the problem says to use SCIP. So perhaps the code should use the SCIP solver.

But I need to make sure that the code is correct.

Now, the code structure:

Import the necessary modules.

Then, create the solver.

Then, create variables.

Let me think about the variables. For each center, x_i is a binary variable.

For each center i and store j, y_ij is a continuous variable.

So, for the x variables:

centers = 5

x = [solver.IntVar(0, 1, f'x_{i}') for i in range(centers)]

Then, for the y variables:

stores = 5

y = [[solver.NumVar(0, solver.infinity(), f'y_{i}_{j}') for j in range(stores)] for i in range(centers)]

Then, the objective function is the sum of opening costs multiplied by x_i, plus the sum of transportation costs multiplied by y_ij.

So, for the objective:

objective = solver.Objective()

for i in range(centers):
    objective.SetCoefficient(x[i], opening_costs[i])
for i in range(centers):
    for j in range(stores):
        objective.SetCoefficient(y[i][j], transportation_costs[i][j])

Then, the objective is to minimize, so objective.SetMinimization()

Then, the constraints:

For each store j, sum over all centers i of y[i][j] equals demand[j].

For each center i, sum over all stores j of y[i][j] <= capacity[i] * x[i]

So:

for j in range(stores):
    constraint = solver.Constraint(demand[j], demand[j])
    for i in range(centers):
        constraint.SetCoefficient(y[i][j], 1)

Wait, no. The constraint is sum_i y_ij = demand_j. So for each j, the sum of y_ij across i is equal to demand_j.

So for each j:

constraint = solver.Constraint(demand[j], demand[j])
for i in range(centers):
    constraint.SetCoefficient(y[i][j], 1)

Then, for the capacity constraints:

for i in range(centers):
    constraint = solver.Constraint(0, capacity[i])
    for j in range(stores):
        constraint.SetCoefficient(y[i][j], 1)
    constraint.SetCoefficient(x[i], capacity[i]) # Wait, no. The constraint is sum_j y_ij <= capacity_i * x_i. So the left-hand side is sum_j y_ij. The right-hand side is capacity_i * x_i.

But in the solver, how to represent that. The capacity_i * x_i is a term. So the constraint is sum_j y_ij <= capacity_i * x_i.

But in the solver, how to model this. Since x_i is a binary variable, and the capacity is a number.

So, for each center i, the constraint is sum_j y_ij <= capacity_i * x_i.

But how to model this in the solver. Since x_i is a variable, the right-hand side is a product of a variable and a constant. But the solver can handle this. So for the constraint, the right-hand side is capacity_i * x_i. However, in the solver, the coefficients are added as per the variables. Wait, the constraint is sum_j y_ij <= capacity_i * x_i. So the left-hand side is sum_j y_ij. The right-hand side is capacity_i * x_i. So in the solver, the constraint is:

sum_j y_ij - capacity_i * x_i <= 0.

But how to represent that. The solver can have a constraint of the form:

sum_j y_ij <= capacity_i * x_i.

So for each i, create a constraint that sum_j y_ij <= capacity_i * x_i.

But in the solver, the way to do this is to add a constraint with coefficients for each variable on the left side, and the right side is capacity_i * x_i. However, in the solver, you can't have a term like capacity_i * x_i as a coefficient. Wait, no. The constraint is sum_j y_ij - capacity_i * x_i <= 0. So the left-hand side is sum_j y_ij - capacity_i * x_i. So the coefficients for the variables would be 1 for each y_ij and -capacity_i for x_i. But the constraint is sum_j y_ij - capacity_i * x_i <= 0.

So for each i:

constraint = solver.Constraint(0, 0)
for j in range(stores):
    constraint.SetCoefficient(y[i][j], 1)
constraint.SetCoefficient(x[i], -capacity[i])
constraint.SetRightHandSide(0)

Wait, but the constraint is sum_j y_ij <= capacity_i * x_i. So the left side is sum_j y_ij, and the right side is capacity_i * x_i. So the constraint can be written as sum_j y_ij - capacity_i * x_i <= 0.

Yes. So in the solver, the constraint is:

sum_j y_ij - capacity_i * x_i <= 0.

Which is equivalent to sum_j y_ij <= capacity_i * x_i.

But in the solver, when you add a constraint, you can add terms on the left-hand side. So for each i, create a constraint where:

sum_j y_ij (which is the left side) minus capacity_i * x_i (which is the right side) is <= 0.

So the code for that would be:

for i in range(centers):
    # sum y_ij <= capacity_i * x_i
    # which is sum y_ij - capacity_i * x_i <= 0
    constraint = solver.Constraint(0, 0)
    for j in range(stores):
        constraint.SetCoefficient(y[i][j], 1)
    constraint.SetCoefficient(x[i], -capacity[i])
    constraint.SetRightHandSide(0)

Wait, but the solver's Constraint is initialized with a lower and upper bound. So the code above would set the constraint to be between 0 and 0, which is equality. But that's not correct. Because the constraint is sum_j y_ij - capacity_i * x_i <= 0. So the left-hand side can be anything less than or equal to 0. So the lower bound is -infinity, and upper bound is 0. But in the solver, the way to do this is to set the upper bound to 0, and lower bound to -infinity. But in OR-Tools, the solver allows you to set the lower and upper bounds. So for this constraint, the lower bound is -infinity, and upper bound is 0. But how to set that.

Wait, the solver's Constraint is created with lower_bound and upper_bound. So for the constraint sum_j y_ij - capacity_i * x_i <= 0, the upper bound is 0. The lower bound can be -infinity. However, in OR-Tools, the default is that the lower bound is 0. So to set it to -infinity, you need to specify it.

So for each constraint, the code would be:

constraint = solver.Constraint(-solver.infinity(), 0)
for j in range(stores):
    constraint.SetCoefficient(y[i][j], 1)
constraint.SetCoefficient(x[i], -capacity[i])

But that's not correct. Because the constraint is sum_j y_ij - capacity_i * x_i <= 0. So the left-hand side is the sum of coefficients multiplied by variables. So the code should be:

constraint = solver.Constraint(-solver.infinity(), 0)
for j in range(stores):
    constraint.SetCoefficient(y[i][j], 1)
constraint.SetCoefficient(x[i], -capacity[i])

But wait, the left-hand side of the constraint is sum_j y_ij - capacity_i * x_i. So the coefficients for the variables are 1 for each y_ij, and -capacity_i for x_i. So the code is correct.

But how to create the constraint. So the code for the capacity constraints would be:

for i in range(centers):
    # create a constraint: sum_j y_ij - capacity[i] * x_i <= 0
    constraint = solver.Constraint(-solver.infinity(), 0)
    for j in range(stores):
        constraint.SetCoefficient(y[i][j], 1)
    constraint.SetCoefficient(x[i], -capacity[i])

Yes.

Now, putting all together.

But first, the data structures. Let me think about the transportation costs.

The transportation cost for each center i to store j is given as:

For example, center 1 (i=0) has costs [5, 2, 3, 3, 3].

So the transportation_costs is a 5x5 matrix.

So the code would have:

transportation_costs = [
    [5, 2, 3, 3, 3],  # center 0
    [5, 4, 3, 5, 2],  # center 1
    [4, 2, 4, 5, 1],  # center 2
    [4, 2, 5, 4, 1],  # center 3
    [1, 3, 3, 2, 4],  # center 4
]

Then, the opening costs are:

opening_costs = [151000, 192000, 114000, 171000, 160000]

The capacity is:

capacities = [1954, 1446, 820, 1640, 966]

The demand is:

demands = [589, 962, 966, 643, 904]

Now, the code.

But also, in the code, the variables for the y_ij are created as a list of lists. For example, y[i][j] is the variable for center i to store j.

Once all constraints and variables are added, the solver is called.

But what about the solver's parameters? For example, maybe the problem is large, but with 5 centers and 5 stores, it's manageable.

Once the solver is solved, the code needs to check if it's feasible. If the solver returns an optimal solution, then output the objective value. Otherwise, print "No Best Solution".

So, the code would be:

After creating the solver, the code adds the objective function, constraints, and then solves.

Then, check if the solver is feasible. If it's not feasible, output the message.

But how to check that. The solver has a method to check if the problem is feasible. Or, after solving, check if the solution is optimal.

But in OR-Tools, after solving, the solution is considered optimal if the solver found a solution. However, sometimes the solver may not find a solution if it's infeasible.

So, in code:

result_status = solver.Solve()

if result_status == solver.OPTIMAL:
    print(solver.Objective().Value())
elif result_status == solver.INFEASIBLE:
    print("No Best Solution")
else:
    # Maybe other statuses, like not feasible, or unbounded. But in this problem, the problem is bounded because all variables are non-negative and constraints are set. So maybe it's safe to check for OPTIMAL or INFEASIBLE.
    print("No Best Solution")

But need to make sure that the code checks for the correct status.

Now, putting all together.

But in the code, the variables for x are integers (binary). So for the x variables, they are IntVar with 0 and 1.

Now, code:

import sys
from ortools.linear_solver import pywraplp

def main():
    # Data
    opening_costs = [151000, 192000, 114000, 171000, 160000]
    transportation_costs = [
        [5, 2, 3, 3, 3],
        [5, 4, 3, 5, 2],
        [4, 2, 4, 5, 1],
        [4, 2, 5, 4, 1],
        [1, 3, 3, 2, 4],
    ]
    capacities = [1954, 1446, 820, 1640, 966]
    demands = [589, 962, 966, 643, 904]

    # Create solver
    solver = pywraplp.Solver.CreateSolver('scip')
    if not solver:
        print('Could not create solver.')
        return

    # Number of centers and stores
    num_centers = 5
    num_stores = 5

    # Variables: x_i is binary (0 or 1)
    x = [solver.IntVar(0, 1, f'x_{i}') for i in range(num_centers)]

    # Variables: y_ij is continuous, >=0
    y = [[solver.NumVar(0, solver.infinity(), f'y_{i}_{j}') for j in range(num_stores)] for i in range(num_centers)]

    # Objective: minimize sum(opening cost * x_i) + sum(transport cost * y_ij)
    objective = solver.Objective()
    for i in range(num_centers):
        objective.SetCoefficient(x[i], opening_costs[i])
    for i in range(num_centers):
        for j in range(num_stores):
            objective.SetCoefficient(y[i][j], transportation_costs[i][j])
    objective.SetMinimization()

    # Constraints: for each store j, sum_i y_ij = demand[j]
    for j in range(num_stores):
        constraint = solver.Constraint(demands[j], demands[j])
        for i in range(num_centers):
            constraint.SetCoefficient(y[i][j], 1)

    # Constraints: for each center i, sum_j y_ij <= capacity[i] * x_i
    for i in range(num_centers):
        # sum_j y_ij - capacity[i] * x_i <= 0
        constraint = solver.Constraint(-solver.infinity(), 0)
        for j in range(num_stores):
            constraint.SetCoefficient(y[i][j], 1)
        constraint.SetCoefficient(x[i], -capacities[i])

    # Solve
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        print(solver.Objective().Value())
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

Wait, but in the code for the capacity constraints, the code uses:

constraint.SetCoefficient(x[i], -capacities[i])

But the constraint is sum_j y_ij - capacities[i] * x_i <= 0. So the coefficient for x[i] is -capacities[i], yes.

But in the code above, the line is:

constraint.SetCoefficient(x[i], -capacities[i])

Yes.

But let me check for the first center. For example, for i=0, the capacity is 1954. The constraint is sum_j y_ij - 1954 * x_0 <= 0. So the coefficient for x_0 is -1954.

Yes.

Now, the code may have some issues. For example, the solver's 'scip' may not be available. But the user says to use SCIP. However, in some environments, the SCIP solver may not be available. But the problem says to use SCIP, so the code is correct.

But wait, the code uses 'scip' as the solver. However, in some cases, the solver may not be available. But the problem says to use SCIP, so the code is correct.

But in the code, the solver is created with 'scip' as the name. However, in OR-Tools, the SCIP solver is available. So that's correct.

Now, testing this code. But since I can't run it here, I need to think if there are any errors.

Wait, in the code, the capacity constraints are written as:

constraint = solver.Constraint(-solver.infinity(), 0)

But the solver's Constraint method is called with lower_bound and upper_bound. So, for example, the constraint is that the left-hand side (sum y_ij - capacity_i * x_i) must be <= 0. So the upper bound is 0, and the lower bound is -infinity. So that's correct.

Another thing: the code uses the 'scip' solver, but in some cases, the SCIP solver may not be available. But according to the problem statement, the code should use SCIP. However, in practice, the code may need to check if the solver is created correctly. But for the purpose of the problem, the code is correct.

Now, the code is supposed to print only the optimal objective value. If the problem is infeasible, print "No Best Solution".

So, the code is correct.

But wait, in the code, the constraints for the stores are:

constraint = solver.Constraint(demands[j], demands[j])

But this is for the equality constraint. The code for that is correct. Because for each store j, the sum of y_ij must equal the demand. So the lower and upper bounds are both the demand. So that's correct.

Another thing to check: the transportation cost is per unit. So the code multiplies the y_ij by the transportation cost. That's correct.

Now, what about the capacity of the distribution centers? The code uses the capacity[i] * x_i. So if x_i is 0, then the capacity is zero, so the sum of y_ij must be zero. Which is correct.

So this code should work.

But let me check if the code is correctly using the variables. For example, the y[i][j] variables are correctly indexed. For center i and store j.

Yes.

So the code should be correct.

Now, the problem says that the answer should be the minimal total cost. So the code should output that value.

But I need to make sure that the code is correctly written. For example, in the code, the transportation costs are stored as a list of lists. The code uses the transportation_costs[i][j] for center i and store j. That's correct.

Yes.

So the code is correct.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    # Data
    opening_costs = [151000, 192000, 114000, 171000, 160000]
    transportation_costs = [
        [5, 2, 3, 3, 3],
        [5, 4, 3, 5, 2],
        [4, 2, 4, 5, 1],
        [4, 2, 5, 4, 1],
        [1, 3, 3, 2, 4],
    ]
    capacities = [1954, 1446, 820, 1640, 966]
    demands = [589, 962, 966, 643, 904]

    # Create solver
    solver = pywraplp.Solver.CreateSolver('scip')
    if not solver:
        print('Could not create solver.')
        return

    # Number of centers and stores
    num_centers = 5
    num_stores = 5

    # Variables: x_i is binary (0 or 1)
    x = [solver.IntVar(0, 1, f'x_{i}') for i in range(num_centers)]

    # Variables: y_ij is continuous, >=0
    y = [[solver.NumVar(0, solver.infinity(), f'y_{i}_{j}') for j in range(num_stores)] for i in range(num_centers)]

    # Objective: minimize sum(opening cost * x_i) + sum(transport cost * y_ij)
    objective = solver.Objective()
    for i in range(num_centers):
        objective.SetCoefficient(x[i], opening_costs[i])
    for i in range(num_centers):
        for j in range(num_stores):
            objective.SetCoefficient(y[i][j], transportation_costs[i][j])
    objective.SetMinimization()

    # Constraints: for each store j, sum_i y_ij = demand[j]
    for j in range(num_stores):
        constraint = solver.Constraint(demands[j], demands[j])
        for i in range(num_centers):
            constraint.SetCoefficient(y[i][j], 1)

    # Constraints: for each center i, sum_j y_ij <= capacity[i] * x_i
    for i in range(num_centers):
        # sum_j y_ij - capacity[i] * x_i <= 0
        constraint = solver.Constraint(-solver.infinity(), 0)
        for j in range(num_stores):
            constraint.SetCoefficient(y[i][j], 1)
        constraint.SetCoefficient(x[i], -capacities[i])

    # Solve
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        print(solver.Objective().Value())
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```
