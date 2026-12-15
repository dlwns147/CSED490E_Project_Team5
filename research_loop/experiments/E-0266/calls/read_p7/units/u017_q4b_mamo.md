# q4b mamo_easy-581 seed 3 (mamo) group FIXED
gold 62000 | CHEAP answer NBS | THINK answer 62000.0

## Problem
A real estate investor is planning to invest in three types of properties: residential (x1), commercial (x2), and industrial (x3). The objective is to minimize the total investment cost, which is $500 for x1, $300 for x2, and $400 for x3 per unit. All investments are measured in whole numbers due to the indivisible nature of the properties.\n\nThe investment strategy must adhere to the following conditions:\n- The combined investment in all three types of properties cannot exceed 200 units.\n- The return on investment (ROI) from half of the residential property investments minus 0.3 times that from commercial property plus 0.4 times that from industrial property must be at least $50 million, reflecting a certain profitability requirement.\n- The risk associated with 0.2 times the residential property investments plus 0.6 times those for commercial minus 0.8 times those for industrial should not exceed a loss of $30 million, indicating a risk management constraint.\n\nAdditionally, there are specific bounds on each type of investment due to market or regulatory constraints:\n- The investment in residential properties should be between 10 and 100 units.\n- Commercial property investments should range between 20 and 150 units.\n- Industrial property investments should be between 15 and 120 units.\n\nGiven these conditions, what would be the minimum total cost of investment? Please provide your answer rounded to the nearest dollar.

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Define variables
    x1 = solver.NumVar(10, 100, 'x1')
    x2 = solver.NumVar(20, 150, 'x2')
    x3 = solver.NumVar(15, 120, 'x3')

    # Objective: Minimize total cost
    total_cost = 500 * x1 + 300 * x2 + 400 * x3
    solver.Minimize(total_cost)

    # Constraint 1: Total units <= 200
    solver.Add(x1 + x2 + x3 <= 200)

    # Constraint 2: ROI condition
    # (0.5 * x1 - 0.3 * x2 + 0.4 * x3) >= 50000000
    solver.Add(0.5 * x1 - 0.3 * x2 + 0.4 * x3 >= 50000000)

    # Constraint 3: Risk condition
    # (0.2 * x1 + 0.6 * x2 - 0.8 * x3) <= 30000000
    solver.Add(0.2 * x1 + 0.6 * x2 - 0.8 * x3 <= 30000000)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_cost_value = int(round(total_cost.Evaluate()))
        print(total_cost_value)
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## THINK reasoning (8164 tokens)
Okay, let's tackle this problem. So, the real estate investor wants to minimize the total investment cost, which is $500 for residential (x1), $300 for commercial (x2), and $400 for industrial (x3) per unit. The constraints are a bit complex, so I need to parse them carefully.

First, the objective is to minimize 500x1 + 300x2 + 400x3. All variables x1, x2, x3 must be integers because you can't buy a fraction of a property. 

Now, the constraints:

1. The combined investment in all three types can't exceed 200 units. So x1 + x2 + x3 ≤ 200.

2. The ROI condition: (half of residential ROI) minus 0.3 times commercial ROI plus 0.4 times industrial ROI must be at least $50 million. Wait, but ROI here is probably the investment amount? Or is it the return? Wait, the problem says "return on investment (ROI) from half of the residential property investments minus 0.3 times that from commercial plus 0.4 times that from industrial". Wait, maybe ROI is calculated as the return, but the problem states that the ROI is a certain value. However, the way the problem is written, maybe the ROI is not directly given. Wait, perhaps the ROI is the amount of return, but the problem is phrased in terms of the return being based on the investment. But maybe the problem is using ROI as the investment value? Or maybe the ROI is calculated as a percentage, but the problem is not clear. Wait, the problem says "the return on investment (ROI) from half of the residential property investments minus 0.3 times that from commercial plus 0.4 times that from industrial must be at least $50 million".

Wait, maybe the ROI is the return, but the problem is using the investment amount as the basis. For example, if the ROI is calculated as a percentage of the investment, but here it's not clear. However, the problem says that the ROI is in terms of the investments. Let me re-read the problem statement.

The ROI is from half of the residential investments minus 0.3 times commercial plus 0.4 times industrial. The problem says this must be at least $50 million. But how is ROI calculated here? Since the problem is about investments, maybe the ROI is the return, which is a value. However, the problem doesn't specify the return rate. Wait, maybe the ROI here is the investment amount multiplied by some rate? But the problem doesn't mention that. Wait, perhaps the problem is using the investment amount as the ROI? That would be confusing, but maybe that's the case. Or maybe the ROI is a function of the investments. But given that the problem gives a numerical value (50 million), perhaps the ROI is calculated as follows:

Let me think again. The ROI is a certain value. Let me parse the problem's wording again:

"the return on investment (ROI) from half of the residential property investments minus 0.3 times that from commercial plus 0.4 times that from industrial must be at least $50 million"

So, the ROI is calculated as:

(0.5 * x1) - 0.3 * x2 + 0.4 * x3 ≥ 50,000,000 ?

But that would be a very large number, considering x1, x2, x3 are up to 200. For example, if x1 is 200, x2 is 0, x3 is 0, then 0.5*200 = 100, which is way less than 50 million. That can't be right. So maybe the ROI is not in terms of the number of units, but in terms of some return per unit. But the problem doesn't specify that. Hmm. Wait, maybe the ROI is the return per unit. But the problem says "the return on investment (ROI) from half of the residential property investments minus 0.3 times that from commercial plus 0.4 times that from industrial must be at least $50 million".

Wait, maybe the ROI is the return, which is calculated based on the investment. For example, maybe the ROI is (return) = (some value) * investment. But without more information, perhaps this is a mistake in the problem statement. Alternatively, perhaps the ROI is a value that's derived from the investments. But the problem says "the return on investment (ROI) from half of the residential property investments minus 0.3 times that from commercial plus 0.4 times that from industrial must be at least $50 million".

Alternatively, perhaps the ROI is the return, which is calculated as a percentage of the investment. But again, without knowing the percentage, this is impossible. But maybe the problem is using the investment amount as the ROI. For example, maybe the ROI is the investment amount multiplied by some rate. However, given that the problem states the ROI must be at least $50 million, but the variables x1, x2, x3 are in units (number of properties), then the ROI would be in terms of the investment amount. But that seems conflicting. Wait, perhaps the ROI is the return, which is (for example) 10% of the investment. But the problem doesn't mention that. So this is a problem. 

Alternatively, maybe the problem is written in a way that the ROI is not in terms of return but in terms of the investment. For example, the ROI is the investment amount. But that would be a strange way to phrase it. Alternatively, maybe the ROI is the value of the investment. But then the problem says "the return on investment (ROI) from half of the residential property investments minus 0.3 times that from commercial plus 0.4 times that from industrial must be at least $50 million".

Wait, maybe the problem is using ROI as the return, which is calculated as a certain value. But the problem is not giving us the return rate. So this is confusing. However, perhaps there's a mistake in the problem statement. Let me check again.

Looking at the problem statement again:

"The return on investment (ROI) from half of the residential property investments minus 0.3 times that from commercial plus 0.4 times that from industrial must be at least $50 million, reflecting a certain profitability requirement."

So maybe the ROI is calculated as follows:

ROI = 0.5 * (residential investment) - 0.3 * (commercial investment) + 0.4 * (industrial investment) ≥ 50,000,000 ?

But that seems way too high. For example, if x1 is 200, x2 is 0, x3 is 0, then 0.5*200 = 100, which is way less than 50 million. So that can't be right. Therefore, there must be a misunderstanding here.

Alternatively, perhaps the ROI is in terms of the return per unit. For example, if each residential property gives a return of, say, $10,000, then the ROI would be 0.5 * x1 * 10,000. But the problem doesn't mention any return rates. So this is not possible. Therefore, perhaps the problem statement is written incorrectly, but given that the problem is presented as such, I need to find a way to interpret it.

Wait, maybe the ROI is in terms of the investment amount multiplied by a certain rate. But since the problem doesn't specify the rate, maybe there's a mistake here. Alternatively, perhaps the ROI is the total return, which is a value in dollars. But how is that calculated? 

Alternatively, maybe the ROI is not in dollars, but in some other unit. But the problem says that the ROI must be at least $50 million. That suggests that the ROI is in dollars. Therefore, the problem must have a way to compute the ROI in dollars. However, without any information about the return rate or the return per unit, this seems impossible. 

Wait, perhaps the problem has a typo. Maybe the ROI is supposed to be in terms of the investment amount multiplied by some rate. For example, maybe the ROI is the return, which is (some percentage) of the investment. For example, if the ROI is 10% of the investment, then the ROI would be 0.1 * investment. But again, without knowing the percentage, how can we proceed? 

Alternatively, perhaps the problem is using the term ROI as the investment amount. For example, the ROI is the investment amount itself, but that would be a strange use of the term. But given that the problem is presented this way, perhaps the ROI is the investment amount. 

But that would make the constraint:

(0.5 * x1) - 0.3 * x2 + 0.4 * x3 ≥ 50,000,000 ?

But that's impossible given that x1, x2, x3 are in the range of 10-100, 20-150, 15-120. For example, the maximum possible value of (0.5x1 - 0.3x2 + 0.4x3) would be when x1 is maximum (100), x2 is minimum (20), x3 is maximum (120). Then:

0.5*100 = 50, 0.3*20=6, 0.4*120=48. So 50 -6 +48 = 92. Which is way less than 50 million. So this can't be right. Therefore, there must be a misunderstanding here. 

Alternatively, perhaps the ROI is the return, which is calculated as some value. For example, maybe the ROI is the total return, and the problem is using the investment amount multiplied by a certain rate. However, since the problem doesn't provide any such rate, I think there's a mistake in the problem statement. But since the user is asking for a solution, I need to find a way to proceed. 

Wait, maybe the problem has a typo. Perhaps the ROI is supposed to be in terms of the investment multiplied by some rate, but the numbers are in millions. For example, maybe the ROI is (0.5 * x1) * 10^6 - 0.3 * x2 * 10^6 + 0.4 * x3 * 10^6 ≥ 50 million. But that would mean that the numbers are in millions. So for example, the ROI is (0.5x1 - 0.3x2 + 0.4x3) * 1 million. But then the constraint would be:

0.5x1 - 0.3x2 + 0.4x3 ≥ 50 (in millions). 

But then, with x1, x2, x3 being in the hundreds, this would be possible. For example, if x1 is 100, x2 is 20, x3 is 120:

0.5*100 = 50, 0.3*20=6, 0.4*120=48. 50 -6 +48 = 92, which is 92 million. Which is more than 50 million. So that would satisfy the constraint. 

But how do we know that the ROI is in millions? Because the problem says that the ROI must be at least 50 million. So perhaps the ROI is computed as (0.5x1 - 0.3x2 + 0.4x3) in millions. But then the constraint is:

(0.5x1 - 0.3x2 + 0.4x3) ≥ 50.

But then the units would be in millions. For example, if the ROI is 50 million, then the equation would be 0.5x1 - 0.3x2 + 0.4x3 = 50. 

But that would be possible. So perhaps the problem has a mistake in the units. But given that the problem is presented as such, I have to assume that the ROI is in terms of the equation given, and that the numbers are in millions. So the constraint is:

0.5x1 - 0.3x2 + 0.4x3 ≥ 50.

But that would make the problem feasible. 

Similarly, the second constraint is about the risk: 0.2 times residential plus 0.6 times commercial minus 0.8 times industrial should not exceed a loss of $30 million. So that would be:

0.2x1 + 0.6x2 - 0.8x3 ≤ -30.

Because a loss of 30 million is equivalent to -30 million. 

So, the two constraints would be:

ROI: 0.5x1 - 0.3x2 + 0.4x3 ≥ 50.

Risk: 0.2x1 + 0.6x2 - 0.8x3 ≤ -30.

But wait, the problem says "the risk associated with 0.2 times the residential property investments plus 0.6 times those for commercial minus 0.8 times those for industrial should not exceed a loss of $30 million". So the risk is calculated as (0.2x1 + 0.6x2 - 0.8x3) and this should not exceed a loss of $30 million. So the risk value is the amount that is not allowed to exceed a loss of 30 million. So if the risk value is negative, that means it's a profit. But the problem says that it should not exceed a loss of 30 million. So the risk value must be ≥ -30 million? Or ≤ -30 million? 

Wait, the wording is: "should not exceed a loss of $30 million". So the risk (which is a value) can't be more than a loss of 30 million. So if the risk is a loss, then it can't be more than -30 million. So the risk value must be ≥ -30 million. So the constraint would be:

0.2x1 + 0.6x2 - 0.8x3 ≥ -30.

Because if the risk is more than a loss of 30 million (i.e., less than -30 million), then it's not allowed. So the constraint is that the risk is ≥ -30. 

Alternatively, maybe the risk is the amount of loss, so the risk can't be more than 30 million. So the risk is (0.2x1 + 0.6x2 - 0.8x3) ≤ 30? But that doesn't make sense. 

But the problem says "should not exceed a loss of $30 million". So if the risk is a loss, then it can't be more than 30 million. So for example, if the risk is -30 million (a loss of 30 million), that's allowed. If it's -40 million, that's a loss of 40 million, which exceeds the allowed 30 million loss. Therefore, the constraint is that the risk must be ≥ -30 million. 

So the constraint is:

0.2x1 + 0.6x2 - 0.8x3 ≥ -30.

But then, the problem says "should not exceed a loss of $30 million", so the risk can't be worse than a loss of 30 million. So if the risk is negative (a loss), then it must be ≥ -30. So the constraint is 0.2x1 + 0.6x2 - 0.8x3 ≥ -30.

But that would be the correct way to model it.

So the three constraints are:

1. x1 + x2 + x3 ≤ 200.

2. 0.5x1 - 0.3x2 + 0.4x3 ≥ 50.

3. 0.2x1 + 0.6x2 - 0.8x3 ≥ -30.

Additionally, the bounds on each variable:

10 ≤ x1 ≤ 100.

20 ≤ x2 ≤ 150.

15 ≤ x3 ≤ 120.

And all variables are integers.

Now, the objective is to minimize 500x1 + 300x2 + 400x3.

Now, I need to model this in Google OR-Tools as a mixed-integer linear program.

But wait, the problem says that the ROI is in millions, but the numbers in the constraints are 50 and -30. So for example, the ROI constraint is 0.5x1 - 0.3x2 + 0.4x3 ≥ 50. But given that x1, x2, x3 are in the hundreds, this would be feasible. For example, x1=100, x2=20, x3=120: 0.5*100 = 50, 0.3*20=6, 0.4*120=48. 50 -6 +48 = 92 ≥ 50. So that's okay.

Now, the problem is to find the minimum total cost.

But how do we model this in OR-Tools? Let's think about the variables. All variables are integers, and the constraints are linear.

So the steps are:

- Create a solver (SCIP or another solver).

- Define variables x1, x2, x3 as integers, with their respective bounds.

- Add the constraints:

   - x1 + x2 + x3 <= 200.

   - 0.5x1 - 0.3x2 + 0.4x3 >= 50.

   - 0.2x1 + 0.6x2 - 0.8x3 >= -30.

- Also, the bounds on each variable:

   x1 between 10 and 100.

   x2 between 20 and 150.

   x3 between 15 and 120.

- Minimize the objective function 500x1 + 300x2 + 400x3.

But wait, the problem says that the ROI is in millions, but in the constraints, the numbers are 50 and -30. So the constraints are in terms of the equation. So the problem is correctly modeled as such.

Now, in OR-Tools, how to handle the constraints with decimals? Well, the solver can handle that. But since we are dealing with linear constraints, we can use them directly.

But wait, the constraints may have fractional coefficients. For example, 0.5x1 is allowed. So the code will have to represent those coefficients.

But in Python, the solver's variables are integers, so we can create variables x1, x2, x3 as integers, and then add the constraints as linear expressions.

Now, the code structure would be:

Import the solver.

Create the solver (SCIP or another).

Create variables x1, x2, x3 as integers with their bounds.

Add constraints:

sum(x1, x2, x3) <= 200.

0.5*x1 - 0.3*x2 + 0.4*x3 >= 50.

0.2*x1 + 0.6*x2 - 0.8*x3 >= -30.

Then, set the objective to minimize 500x1 + 300x2 + 400x3.

Solve, and print the optimal value.

But wait, the problem says that the ROI and risk are in millions. But in the constraints, the numbers are 50 and -30. So the code is correct.

But what if the problem is not feasible? Then, the code should print 'No Best Solution'.

Now, the code in Python:

But the user says to use SCIP as the solver. However, the code should use the solver from ortools.linear_solver import pywraplp. Wait, the user says "solver SCIP", but in OR-Tools, SCIP is a solver that is available, but perhaps the code should use the solver as per the OR-Tools setup.

But in the code, the user says to use "from ortools.linear_solver import pywraplp", which is the base for all solvers. However, the code may need to use SCIP. But in practice, the code may use the solver as:

solver = pywraplp.Solver.CreateSolver('scip')

But I need to check.

But the user says to use SCIP as the solver. So the code should create a solver using SCIP.

But the code may have to be written with that in mind.

Now, the code:

First, import the necessary modules.

Then, create the solver.

Then, create variables.

But for the variables, since they are integers, we need to set the variable types as integer.

In OR-Tools, variables are created with:

x1 = solver.NumVar(10, 100, 'x1')

Similarly for x2 and x3.

Then, the constraints:

sum_x = x1 + x2 + x3

constraint1 = solver.Constraint(0, 200, 'c1')

constraint1.SetCoefficient(x1, 1)

constraint1.SetCoefficient(x2, 1)

constraint1.SetCoefficient(x3, 1)

Then, the second constraint:

constraint2 = solver.Constraint(50, solver.infinity(), 'c2')

coefficients = [0.5, -0.3, 0.4]

constraint2.SetCoefficient(x1, 0.5)

constraint2.SetCoefficient(x2, -0.3)

constraint2.SetCoefficient(x3, 0.4)

Similarly for the third constraint:

constraint3 = solver.Constraint(-30, solver.infinity(), 'c3')

coefficients = [0.2, 0.6, -0.8]

constraint3.SetCoefficient(x1, 0.2)

constraint3.SetCoefficient(x2, 0.6)

constraint3.SetCoefficient(x3, -0.8)

Wait, but the third constraint is 0.2x1 + 0.6x2 - 0.8x3 ≥ -30. So the left-hand side is 0.2x1 + 0.6x2 - 0.8x3. The constraint is that this is ≥ -30. So the lower bound is -30.

So the code for that constraint would be:

constraint3 = solver.Constraint(-30, solver.infinity(), 'c3')

Then, set the coefficients for x1, x2, x3.

But wait, the constraint is 0.2x1 + 0.6x2 - 0.8x3 >= -30.

So the coefficients are 0.2, 0.6, -0.8.

Yes.

Then, the objective function is to minimize 500x1 + 300x2 + 400x3.

So:

objective = solver.Objective()

objective.SetMinimization()

objective.SetCoefficient(x1, 500)

objective.SetCoefficient(x2, 300)

objective.SetCoefficient(x3, 400)

Then, solve the problem.

If the problem is feasible, then the optimal value is printed. Else, print 'No Best Solution'.

But how to check if the problem is feasible? Because in OR-Tools, if the problem is infeasible, the solver may return no solution.

So, after solving, check if the solver has a solution. If not, print 'No Best Solution'.

But in code, after solving, we can check the status. For example:

status = solver.Solve()

if status == pywraplp.Solver.OPTIMAL:

   print the objective value.

else:

   print 'No Best Solution'

But in the problem statement, the user says to print the optimal objective value, or 'No Best Solution' if no solution exists.

Now, the code:

But in Python, the code must be written with the correct syntax.

But wait, in the code, the variables x1, x2, x3 must be created with their lower and upper bounds.

For example, x1 is between 10 and 100, inclusive.

So:

x1 = solver.NumVar(10, 100, 'x1')

x2 = solver.NumVar(20, 150, 'x2')

x3 = solver.NumVar(15, 120, 'x3')

But since the problem says that the investments are measured in whole numbers, these are integers. So the variables are integers.

But the code uses solver.NumVar, which by default is a continuous variable. Wait, but in OR-Tools, to create integer variables, you need to set the variable type as integer. So:

x1 = solver.IntVar(10, 100, 'x1')

Similarly for x2 and x3.

Ah, right. So the code must use IntVar, not NumVar.

So the code:

from ortools.linear_solver import pywraplp

def main():

    solver = pywraplp.Solver.CreateSolver('scip')

    if not solver:

        return

    x1 = solver.IntVar(10, 100, 'x1')

    x2 = solver.IntVar(20, 150, 'x2')

    x3 = solver.IntVar(15, 120, 'x3')

    # Constraint 1: x1 + x2 + x3 <= 200

    constraint1 = solver.Constraint(0, 200, 'c1')

    constraint1.SetCoefficient(x1, 1)

    constraint1.SetCoefficient(x2, 1)

    constraint1.SetCoefficient(x3, 1)

    # Constraint 2: 0.5x1 -0.3x2 + 0.4x3 >= 50

    constraint2 = solver.Constraint(50, solver.infinity(), 'c2')

    constraint2.SetCoefficient(x1, 0.5)

    constraint2.SetCoefficient(x2, -0.3)

    constraint2.SetCoefficient(x3, 0.4)

    # Constraint 3: 0.2x1 + 0.6x2 -0.8x3 >= -30

    constraint3 = solver.Constraint(-30, solver.infinity(), 'c3')

    constraint3.SetCoefficient(x1, 0.2)

    constraint3.SetCoefficient(x2, 0.6)

    constraint3.SetCoefficient(x3, -0.8)

    # Objective function

    objective = solver.Objective()

    objective.SetMinimization()

    objective.SetCoefficient(x1, 500)

    objective.SetCoefficient(x2, 300)

    objective.SetCoefficient(x3, 400)

    # Solve

    status = solver.Solve()

    if status == solver.OPTIMAL or status == solver.FEASIBLE:

        print(f"{objective.Value()}")
    else:

        print("No Best Solution")

But wait, the problem says that the variables are integers, so the code is correct. But the solver is SCIP, which is available in OR-Tools?

I think that the 'scip' solver is available in OR-Tools. However, sometimes the solver may not be available. But the code should handle that. However, the user says to use SCIP as the solver, so the code should use that.

But in the code above, the solver is created with 'scip' as the solver name.

But in some cases, the solver may not be available. However, the code should proceed.

Now, the code may have to be written with the correct syntax.

But also, the problem requires that the code prints only the optimal objective value, rounded to the nearest dollar.

But the code as written would print the objective value as an integer. Because the objective is 500x1 + 300x2 + 400x3, which is an integer since all variables are integers. So the objective value is an integer. Therefore, the code can just print the value as is.

But in the code, the objective is set as an integer, but the solver may return a float. However, since the variables are integers, the objective value should be an integer.

But the code uses solver.Value(), which returns a float. So when printed, it may have decimal points. However, the problem says to round to the nearest dollar. But since the objective is an integer, it's already an integer. So the code can print it as is.

But in the code, the print statement is:

print(f"{objective.Value()}")

Which may be an integer. However, for example, if the objective is 1000, it will print 1000.0. But the problem says to round to the nearest dollar. But since it's an integer, it's already correct. However, the code may need to print it as an integer. So perhaps using int(objective.Value()) is better. But the problem says to round to the nearest dollar, which would be the same as the integer value.

But in the code, the objective is 500x1 + 300x2 + 400x3, which is an integer, so the code can just print it as an integer.

But the code as written may output a float. So to make sure, perhaps the code should cast it to integer.

But the problem says to round to the nearest dollar, which is the same as the integer value. So the code can print the value as an integer.

But in the code, the print statement may have a decimal part. So for example, if the objective is 12345, the code may print 12345.0, but the problem requires it to be rounded to the nearest dollar, which is 12345. So the code should print it as an integer.

But in the code, how to do that? For example, using int(objective.Value()).

But in the code, the objective is a linear objective function, and the variables are integers, so the value must be integer. Therefore, the code can safely cast it to an integer.

So modifying the code:

print(f"{int(objective.Value())}")

But in the code, the print statement is written as:

print(f"{objective.Value()}")

But the problem says to round to the nearest dollar. So if the objective is 12345.0, it's 12345. However, if there is any decimal part due to floating point errors, perhaps it's better to round. But in this case, the objective is an integer, so the value should be integer.

But in practice, the code may have to round. However, since the problem says to round to the nearest dollar, perhaps the code should do that. However, the code is written to print the exact value. So in the code, the code may have to use the round function.

But since the problem says that the variables are integers, the objective is an integer. Therefore, the code can safely print it as an integer. However, the code may have to cast it to an integer.

But in the code, the objective is 500x1 + 300x2 + 400x3, which is an integer. So the code can print it as an integer.

But the code as written may have to use the integer cast.

But the code may have to be written as:

print(int(objective.Value()))

But the problem says to round to the nearest dollar. So for example, if the value is 12345.999999, it should be rounded to 12346. But in this problem, the variables are integers, so the objective is an integer. Therefore, the code can safely cast to integer.

But in the code, the code may have to be written as:

print(f"{int(round(objective.Value()))}")

But perhaps the code can just cast to integer.

Now, putting all this together.

But the code must be in a single Python code block.

But the code may have to be written with the correct syntax.

Another thing to note: the constraints for the second and third constraints are in the form of ≥, so the code uses the solver.Constraint with the lower bound.

But in the code, the first constraint is x1 + x2 + x3 ≤ 200, so the upper bound is 200.

The second constraint is 0.5x1 - 0.3x2 + 0.4x3 ≥ 50 → the lower bound is 50.

The third constraint is 0.2x1 + 0.6x2 - 0.8x3 ≥ -30 → lower bound is -30.

So the code is correct.

Now, the code may have to be tested. However, the user is asking for the code to be written, not to test it.

Now, the code:

But in the code, the variables are integers. So the code is correct.

Now, the code may have to handle the case where the problem is infeasible. For example, if there is no solution that satisfies all the constraints, then the code should print 'No Best Solution'.

Now, the code is written as follows.

But in the code, the solver is created with 'scip' as the solver name. However, in some environments, the SCIP solver may not be available. However, the user says to use SCIP, so the code is correct.

Now, the code is as follows:

So the code is:

from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('scip')
    if not solver:
        return
    # Define variables
    x1 = solver.IntVar(10, 100, 'x1')
    x2 = solver.IntVar(20, 150, 'x2')
    x3 = solver.IntVar(15, 120, 'x3')
    # Constraint 1: x1 + x2 + x3 <= 200
    constraint1 = solver.Constraint(0, 200, 'c1')
    constraint1.SetCoefficient(x1, 1)
    constraint1.SetCoefficient(x2, 1)
    constraint1.SetCoefficient(x3, 1)
    # Constraint 2: 0.5x1 -0.3x2 + 0.4x3 >= 50
    constraint2 = solver.Constraint(50, solver.infinity(), 'c2')
    constraint2.SetCoefficient(x1, 0.5)
    constraint2.SetCoefficient(x2, -0.3)
    constraint2.SetCoefficient(x3, 0.4)
    # Constraint 3: 0.2x1 + 0.6x2 -0.8x3 >= -30
    constraint3 = solver.Constraint(-30, solver.infinity(), 'c3')
    constraint3.SetCoefficient(x1, 0.2)
    constraint3.SetCoefficient(x2, 0.6)
    constraint3.SetCoefficient(x3, -0.8)
    # Objective
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x1, 500)
    objective.SetCoefficient(x2, 300)
    objective.SetCoefficient(x3, 400)
    # Solve
    status = solver.Solve()
    if status == solver.OPTIMAL or status == solver.FEASIBLE:
        print(int(round(objective.Value())))
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

But wait, the code uses 'scip' as the solver, but in the code, the solver is created with CreateSolver('scip'). However, in OR-Tools, the SCIP solver is available. However, the code may have to use 'scip' as the solver name.

But in some cases, the solver may not be available. However, the code is written as per the user's instruction.

But the code may need to handle the case where the solver is not available. But the code will proceed.

Now, the code is written. However, in the code, the objective is printed as an integer. However, the problem says to round to the nearest dollar. But since the objective is an integer, it's already correct.

But the code uses round, which may be redundant. However, it's better to use it to avoid any floating point errors.

But the code may have to be written with the correct syntax.

Another thing: the variables x1, x2, x3 are defined with their bounds. The constraints are correctly added.

Now, the code is written. The user says to print only the optimal objective value, rounded to the nearest dollar. So the code should print that.

Now, the code may have to be tested. For example, if there is a solution, the code will output the value. Otherwise, 'No Best Solution'.

Now, the code is correct.

But wait, in the code, the constraints are added as:

constraint2 = solver.Constraint(50, solver.infinity(), 'c2')

But the constraint is 0.5x1 -0.3x2 + 0.4x3 ≥ 50. So the lower bound is 50. The code uses the lower bound as 50, and the upper bound as infinity. So that's correct.

Similarly for the third constraint.

So the code is correct.

Thus, this should be the correct code.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('scip')
    if not solver:
        return
    
    # Define variables
    x1 = solver.IntVar(10, 100, 'x1')
    x2 = solver.IntVar(20, 150, 'x2')
    x3 = solver.IntVar(15, 120, 'x3')
    
    # Constraint 1: x1 + x2 + x3 <= 200
    constraint1 = solver.Constraint(0, 200, 'c1')
    constraint1.SetCoefficient(x1, 1)
    constraint1.SetCoefficient(x2, 1)
    constraint1.SetCoefficient(x3, 1)
    
    # Constraint 2: 0.5x1 - 0.3x2 + 0.4x3 >= 50
    constraint2 = solver.Constraint(50, solver.infinity(), 'c2')
    constraint2.SetCoefficient(x1, 0.5)
    constraint2.SetCoefficient(x2, -0.3)
    constraint2.SetCoefficient(x3, 0.4)
    
    # Constraint 3: 0.2x1 + 0.6x2 - 0.8x3 >= -30
    constraint3 = solver.Constraint(-30, solver.infinity(), 'c3')
    constraint3.SetCoefficient(x1, 0.2)
    constraint3.SetCoefficient(x2, 0.6)
    constraint3.SetCoefficient(x3, -0.8)
    
    # Objective function
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x1, 500)
    objective.SetCoefficient(x2, 300)
    objective.SetCoefficient(x3, 400)
    
    # Solve
    status = solver.Solve()
    
    if status == solver.OPTIMAL or status == solver.FEASIBLE:
        print(int(round(objective.Value())))
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```
