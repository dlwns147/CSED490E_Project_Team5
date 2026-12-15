# q8b mamo_complex-45 seed 1 (mamo) group FIXED
gold 4813.0 | CHEAP answer NBS | THINK answer 4813.0

## Problem
Imagine you're coordinating the distribution of medical supplies to four different clinics to prepare for an upcoming health drive. Each clinic starts with a certain stock of supplies, but each has a specific requirement to ensure they are adequately prepared.

Here’s the initial stock and the required quantities for each clinic:
- Clinic 1 has 330 units but needs 476 units.
- Clinic 2 has 294 units but needs 92 units.
- Clinic 3 has 474 units but needs 385 units.
- Clinic 4 has 86 units but needs 203 units.

To transport medical supplies from one clinic to another, there are associated costs which vary depending on the route between clinics. Here are the costs for transferring supplies between clinics:
- From Clinic 1: To Clinic 2 costs 2, to Clinic 3 costs 12, to Clinic 4 costs 19.
- From Clinic 2: To Clinic 1 costs 28, to Clinic 3 costs 9, to Clinic 4 costs 10.
- From Clinic 3: To Clinic 1 costs 23, to Clinic 2 costs 46, to Clinic 4 costs 7.
- From Clinic 4: To Clinic 1 costs 19, to Clinic 2 costs 16, to Clinic 3 costs 23.

The challenge is to fulfill the needs of all clinics by redistributing the supplies among them at the lowest possible transportation cost. What is the minimum cost required to ensure all clinics have the necessary supplies?

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def solve_medical_supply_distribution():
    # Initialize solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Define clinics
    clinics = [1, 2, 3, 4]

    # Define supply and demand
    supply = {
        1: 330,
        2: 294,
        3: 474,
        4: 86
    }

    demand = {
        1: 476,
        2: 92,
        3: 385,
        4: 203
    }

    # Check feasibility
    total_supply = sum(supply.values())
    total_demand = sum(demand.values())
    if total_supply < total_demand:
        print("No Best Solution")
        return

    # Create variables
    x = {}
    for i in clinics:
        for j in clinics:
            if i != j:
                x[(i, j)] = solver.IntVar(0, solver.infinity(), f'x_{i}_{j}')

    # Define the cost matrix
    cost = {
        (1, 2): 2,
        (1, 3): 12,
        (1, 4): 19,
        (2, 1): 28,
        (2, 3): 9,
        (2, 4): 10,
        (3, 1): 23,
        (3, 2): 46,
        (3, 4): 7,
        (4, 1): 19,
        (4, 2): 16,
        (4, 3): 23
    }

    # Objective: minimize total cost
    objective = solver.Objective()
    objective.SetMinimization()

    for i in clinics:
        for j in clinics:
            if i != j:
                objective.SetCoefficient(x[(i, j)], cost[(i, j)])

    # Supply constraints: total outflow from each clinic = supply
    for i in clinics:
        constraint = solver.Constraint(supply[i], supply[i])
        for j in clinics:
            if j != i:
                constraint.SetCoefficient(x[(i, j)], 1)

    # Demand constraints: total inflow to each clinic = demand
    for j in clinics:
        constraint = solver.Constraint(demand[j], demand[j])
        for i in clinics:
            if i != j:
                constraint.SetCoefficient(x[(i, j)], 1)

    # Solve
    result_status = solver.Solve()

    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    # Print the minimum cost
    print(f"{objective.Value()}")

# Run the function
solve_medical_supply_distribution()

```

## THINK reasoning (6106 tokens)
Okay, let's see. I need to solve this problem where I have four clinics with initial stock and required quantities. The goal is to redistribute supplies between them with minimal transportation cost. Hmm, this sounds like a transportation problem, which is a type of linear programming problem. 

First, let me understand the problem. Each clinic has a certain amount of supplies and a required amount. The total supply across all clinics must equal the total demand, right? Let me check that. 

Calculating total initial stock: 330 + 294 + 474 + 86. Let me add those up. 330+294 is 624, plus 474 is 1098, plus 86 is 1184. 

Total required: 476 + 92 + 385 + 203. Let's calculate that. 476+92 is 568, plus 385 is 953, plus 203 is 1156. Wait, so the total initial stock is 1184, and the total required is 1156. That means there's an excess of 1184 - 1156 = 28 units. So the problem is feasible because the total supply meets the total demand. So there's no issue of infeasibility here. 

So the problem is to find how much to transfer from each clinic to another so that each clinic ends up with their required amount, and the total transportation cost is minimized. 

This is a classic transportation problem. In such problems, we can model it as a minimum cost flow problem. Let me think about how to set this up. 

Each clinic can be considered as a node. The supply and demand are given. The transportation costs are the costs between nodes. 

Alternatively, since each clinic has a surplus or deficit, we can model it as a flow problem. For example, clinics with surplus (initial stock more than required) are sources, and those with deficit (initial stock less than required) are sinks. 

Let me check each clinic's surplus or deficit. 

Clinic 1: initial 330, needs 476 → deficit of 146. 
Clinic 2: initial 294, needs 92 → surplus of 202. 
Clinic 3: initial 474, needs 385 → surplus of 89. 
Clinic 4: initial 86, needs 203 → deficit of 117. 

So total surplus is 202 + 89 = 291. Total deficit is 146 + 117 = 263. Wait, but earlier the total initial was 1184 and total required 1156. The difference is 28. Wait, maybe I made a mistake here. Let me recheck. 

Wait, total required is 476 +92 + 385 + 203 = 476 + 92 is 568, plus 385 is 953, plus 203 is 1156. Total initial is 330 + 294 is 624, plus 474 is 1098, plus 86 is 1184. So 1184 - 1156 = 28. So the total surplus is 28. 

But according to the individual deficits and surpluses, let me recalculate. 

Clinic 1: 330 vs 476 → deficit of 146. 
Clinic 2: 294 vs 92 → surplus of 202. 
Clinic 3: 474 vs 385 → surplus of 89. 
Clinic 4: 86 vs 203 → deficit of 117. 

Total surplus is 202 + 89 = 291. Total deficit is 146 + 117 = 263. Wait, 291 - 263 = 28. Oh right, because the total surplus minus total deficit is 28. So there's an excess of 28 units. But how does that fit into the problem? 

Wait, the problem says that each clinic needs to have their required quantity. So the initial stock is not necessarily the same as the required. So the total required is 1156, and the total initial is 1184. So we need to have a net transfer of 28 units from the clinics to somewhere? Or maybe the surplus clinics can send their excess to other clinics. 

But the problem is that the clinics have to end up with exactly their required amounts. So the way to model this is that each clinic's final amount is their required. So the total supply (initial stock) minus the total amount sent out plus the amount received must equal the required. 

But how to model that. 

In terms of linear programming, we can think of variables x_ij representing the amount transferred from clinic i to clinic j. 

But for the problem, each clinic's initial stock plus the amount received from others minus the amount sent to others must equal the required amount. 

So for each clinic i:

initial_stock[i] + sum (x_ji for all j) - sum (x_ij for all j) = required[i]

But since the problem is about redistribution, we can model this as a flow problem where the net flow into each clinic is required[i] - initial_stock[i]. 

Alternatively, the problem can be considered as a minimum cost flow problem. 

But for the purpose of using OR-Tools, maybe we can model it as a linear program. 

So the variables are the amount x_ij (from i to j) for all i, j. 

The constraints are:

For each clinic i:

sum_{j} x_ji (amount received) - sum_{j} x_ij (amount sent) = required[i] - initial_stock[i]

Wait, because the initial stock is the amount present, and the net movement (received minus sent) should equal the required minus initial. 

Wait, let me think again. 

The final amount for clinic i is:

initial_stock[i] + (amount received) - (amount sent) = required[i]

So rearranged:

(amount received) - (amount sent) = required[i] - initial_stock[i]

Which can be written as:

sum_{j} x_ji (amount received from j) - sum_{j} x_ij (amount sent to j) = required[i] - initial_stock[i]

But in terms of variables, for each clinic i, the sum over all incoming flows (x_ji) minus the sum over all outgoing flows (x_ij) equals the required[i] - initial_stock[i].

So this is the constraint for each clinic. 

Additionally, all variables x_ij must be >= 0. 

The objective is to minimize the total cost, which is the sum over all i and j of x_ij * cost_ij. 

So this is a linear program. 

But how to set this up in OR-Tools. 

OR-Tools has a linear solver, and we can model this with variables and constraints. 

So the steps would be:

1. Define the variables x_ij for each i and j (i and j from 1 to 4).

2. For each clinic, create a constraint that the sum of incoming minus outgoing equals required[i] - initial_stock[i].

3. Add non-negativity constraints on all variables.

4. Minimize the sum of x_ij * cost_ij.

But since the problem has 4 clinics, there are 4*4=16 variables. 

Wait, but in the problem, the transfer is between clinics. So for example, x_12 is the amount from clinic 1 to clinic 2. 

Now, let's code this. 

First, I need to get the initial stock and required for each clinic. 

Let me list them:

Clinic 1: initial 330, required 476 → deficit of 146 (so required - initial is 146)

Clinic 2: initial 294, required 92 → surplus of 202 (required - initial is -202)

Clinic 3: initial 474, required 385 → surplus of 89 (required - initial is -89)

Clinic 4: initial 86, required 203 → deficit of 117 (required - initial is 117)

Wait, no. Wait, required[i] - initial_stock[i] for each clinic:

Clinic 1: 476 - 330 = 146 → the net flow into the clinic must be 146. 

Wait, the equation is:

sum (incoming) - sum (outgoing) = required[i] - initial_stock[i]

So for clinic 1, the required is 476, initial is 330. So required[i] - initial_stock[i] = 146. 

So the sum of incoming (from other clinics) minus outgoing (to other clinics) equals 146. 

So that's the constraint. 

So for each clinic, we need to create such a constraint. 

Now, for the variables, the x_ij is the amount sent from i to j. 

So for each i and j, x_ij >= 0. 

Now, the problem is to model this in OR-Tools. 

Let me think about how to set up the variables. 

In OR-Tools, we can use the pywraplp.Solver. 

The steps in code would be:

- Create the solver. 

- Define variables for x_ij. 

- For each clinic, create the constraint.

- Set the objective function.

- Solve and print the result. 

So let's think about the code structure. 

First, import the necessary modules. 

Then, create the solver. 

Then, define variables. 

But how to represent the variables. For example, for clinics 1-4, we can loop through all i and j. 

But since the problem is small, perhaps we can create variables for each pair. 

For example, for i in 0 to 3 (assuming 0-based index), and j in 0 to 3. 

But need to be careful with the indices. 

Let me assign clinics as 0, 1, 2, 3 for easier handling. 

Let me create a list for initial_stock and required. 

So:

initial_stock = [330, 294, 474, 86]

required = [476, 92, 385, 203]

Then, for each clinic i, the required[i] - initial_stock[i] is the net flow into the clinic. 

So for each clinic i, sum (x_ji for j in 0..3) - sum (x_ij for j in 0..3) = required[i] - initial_stock[i]

So the constraints for each clinic i would be:

sum (x_ji) - sum (x_ij) = required[i] - initial_stock[i]

But how to code that. 

In code:

for each clinic i in 0..3:

    incoming = sum of x_ji for j in 0..3 (i.e., for all j, x_ji)

    outgoing = sum of x_ij for j in 0..3 (i.e., for all j, x_ij)

    constraint: incoming - outgoing = required[i] - initial_stock[i]

So for each i, create a constraint. 

Now, the variables. 

We can create a 2D array of variables. 

variables = [[solver.NumVar(0, solver.infinity(), f"x_{i}_{j}") for j in range(4)] for i in range(4)]

But wait, the variables are for x_ij, which is the amount sent from i to j. 

So for each i and j, variables[i][j] is the amount sent from i to j. 

Then, for each clinic i, the incoming is the sum of variables[j][i] for all j (since incoming is from other clinics to i). 

The outgoing is the sum of variables[i][j] for all j. 

So for each i, the constraint is:

sum (variables[j][i] for j in 0..3) - sum (variables[i][j] for j in 0..3) = required[i] - initial_stock[i]

Yes. 

Now, the objective function is the sum of variables[i][j] * cost[i][j] for all i and j. 

So the cost matrix is given. Let's see:

The cost matrix is:

From Clinic 1 (i=0) to Clinic 2 (j=1): cost 2

From Clinic 1 to Clinic 3 (j=2): 12

From Clinic 1 to Clinic 4 (j=3): 19

Similarly for others. 

So the cost matrix can be represented as:

cost = [
    [0, 2, 12, 19],  # from clinic 0 (Clinic 1) to clinics 0,1,2,3
    [28, 0, 9, 10],   # from clinic 1 (Clinic 2)
    [23, 46, 0, 7],   # from clinic 2 (Clinic 3)
    [19, 16, 23, 0]   # from clinic 3 (Clinic 4)
]

Wait, but the cost for from i to j is given. For example, the first row is from Clinic 1 (i=0) to others. 

So for i in 0 to 3, and j in 0 to 3, the cost[i][j] is the cost of sending from i to j. 

But note that when i = j, the cost is zero (since you don't need to send to yourself). 

But the problem doesn't mention any self-transfers, but the code can include it (but the solver would automatically set those variables to zero, since the constraints would require it). 

So the code will have to create the cost matrix as such. 

Once all variables and constraints are set, the objective is to minimize the sum over all i and j of variables[i][j] * cost[i][j].

Now, the code steps:

Import the necessary modules.

Set up the solver. 

Create variables. 

Set up constraints. 

Set up the objective. 

Solve. 

Check if the solution is feasible. 

But the problem says that the total supply equals total demand, so it's feasible. 

But in code, we need to check if the solver returns a solution. 

But in this case, the problem is feasible. 

Now, the code. 

But let me think about the OR-Tools setup. 

First, the code would be:

from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("No Best Solution")
        return

    # Define the data
    initial_stock = [330, 294, 474, 86]
    required = [476, 92, 385, 203]
    cost = [
        [0, 2, 12, 19],  # Clinic 1 (0) to others
        [28, 0, 9, 10],  # Clinic 2 (1)
        [23, 46, 0, 7],  # Clinic 3 (2)
        [19, 16, 23, 0]  # Clinic 4 (3)
    ]

    # Create variables
    num_clinics = 4
    x = [[solver.NumVar(0, solver.infinity(), f"x_{i}_{j}") for j in range(num_clinics)] for i in range(num_clinics)]

    # Create constraints for each clinic
    for i in range(num_clinics):
        incoming = sum(x[j][i] for j in range(num_clinics))
        outgoing = sum(x[i][j] for j in range(num_clinics))
        constraint = solver.Constraint(required[i] - initial_stock[i], required[i] - initial_stock[i])
        constraint.SetCoefficient(incoming, 1)
        constraint.SetCoefficient(outgoing, -1)

    # Objective function
    objective = solver.Objective()
    for i in range(num_clinics):
        for j in range(num_clinics):
            objective.SetCoefficient(x[i][j], cost[i][j])
    objective.SetMinimization()

    # Solve
    result_status = solver.Solve()

    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
    else:
        print(f"{objective.Value()}")

But wait, in the constraints, the code is setting the constraint to be exactly equal to required[i] - initial_stock[i]. 

But in the code above, the constraint is set with lower and upper bounds as the same value. 

Yes, because for each clinic, the equation is:

sum incoming - sum outgoing = required[i] - initial_stock[i]

So the constraint is equality. 

But in OR-Tools, the Constraint object allows setting the lower and upper bounds. 

So the code for the constraints is:

for each clinic i:

    constraint = solver.Constraint(required[i] - initial_stock[i], required[i] - initial_stock[i])

Which is the same as equality. 

Then, the code adds the coefficients for incoming and outgoing. 

Wait, but in the code:

constraint.SetCoefficient(incoming, 1) ?

Wait, no. Because incoming is a sum of variables. But in the code, the variables are x[j][i] for j in 0..3. So for each j, x[j][i] is added to the incoming sum. 

But the constraint is:

sum (x[j][i]) - sum (x[i][j]) = required[i] - initial_stock[i]

Which can be rewritten as:

sum (x[j][i] for j) + (-1) * sum (x[i][j] for j) = required[i] - initial_stock[i]

So for each variable x[j][i], the coefficient is 1. For each variable x[i][j], the coefficient is -1. 

But in the code, the code is:

incoming = sum(x[j][i] for j in ... )

outgoing = sum(x[i][j] for j in ... )

constraint = solver.Constraint(...)

constraint.SetCoefficient(incoming, 1) ?

Wait, no. The code is incorrect here. Because the incoming and outgoing are expressions. But the SetCoefficient method is used for individual variables. 

Ah, here's a mistake. The code above is not correct. 

Because the incoming is a sum of variables, but the code is trying to set coefficients for the entire expression. 

But in OR-Tools, when you create a constraint, you need to set the coefficients for each individual variable. 

So the code as written would not work. 

So the correct approach is: for each clinic i, for each variable x[j][i], add a coefficient of 1 (since it's part of the incoming), and for each variable x[i][j], add a coefficient of -1 (since it's part of outgoing). 

Therefore, the code for the constraints should be:

for each clinic i:

    for each j in 0..3:

        constraint.SetCoefficient(x[j][i], 1)  # incoming

    for each j in 0..3:

        constraint.SetCoefficient(x[i][j], -1)  # outgoing

But how to do that in code. 

So for each clinic i:

    constraint = solver.Constraint(required[i] - initial_stock[i], required[i] - initial_stock[i])

    for j in range(num_clinics):
        constraint.SetCoefficient(x[j][i], 1)  # incoming from j to i

    for j in range(num_clinics):
        constraint.SetCoefficient(x[i][j], -1)  # outgoing from i to j

Yes. 

So the previous code for the constraints was wrong. 

So the code for the constraints should be:

for i in range(num_clinics):
    # Create constraint for clinic i
    rhs = required[i] - initial_stock[i]
    constraint = solver.Constraint(rhs, rhs)
    # Add incoming variables
    for j in range(num_clinics):
        constraint.SetCoefficient(x[j][i], 1)
    # Add outgoing variables
    for j in range(num_clinics):
        constraint.SetCoefficient(x[i][j], -1)

That's the correct way. 

So the previous code had a mistake in how the constraints were set up. 

So the code needs to be adjusted. 

Another thing: the initial code for the constraints in the previous code had incoming as sum(x[j][i] for j in ...), but that's not how the coefficients are set. 

So the code for the constraints is now fixed. 

Now, the code for the constraints is correct. 

Now, the code should work. 

Let me test with some example. 

For clinic 1 (i=0), the required[i] - initial_stock[i] is 146. 

The incoming variables are x[0][0], x[1][0], x[2][0], x[3][0] (since j ranges from 0 to 3, and x[j][i] is x[j][0] for i=0). 

Wait, for clinic i=0, the incoming variables are x[j][0] for all j, which is the amount sent from j to 0. 

So for each j, the variable x[j][0] is added with coefficient 1. 

Then, for outgoing variables, x[0][j] for all j, which is the amount sent from 0 to j. These variables are added with coefficient -1. 

So the constraint is sum (x[j][0]) - sum (x[0][j]) = 146. 

Which is correct. 

So the code is correct. 

Now, the code for the objective is:

for i in range(num_clinics):
    for j in range(num_clinics):
        objective.SetCoefficient(x[i][j], cost[i][j])

Which is correct. 

Now, the code should work. 

Now, what about the variables? 

In the code, variables are created with x[i][j] as the amount sent from i to j. 

So the code should be correct. 

Now, the code is written. 

Now, what about the solver? 

The code uses SCIP as the solver. 

Now, the code should be able to find the optimal solution. 

But let's think about the problem. 

The problem is feasible, so the code should return the optimal value. 

Now, the code is written. 

But in the code, the variables are allowed to be any non-negative value (since the lower bound is 0). 

So the code should work. 

Now, the code needs to be written. 

But in Python, the code would be as follows. 

Wait, in the code, the variables are created with x[i][j] as the amount sent from i to j. 

So the code is as follows. 

Now, let me code this. 

But I need to make sure that the code is correct. 

Another thing: the initial code for the constraints may have an error. Let me recheck. 

Yes, the code for the constraints is:

for i in range(num_clinics):
    rhs = required[i] - initial_stock[i]
    constraint = solver.Constraint(rhs, rhs)
    for j in range(num_clinics):
        constraint.SetCoefficient(x[j][i], 1)
    for j in range(num_clinics):
        constraint.SetCoefficient(x[i][j], -1)

Yes. 

Now, the code should be correct. 

Now, the code can be written. 

But what about the problem's variables? 

For example, in the problem, the clinics have to have their required amounts. 

But the code should handle that. 

Now, the code should be correct. 

So putting it all together. 

Now, the code:

from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("No Best Solution")
        return

    # Define the data
    initial_stock = [330, 294, 474, 86]
    required = [476, 92, 385, 203]
    cost = [
        [0, 2, 12, 19],  # Clinic 1 (0) to others
        [28, 0, 9, 10],  # Clinic 2 (1)
        [23, 46, 0, 7],  # Clinic 3 (2)
        [19, 16, 23, 0]  # Clinic 4 (3)
    ]

    num_clinics = 4
    x = [[solver.NumVar(0, solver.infinity(), f"x_{i}_{j}") for j in range(num_clinics)] for i in range(num_clinics)]

    # Create constraints for each clinic
    for i in range(num_clinics):
        rhs = required[i] - initial_stock[i]
        constraint = solver.Constraint(rhs, rhs)
        # Add incoming variables (from j to i)
        for j in range(num_clinics):
            constraint.SetCoefficient(x[j][i], 1)
        # Add outgoing variables (from i to j)
        for j in range(num_clinics):
            constraint.SetCoefficient(x[i][j], -1)

    # Objective function
    objective = solver.Objective()
    for i in range(num_clinics):
        for j in range(num_clinics):
            objective.SetCoefficient(x[i][j], cost[i][j])
    objective.SetMinimization()

    # Solve
    result_status = solver.Solve()

    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
    else:
        print(f"{objective.Value()}")

if __name__ == '__main__':
    main()

Wait, but in the code, the variables are allowed to be any non-negative value. 

But the problem has a feasible solution, so the code should return the optimal value. 

Now, testing this code. 

But since I can't run it right now, let me think about possible errors. 

Another thing: the code uses the SCIP solver. 

In OR-Tools, the SCIP solver is available. 

But in some environments, the SCIP solver might not be installed. However, the problem says to use the solver SCIP, so assuming that the environment has it. 

Now, the code should work. 

But let me check for possible errors. 

Another thing: the code uses the 'SCIP' solver. The CreateSolver function takes the name of the solver. 

Yes. 

Now, the code should be correct. 

But what about the required and initial stock? 

Let me check for clinic 1 (i=0):

required[i] - initial_stock[i] = 476 - 330 = 146. 

So the constraint for clinic 0 is sum (incoming) - sum (outgoing) = 146. 

Which means that the clinic needs to receive 146 more units than it sends. 

Which is correct. 

So the code is correct. 

Now, the code should output the minimum cost. 

But what is the actual answer? 

Well, I can't compute it manually, but the code should find it. 

Now, the code is written. 

So the final code is as above. 

But the user requires that the program prints only the optimal objective value. 

In the code, if the solution is not optimal, it prints "No Best Solution". 

So the code is correct. 

Thus, the Python code is as written.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("No Best Solution")
        return

    # Define the data
    initial_stock = [330, 294, 474, 86]
    required = [476, 92, 385, 203]
    cost = [
        [0, 2, 12, 19],  # Clinic 1 (0) to others
        [28, 0, 9, 10],  # Clinic 2 (1)
        [23, 46, 0, 7],  # Clinic 3 (2)
        [19, 16, 23, 0]  # Clinic 4 (3)
    ]

    num_clinics = 4
    x = [[solver.NumVar(0, solver.infinity(), f"x_{i}_{j}") for j in range(num_clinics)] for i in range(num_clinics)]

    # Create constraints for each clinic
    for i in range(num_clinics):
        rhs = required[i] - initial_stock[i]
        constraint = solver.Constraint(rhs, rhs)
        # Add incoming variables (from j to i)
        for j in range(num_clinics):
            constraint.SetCoefficient(x[j][i], 1)
        # Add outgoing variables (from i to j)
        for j in range(num_clinics):
            constraint.SetCoefficient(x[i][j], -1)

    # Objective function
    objective = solver.Objective()
    for i in range(num_clinics):
        for j in range(num_clinics):
            objective.SetCoefficient(x[i][j], cost[i][j])
    objective.SetMinimization()

    # Solve
    result_status = solver.Solve()

    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
    else:
        print(f"{objective.Value()}")

if __name__ == '__main__':
    main()

```
