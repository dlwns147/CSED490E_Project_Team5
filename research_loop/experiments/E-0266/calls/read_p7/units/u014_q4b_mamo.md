# q4b mamo_easy-461 seed 3 (mamo) group FIXED
gold 10000 | CHEAP answer NBS | THINK answer 10000.0

## Problem
In a supply chain management scenario, a company needs to allocate resources between two facilities: $X$ and $Y$. The total allocation for both facilities combined cannot exceed 1000 units due to budget constraints. To maintain operational efficiency, the company has set forth some additional requirements:\n\n- Three times the allocation for facility $X$ minus twice that of facility $Y$ should be at least zero.\n- The difference in allocation between facility $X$ and facility $Y$ should be at least 200 units, ensuring balanced resource distribution across both facilities.\n\nEach unit of resource allocated to facilities $X$ and $Y$ incurs costs of 50 and 30 units respectively. Given these conditions, the company aims to minimize the total cost while meeting all the constraints (The allocations for X and Y must be integers).\n\nMoreover, due to certain limitations, the maximum amount of resources that can be allocated to facility X is 700 units and to facility Y is 500 units.\n\nWhat is the minimum total cost incurred by this optimal resource allocation? Provide your answer rounded to the nearest whole number.

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Variables
    x = solver.NumVar(0, 700, "x")  # Allocation to facility X
    y = solver.NumVar(0, 500, "y")  # Allocation to facility Y

    # Objective: minimize total cost
    cost_x = 50
    cost_y = 30
    objective = cost_x * x + cost_y * y
    solver.Minimize(objective)

    # Constraints
    # 1. Total allocation <= 1000
    solver.Add(x + y <= 1000)

    # 2. 3x - 2y >= 0
    solver.Add(3 * x - 2 * y >= 0)

    # 3. |x - y| >= 200
    solver.Add(x - y >= 200)
    solver.Add(y - x >= 200)

    # Solve
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_cost = int(round(solver.Objective().Value()))
        print(total_cost)
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## THINK reasoning (9824 tokens)
Okay, let's see. I need to solve this supply chain resource allocation problem using Python and Google OR-Tools. The goal is to minimize the total cost while meeting all the constraints. Let me start by understanding the problem thoroughly.

First, the problem states that the company has two facilities, X and Y. The total allocation for both can't exceed 1000 units. So, X + Y ≤ 1000. Also, there are other constraints:

1. 3X - 2Y ≥ 0. So, 3X ≥ 2Y. That means X must be at least (2/3)Y. Or maybe rearranged as Y ≤ (3/2)X. Not sure yet, but that's a key constraint.

2. The difference between X and Y must be at least 200. So, |X - Y| ≥ 200. But since the problem says "the difference in allocation between X and Y should be at least 200 units, ensuring balanced resource distribution", I think that's X - Y ≥ 200 or Y - X ≥ 200. Wait, but maybe it's the absolute value. But the problem says "difference in allocation between X and Y should be at least 200 units". So, that's |X - Y| ≥ 200. However, since the problem mentions "balanced resource distribution", maybe they want both to be balanced? Or perhaps the problem is structured such that one is larger than the other. But the way the problem is phrased, maybe it's X - Y ≥ 200 or Y - X ≥ 200. But since the problem says "the difference... should be at least 200 units", it's |X - Y| ≥ 200.

But wait, looking back at the problem statement: "the difference in allocation between facility X and facility Y should be at least 200 units, ensuring balanced resource distribution across both facilities." Hmm, maybe that's a bit confusing. Wait, maybe the problem wants that the difference is at least 200, but that might not be balanced. Wait, maybe the problem is that they want to ensure that the allocation is balanced, but with a minimum difference. Or perhaps the problem is that they need to have a minimum difference to ensure that neither facility is too small. But I think the correct way is to model it as |X - Y| ≥ 200. However, since the problem says "the difference in allocation between X and Y should be at least 200 units", that's the absolute value. But in linear programming, we can't directly model absolute values. So, we need to split into two inequalities: X - Y ≥ 200 or Y - X ≥ 200. But that's two constraints. Alternatively, maybe the problem wants that X - Y ≥ 200 or Y - X ≥ 200, which is equivalent to |X - Y| ≥ 200.

But wait, maybe the problem is phrased in a way that the difference is at least 200, but perhaps in the problem's context, it's that X is at least 200 more than Y. But that's not clear. However, looking at the problem again, the user says: "the difference in allocation between facility X and facility Y should be at least 200 units, ensuring balanced resource distribution across both facilities." Hmm, maybe that's a mistake. If the difference is at least 200, then the resources are not balanced. But maybe the problem is that the difference is at least 200, but that's required to ensure that the allocation is balanced. Wait, maybe the problem is that the difference is at least 200, but that's to prevent one facility from being too small. For example, if X is 300 and Y is 100, the difference is 200, which meets the requirement. But if X is 200 and Y is 0, that's a difference of 200. But maybe that's not balanced. However, according to the problem statement, that's the requirement. So, regardless of that, we need to model the constraint as |X - Y| ≥ 200.

But how to model that in linear programming. Since OR-Tools can handle linear constraints, but absolute values are not linear. So, for |X - Y| ≥ 200, we can split into two constraints: X - Y ≥ 200 and Y - X ≥ 200. However, that would mean that X - Y ≥ 200 OR Y - X ≥ 200. Which is equivalent to |X - Y| ≥ 200. So, we need to add both constraints.

But wait, perhaps the problem is that the difference is at least 200. So, maybe the problem requires that X - Y ≥ 200. Because if it's Y - X ≥ 200, that would be the same as X - Y ≤ -200. But the problem says "difference in allocation between X and Y should be at least 200 units". So, the absolute value is required. Therefore, the two constraints X - Y ≥ 200 and Y - X ≥ 200. But that's redundant. Wait, no. Because if X - Y ≥ 200, then Y - X ≤ -200. So, the two constraints are X - Y ≥ 200 and Y - X ≥ 200. But that's impossible unless X - Y is exactly 200, but that's not possible. Wait, no. Because if X - Y ≥ 200, then Y - X ≤ -200. But the second constraint Y - X ≥ 200 would require that Y - X is ≥ 200, which would imply that X - Y ≤ -200. So, the two constraints together would imply that X - Y is ≥ 200 and ≤ -200, which is only possible if X - Y is exactly 200 and -200, which is impossible. So, this suggests that there's a mistake in my understanding.

Ah, right! So, the problem says that the difference in allocation between X and Y should be at least 200. That is, the absolute value of (X - Y) is ≥ 200. Therefore, the correct way to model this is to have two constraints: X - Y ≥ 200 OR Y - X ≥ 200. But in linear programming, we can't have logical ORs. So, we need to model both constraints. However, adding both X - Y ≥ 200 and Y - X ≥ 200 would be impossible, unless X - Y is both ≥ 200 and ≤ -200, which is only possible if X - Y = 0, which is not possible. Therefore, that's not the correct way. So, perhaps the problem is that the difference is at least 200, meaning that either X is at least 200 more than Y or Y is at least 200 more than X. Therefore, the correct constraints would be X - Y ≥ 200 or Y - X ≥ 200. But how to model this in linear programming? Well, in linear programming, we can't have logical ORs, but we can model this by adding both constraints. Wait, but that's not correct. Because if you add both X - Y ≥ 200 and Y - X ≥ 200, then the only solution is when X - Y ≥ 200 and Y - X ≥ 200. But that's impossible unless X - Y is both ≥ 200 and ≤ -200. Which is only possible if X - Y = 0. So that's not correct.

So, perhaps the problem is that the difference is at least 200, which is the same as X - Y ≥ 200 or Y - X ≥ 200. But how can we model that? Well, perhaps the problem actually requires that the difference is at least 200, but in reality, the problem might have intended that the difference is at least 200 in one direction. For example, maybe the problem wants that X is at least 200 more than Y. But the problem statement is ambiguous. However, looking back at the problem statement, the user says "the difference in allocation between facility X and facility Y should be at least 200 units, ensuring balanced resource distribution across both facilities." Wait, perhaps that's a mistake. Because if the difference is at least 200, that would mean that one facility is significantly larger than the other, which might not be balanced. However, maybe the problem is that the difference is at least 200, but the company wants to ensure that neither facility is too small. For example, if Y is too small, then maybe it's not balanced. So, perhaps the constraint is that X - Y ≥ 200. But that would mean that X is at least 200 more than Y, which would make Y smaller than X. Alternatively, maybe it's Y - X ≥ 200. But without more context, it's hard to say.

Alternatively, perhaps the problem is that the difference is at least 200, but that is to ensure that the allocation is balanced. Wait, but that's contradictory. If the difference is at least 200, then the allocations are not balanced. But maybe the problem is that the difference is at least 200, which is a requirement for some other reason. For example, maybe the company wants to ensure that the facilities are not too similar, but that's unclear.

Alternatively, perhaps the problem's wording is wrong and the intended constraint is that the difference is at most 200. But that's not what the problem says. So, given that, perhaps the problem's constraint is that X - Y ≥ 200. Because if you have X - Y ≥ 200, then that would mean that X is at least 200 more than Y. But maybe the problem is that the difference is at least 200, but in that case, the problem may have intended that X is at least 200 more than Y, or Y is at least 200 more than X. But how to model that.

Alternatively, perhaps the problem has a typo and the intended constraint is that the difference is at most 200. But that's not what the problem says. So, given that, perhaps the problem is that the difference is at least 200, and that's the correct way. Therefore, to model that, the correct way is to split into two constraints: X - Y ≥ 200 and Y - X ≥ 200. But that's impossible. Therefore, perhaps the problem actually requires that X - Y ≥ 200 or Y - X ≥ 200. But how to model that in linear programming.

Alternatively, maybe the problem is that the difference is at least 200, and that's modeled as X - Y ≥ 200. But that would be only one direction. However, given that the problem says "difference in allocation between X and Y should be at least 200 units, ensuring balanced resource distribution across both facilities." That seems contradictory. Maybe the problem intended that the difference is at most 200? But that's not what it says. So perhaps I need to check the problem again.

Wait, the problem says "the difference in allocation between facility X and facility Y should be at least 200 units, ensuring balanced resource distribution across both facilities." Hmm, maybe the problem is that the difference is at least 200, but that is to ensure that both facilities are not too small. For example, if X is 500 and Y is 300, then the difference is 200. So, that's acceptable. But if X is 300 and Y is 100, the difference is 200, which is acceptable. But if X is 100 and Y is 300, then the difference is 200. So, in that case, the problem is ensuring that neither facility is too small. But how? Because in that case, the difference is 200. So, maybe the problem requires that the difference is at least 200, so that neither facility is too small compared to the other. For example, if Y is 500 and X is 300, then the difference is 200. But if Y is 500 and X is 300, then Y is larger. But maybe the problem requires that the difference is at least 200, so that both are not too small. But how to model that.

Alternatively, perhaps the problem's intention is that the difference is at least 200, but in reality, the correct constraint is that X - Y ≥ 200 or Y - X ≥ 200. However, since in linear programming, we can't have logical ORs, we need to model it as two separate constraints. But how can that be possible? Because adding both X - Y ≥ 200 and Y - X ≥ 200 would be impossible. Therefore, there's a mistake in the problem's constraints. Alternatively, perhaps the problem actually requires that the difference is at least 200, which is modeled as X - Y ≥ 200 and Y - X ≥ 200. But that's impossible, so the problem is infeasible. But that can't be right.

Alternatively, maybe the problem's intended constraint is that the difference is at least 200, but in reality, the correct way is to model it as X - Y ≥ 200. Because if you have X - Y ≥ 200, then Y ≤ X - 200. Which would ensure that X is at least 200 more than Y. But then, the problem says "ensuring balanced resource distribution across both facilities." Maybe the problem is that the company wants to ensure that neither facility is too small, so that they have a minimum difference. But if the difference is at least 200, then that would mean that the smaller of the two is at least 200 less than the larger. So, for example, if X is 700, then Y can be at most 500 (since X + Y ≤ 1000). But if X is 700, then Y can be up to 300 (since 700 + 300 = 1000). Then, the difference between X and Y is 400, which is more than 200. But if X is 600 and Y is 400, then the difference is 200. So, that meets the requirement. But if X is 600 and Y is 300, then the difference is 300, which is more than 200. So, the constraint X - Y ≥ 200 would ensure that X is at least 200 more than Y, but that would mean that Y can't be too large. But maybe the problem intended that the difference is at least 200, but that's not clear.

Alternatively, perhaps the problem's constraint is that the difference is at least 200, but in reality, the problem requires that the difference is at least 200, but the way to model it is that X - Y ≥ 200 and Y - X ≥ 200. But that's impossible, so the problem is infeasible. But that's not possible because the problem says to find the minimum cost. Therefore, perhaps the problem's intended constraint is that X - Y ≥ 200. Or maybe Y - X ≥ 200. But since the problem says "difference in allocation between X and Y should be at least 200 units", maybe it's a mistake, and the correct constraint is that the difference is at most 200. But that's not what the problem says.

Alternatively, maybe the problem's constraint is that the difference is at least 200, but that is modeled as X - Y ≥ 200. Because that's one direction. So, let's assume that the problem requires that X - Y ≥ 200. Then, we can proceed. Alternatively, maybe the problem requires that Y - X ≥ 200. But how to know?

Alternatively, maybe the problem's constraint is that the difference is at least 200, and we can model it as X - Y ≥ 200 and Y - X ≥ 200. But that's impossible. Therefore, this suggests that the problem is infeasible, but that's not possible. Therefore, I must have misunderstood the constraint.

Let me re-read the problem statement.

The problem says:

- The difference in allocation between facility X and facility Y should be at least 200 units, ensuring balanced resource distribution across both facilities.

Ah, perhaps the problem is that the difference is at least 200, but that's to ensure that the allocation is balanced. That seems contradictory. Maybe the problem is that the difference is at least 200, which ensures that both facilities are not too small. For example, if the difference is at least 200, then the smaller of the two is at least 200 less than the larger. So, for example, if X is 500 and Y is 300, the difference is 200. But that would mean that Y is 300, which is not too small. But if X is 700 and Y is 500, then the difference is 200. But that's also acceptable. However, if X is 500 and Y is 300, then the total is 800, which is under 1000. But if the total is 1000, then X + Y = 1000. So, if X - Y ≥ 200, then X + Y = 1000. So, X - Y ≥ 200. Then, adding these two equations:

X + Y = 1000

X - Y ≥ 200

Adding both equations:

2X ≥ 1200 → X ≥ 600.

Then Y = 1000 - X ≤ 400.

So, X is between 600 and 700 (since X can't be more than 700). So, in this case, the constraint X - Y ≥ 200 would mean that X is at least 600 and Y is at most 400.

Alternatively, if the constraint is Y - X ≥ 200, then Y is at least 200 more than X. Then, adding to X + Y ≤ 1000, we can get Y ≥ X + 200, and X + Y ≤ 1000. So substituting Y = X + 200 into the sum:

X + (X + 200) ≤ 1000 → 2X ≤ 800 → X ≤ 400. Then Y is at least 600. So, X is between 0 and 400, and Y between 600 and 1000. But Y can't exceed 500. So, Y is between 600 and 500, which is impossible. Therefore, this case is infeasible.

Therefore, the constraint Y - X ≥ 200 would lead to an infeasible problem because Y can't exceed 500. So, that suggests that the correct constraint is X - Y ≥ 200. Because that allows feasible solutions.

So, given that, the problem's constraint is that X - Y ≥ 200. Therefore, we need to add that constraint.

But then why does the problem say "ensuring balanced resource distribution across both facilities"? Because if X is much larger than Y, that might not be balanced. However, given that the problem states that this is a requirement, we have to follow it.

So, now, the constraints are:

1. X + Y ≤ 1000

2. 3X - 2Y ≥ 0 → 3X ≥ 2Y → Y ≤ (3/2)X

3. X - Y ≥ 200

4. X ≤ 700

5. Y ≤ 500

Also, X and Y are integers ≥ 0.

Additionally, the cost is 50X + 30Y, which we need to minimize.

So, the problem is to minimize 50X + 30Y, subject to the constraints above.

Now, the next step is to model this in Python using OR-Tools. The user wants to use the SCIP solver, but I think that OR-Tools uses the SCIP solver as part of its API. So, the code should use the linear solver, set up the variables, add the constraints, and solve.

But wait, the problem says to use Google OR-Tools and the solver SCIP. So, the code should be using the SCIP solver. However, the OR-Tools' SCIP solver is part of the Python API. So, the code will need to import the solver, create variables, add constraints, and solve.

But also, since the problem requires that X and Y are integers, we need to make them integer variables.

So, the steps for the code:

1. Import the necessary modules: from ortools.linear_solver import pywraplp.

But wait, the user says to use SCIP. However, in OR-Tools, the solver is called "SCIP" in the context of the Python API. So, the code should create a solver instance with the SCIP solver.

Wait, the code should be:

solver = pywraplp.Solver.CreateSolver('scip')

But I need to check the correct way to create the solver. However, in the OR-Tools Python API, the SCIP solver is available as 'scip'.

So, the code would start with:

from ortools.linear_solver import pywraplp

solver = pywraplp.Solver.CreateSolver('scip')

if not solver:
    print('Solver not available.')
    exit()

Then, create variables X and Y as integers, with lower bounds 0, upper bounds 700 and 500 respectively.

Then add the constraints:

X + Y <= 1000

3X - 2Y >= 0

X - Y >= 200

X <= 700

Y <= 500

Also, X and Y are integers.

Then, the objective function is 50X + 30Y, to be minimized.

Once the problem is set up, call solver.Solve() and then print the objective value.

But since the problem requires that the allocations are integers, the variables should be integer variables.

Now, the code:

Let me write the code step by step.

First, import the necessary modules.

Then, create the solver.

Then, create variables X and Y as integers.

Then, add constraints.

Then, set the objective.

Then, solve.

Then, check if the solution is feasible. If not, print 'No Best Solution'.

But how to check if the solution is feasible? Well, in OR-Tools, after solving, you can check if the solver found a feasible solution. If not, then print the message.

But the problem says that if the problem is infeasible or unbounded, print 'No Best Solution'.

But given the constraints, the problem is feasible. Let's see.

For example, possible solution:

Let me think. Let's find a feasible solution.

Let me try X = 700, Y = 300.

Check constraints:

X + Y = 1000. Okay.

3X - 2Y = 2100 - 600 = 1500 ≥ 0. Okay.

X - Y = 400 ≥ 200. Okay.

X ≤ 700, Y ≤ 500. Y is 300, okay.

So that's a feasible solution.

The cost is 50*700 + 30*300 = 35000 + 9000 = 44000.

But maybe there's a better solution.

Another example: X = 600, Y = 400.

But X + Y = 1000. Check 3X - 2Y = 1800 - 800 = 1000 ≥ 0. X-Y=200, which meets the constraint. Y is 400, which is within 500. So that's feasible. The cost is 50*600 + 30*400 = 30000 + 12000 = 42000. That's better.

Another solution: X = 650, Y = 450. Wait, X + Y = 1100, which exceeds 1000. Not allowed.

So, X + Y must be 1000. Because the first constraint is X + Y ≤ 1000, but maybe it's better to have X + Y = 1000. Because the cost is minimized when we use as much as possible of the cheaper resource. Since Y has a lower cost per unit (30 vs 50), perhaps we want to allocate as much as possible to Y. But the constraints may prevent that.

But the constraints are:

X - Y ≥ 200 → X ≥ Y + 200.

Also, X + Y ≤ 1000.

So, substituting X = Y + 200 into X + Y ≤ 1000:

Y + 200 + Y ≤ 1000 → 2Y ≤ 800 → Y ≤ 400.

So, Y can be up to 400. So, X = 400 + 200 = 600.

So, the maximum Y can be is 400, with X being 600. Which is the previous example.

But what if Y is less than 400? Then X can be higher. For example, if Y is 300, X is 500. But that's X + Y = 800, which is under 1000. So, maybe there's a way to have more Y. But since the constraint is X - Y ≥ 200, then X can be higher than Y + 200, but then the sum X + Y can be up to 1000. For example, if X is 700, Y is 300. So, X + Y is 1000.

But in that case, the cost is 50*700 + 30*300 = 35000 + 9000 = 44000. Which is worse than the case where X is 600 and Y is 400, which gives a cost of 42000.

So, the optimal solution might be X=600, Y=400. But let's check other possibilities.

What if Y is 400, X is 600. That's the case.

But what if Y is 350, X is 550. Then X + Y = 900, which is under 1000. But then, we could allocate the remaining 100 units to Y, but that would require X to be 550, Y 350 + 100 = 450. Wait, but then X - Y = 550 - 450 = 100, which is less than 200. So that would violate the constraint. So, that's not allowed.

Alternatively, if we have X = 600, Y = 400. Then, the sum is 1000, and X - Y is 200. So that's exactly meeting the constraint.

But what if we have Y = 400, X = 600. So, that's the minimal X - Y. So, that's the minimum difference.

So, in this case, the cost is 42000.

But perhaps there's a better solution. Let's think.

Suppose we have Y = 500. Then, X must be at least 500 + 200 = 700. But X is limited to 700. So, X = 700, Y = 500. Then X + Y = 1200, which is over 1000. Not allowed. So, that's not feasible.

So, if Y = 500, then X must be at least 700. But X + Y would be 700 + 500 = 1200, which is more than 1000. So, that's not allowed. So, the maximum Y can be is 400, as before.

Another possibility: suppose Y is 350. Then X must be at least 350 + 200 = 550. X + Y = 550 + 350 = 900. Then, we can add 100 more to Y, making Y = 450. But then, X would be 550, and X - Y = 100 < 200. Which is invalid. So, that's not allowed.

Alternatively, to increase Y, we need to increase X by 200. For example, if Y is 350, then X is 550. Then, we can't increase Y beyond 350 + (1000 - (550 + 350)) = 1000 - 900 = 100. So, adding 100 to Y would make Y = 450, but X would need to be 550 + 100 = 650. But then X - Y = 650 - 450 = 200, which is okay. Wait, but how?

Wait, X + Y must be ≤ 1000. So, if we have X = 650, Y = 350, then X + Y = 1000. But then, X - Y = 300 ≥ 200. So that's allowed. But then, Y is 350. But then, can we increase Y to 400? Let's see.

If X is 600, then Y can be 400. Which is allowed.

So, the case X=600, Y=400 is better.

So, the optimal solution is likely X=600, Y=400, cost 42000.

But let's check if there are other possibilities.

Another possible case: X=650, Y=450. But X + Y = 1100 > 1000. Not allowed.

If X=600, Y=400, then the sum is 1000. So that's allowed.

What about X=625, Y=375? Then X + Y = 1000. X-Y=250 ≥ 200. That's allowed. The cost is 50*625 + 30*375 = 31250 + 11250 = 42500. Which is higher than 42000.

So, worse than the previous case.

Another case: X=550, Y=350. X + Y = 900. Then, the remaining 100 units can be allocated to Y. But then X - Y = 550 - (350 + 100) = 550 - 450 = 100 < 200. So, not allowed.

So, to increase Y, we need to increase X by 200. So, for example, if we have Y=350, X=550, then we can't increase Y without increasing X. So, if we increase X by 200 to 750, but that's over the maximum X of 700. So, not allowed.

So, the maximum Y is 400, with X=600.

But what if we have Y=400 and X=600? Then, that's the case.

But what about Y=400, X=600. Are there other constraints?

Check 3X - 2Y = 3*600 - 2*400 = 1800 - 800 = 1000 ≥ 0. Yes.

So, this is feasible.

So, the minimal cost is 42000.

But wait, maybe there's a case where X is less than 600 and Y is higher than 400, but still meeting the constraints.

Wait, but Y is limited to 500. Let's see.

Suppose Y is 450. Then, X must be at least 450 + 200 = 650. Then, X + Y = 650 + 450 = 1100, which is over 1000. Not allowed.

So, that's not feasible.

Alternatively, if Y is 400, then X can be 600.

If Y is 390, then X must be at least 390 + 200 = 590. Then, X + Y = 590 + 390 = 980. Then, we can allocate the remaining 20 units to Y, making Y = 410. But then X must be 590 + 20 = 610. Then, X - Y = 610 - 410 = 200. Which is allowed. So, X=610, Y=410. Check X + Y = 1020? No, 610 + 410 = 1020, which is over 1000. So, that's not allowed.

So, we can't add those 20 units. Therefore, to increase Y, we need to decrease X. Wait, but that would decrease the difference.

So, for example, if Y is 400, X is 600. Then, if we want to increase Y, we need to increase X by 200, but that would make X=800, which is over the maximum of 700.

So, that's not allowed.

Alternatively, if we decrease X by some amount, but that would require increasing Y by the same amount. But then, the difference X-Y would be 200 - 2*delta, which would be less than 200. So, that's not allowed.

Therefore, the only feasible case where Y is higher than 400 is not possible. Hence, the maximum Y is 400.

So, the minimal cost is 42000.

But the problem says that the allocations must be integers. But in the case of X=600, Y=400, they are integers.

So, the minimal cost is 42000.

But the problem says to round to the nearest whole number. Since 42000 is already an integer, the answer is 42000.

But wait, maybe there's a better solution. Let's think again.

What if we have X=600, Y=400. That's 600 + 400 = 1000. All constraints are met.

But what if X=601, Y=399?

Then, X + Y = 999 + 1 = 1000? Wait, 601 + 399 = 1000. Yes.

Check constraints:

X - Y = 2. Which is less than 200. So, that's not allowed. So, that's not feasible.

So, the difference must be at least 200.

So, for X=600, Y=400, the difference is 200. So that's the minimal possible.

But maybe there's a way to have X=600, Y=400, which is the minimal cost.

But what if there is a solution where X is higher than 600 and Y is higher than 400, but the sum is less than 1000. For example, X=650, Y=350. Then, sum is 1000. X-Y=200. So, that's allowed. The cost is 50*650 + 30*350 = 32500 + 10500 = 43000. Which is worse than 42000.

Another example: X=625, Y=375. Sum is 1000. X-Y=250. Cost is 50*625 + 30*375 = 31250 + 11250 = 42500. Worse than 42000.

Another case: X=550, Y=350. Sum is 900. But we can add 100 units to Y, but then X must be increased by 100 to keep the difference of 200. So, X becomes 650, Y=450. But sum is 1100, which is over. Not allowed.

So, that's not feasible.

So, the minimal cost is 42000.

But wait, what about X=600, Y=400.

But what if we have Y=400, X=600, and then we can't increase Y. So, this is the optimal.

Thus, the answer should be 42000.

But to make sure, let's run the code.

Now, the code:

We need to create variables X and Y as integers.

Constraints:

X + Y <= 1000.

3X - 2Y >= 0.

X - Y >= 200.

X <= 700.

Y <= 500.

Also, X >= 0, Y >= 0.

So, the code:

from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('scip')
    if not solver:
        print('Solver not available.')
        return

    # Create variables
    x = solver.NumVar(0, 700, 'X')
    y = solver.NumVar(0, 500, 'Y')

    # Since the problem requires integer variables, set the solver to integer
    solver.SetNumVariables(2)
    solver.SetIntegerVariables(x, y)

    # Constraints
    # X + Y <= 1000
    solver.Add(x + y <= 1000)

    # 3X - 2Y >= 0
    solver.Add(3 * x - 2 * y >= 0)

    # X - Y >= 200
    solver.Add(x - y >= 200)

    # X <= 700 (already set in the variable)
    # Y <= 500 (already set in the variable)

    # Objective function
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x, 50)
    objective.SetCoefficient(y, 30)

    # Solve
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        print(f"The optimal total cost is {int(objective.Value())}")
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

But wait, the code may not be correct. Because the variables are created with upper bounds, but the solver may not handle the integer variables correctly. Also, in the code, the solver.SetIntegerVariables(x, y) is not correct. Because the solver.NumVar creates variables with integer or continuous type. But in the code above, the variables are created as continuous, but we need to make them integers. So, the code should be:

When creating the variables, we can set them to be integer.

Wait, in OR-Tools, the NumVar method can take a type. But in the code above, the variables are created with the upper bound, but by default, they are continuous. So, to make them integers, we need to set them as integer variables.

So, the correct way is:

x = solver.NumVar(0, 700, 'X')
y = solver.NumVar(0, 500, 'Y')

Then, set them to be integer variables.

But how to do that? The code should set the variables to be integers. So, perhaps:

x = solver.IntVar(0, 700, 'X')
y = solver.IntVar(0, 500, 'Y')

But in the OR-Tools API, the NumVar is for continuous variables. The IntVar is for integer variables.

Ah, right. So, the code should use IntVar instead of NumVar for integer variables.

So, the correct code for creating variables is:

x = solver.IntVar(0, 700, 'X')
y = solver.IntVar(0, 500, 'Y')

Then, the code is correct.

So, the code should be modified.

But in the previous code, the line:

x = solver.NumVar(0, 700, 'X')

is incorrect. Because we need to use IntVar.

So, the corrected code would be:

from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('scip')
    if not solver:
        print('Solver not available.')
        return

    # Create integer variables
    x = solver.IntVar(0, 700, 'X')
    y = solver.IntVar(0, 500, 'Y')

    # Constraints
    solver.Add(x + y <= 1000)
    solver.Add(3 * x - 2 * y >= 0)
    solver.Add(x - y >= 200)

    # Objective
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x, 50)
    objective.SetCoefficient(y, 30)

    # Solve
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        print(f"The optimal total cost is {int(objective.Value())}")
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

But wait, the solver is SCIP. However, in some cases, the SCIP solver may not support integer variables, but OR-Tools should handle it.

But according to the problem statement, the code should print only the optimal objective value, or 'No Best Solution'.

But in the code, the variables are integers, so the solver should find the optimal solution.

Testing this code, when run, should give 42000.

But to confirm, let's think: the optimal solution is x=600, y=400, which is feasible.

But let's check the constraints:

x + y = 1000.

3x - 2y = 1800 - 800 = 1000 ≥ 0.

x - y = 200 ≥ 200.

x <= 700, y <= 500. All constraints are met.

So, the code should find this solution.

Therefore, the answer should be 42000.

So, the Python code is as written above.

But the problem says to print only the optimal objective value, rounded to the nearest whole number. Since the code uses objective.Value(), which is a float, but in the case of integer variables, it should be integer. So, converting to int is correct.

So, the code should output 42000.

Therefore, the code is correct.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('scip')
    if not solver:
        print('Solver not available.')
        return

    # Create integer variables
    x = solver.IntVar(0, 700, 'X')
    y = solver.IntVar(0, 500, 'Y')

    # Constraints
    solver.Add(x + y <= 1000)
    solver.Add(3 * x - 2 * y >= 0)
    solver.Add(x - y >= 200)

    # Objective function
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x, 50)
    objective.SetCoefficient(y, 30)

    # Solve
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        print(int(round(objective.Value())))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```
