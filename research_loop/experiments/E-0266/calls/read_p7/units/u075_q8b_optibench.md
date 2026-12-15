# q8b optibench-180 seed 1 (optibench) group NOT_FIXED_same_wrong
gold 133200.0 | CHEAP answer 133333.33 | THINK answer 133333.33324799573

## Problem
An appliance company sells and installs refrigerators and stoves. Each refrigerator takes 60 minutes of mover time and 20 minutes of setup time. Each stove takes 45 minutes of mover time and 25 minutes of setup time. The company has available 20000 minutes of mover time and 13000 minutes of setup time. If the profit per refrigerator is $400 and the profit per stove is $260, how many of each should they sell in order to maximize profit?

## CHEAP code (no reasoning)
```python
import cvxpy as cp

# Define variables
x = cp.Variable()  # number of refrigerators
y = cp.Variable()  # number of stoves

# Objective function: maximize profit
profit = 400 * x + 260 * y
objective = cp.Maximize(profit)

# Constraints
# Mover time: 60x + 45y <= 20000
# Setup time: 20x + 25y <= 13000
# Non-negativity
constraints = [
    60 * x + 45 * y <= 20000,
    20 * x + 25 * y <= 13000,
    x >= 0,
    y >= 0
]

# Formulate and solve the problem
prob = cp.Problem(objective, constraints)
result = prob.solve()

# Check for optimal solution
if result == float('inf') or result == float('-inf'):
    print("No Best Solution")
else:
    print(f"{result:.2f}")

```

## THINK reasoning (9115 tokens)
Okay, let's tackle this problem. So, the appliance company wants to maximize their profit by selling refrigerators and stoves, given constraints on mover time and setup time. Hmm. I need to model this as a linear programming problem and then solve it using Python. 

First, I need to figure out the variables. Let me think: let's say x is the number of refrigerators and y is the number of stoves. The objective is to maximize profit, which is 400x + 260y. 

Now the constraints. Mover time: each refrigerator takes 60 minutes, each stove 45. Total mover time available is 20000. So 60x + 45y ≤ 20000. Then setup time: 20x + 25y ≤ 13000. Also, x and y can't be negative, so x ≥ 0, y ≥ 0. 

So this is a linear programming problem with two variables. The question is how to model this in Python. The user mentioned possible libraries like OR-Tools, cvxpy, or scipy.optimize. Let me think which one is easier here. 

Well, for a simple LP problem with two variables, any of them could work. Let's see. Maybe using cvxpy would be straightforward. Or maybe OR-Tools. Let me think about the steps.

First, I need to define the variables. For cvxpy, I can create variables x and y as non-negative. Then define the objective function as maximize 400x + 260y. Then add the constraints. 

Alternatively, with OR-Tools, I can use the LP solver. Let me check. But maybe cvxpy is easier for this case. Let me try that. 

Wait, but I need to make sure that the problem is feasible. Let me check if there's a solution. For example, if all constraints are satisfied. Let me see. Let's think about possible values. Suppose x=0, then for the mover time: 45y ≤ 20000 → y ≤ 444.44. Setup time: 25y ≤13000 → y ≤ 520. So maximum y would be 444. Then profit would be 260*444 = 115,440. If y=0, then x can be up to 20000/60 ≈ 333.33, profit 400*333 = 133,200. So maybe the optimal is somewhere in between. 

But how to solve it. Let me proceed with code.

So for cvxpy, the steps would be:

Import cvxpy as cp.

Define variables x and y as non-negative.

Objective: Maximize 400x + 260y.

Constraints:

60x +45y <= 20000

20x +25y <=13000

Then solve the problem. 

Wait, but in cvxpy, the problem is set up with the objective and constraints. Let me write that.

But wait, the problem is maximization. So I can use the maximize function. Then solve.

But I need to make sure that the problem is set up correctly. Let me think. Also, sometimes for LP, the solver might require the problem to be in a certain format. 

Alternatively, using scipy.optimize.linprog, but that's for minimization. So I would have to negate the coefficients. Let me think. 

But maybe using cvxpy is easier. Let me try that.

So code steps:

Import cvxpy.

x = cp.Variable(1, nonneg=True)

y = cp.Variable(1, nonneg=True)

objective = cp.Maximize(400*x + 260*y)

constraints = [60*x +45*y <= 20000, 20*x +25*y <=13000]

prob = cp.Problem(objective, constraints)

prob.solve()

Then print(prob.value). 

But wait, in cvxpy, the variables are created as separate variables. But for two variables, maybe I can create a vector. Wait, maybe I can create a variable vector. Let me think. Let me try:

variables = [x, y]

But perhaps it's easier to create them as separate variables. 

Wait, but the code would be:

import cvxpy as cp

x = cp.Variable()
y = cp.Variable()

objective = cp.Maximize(400*x + 260*y)

constraints = [
    60*x + 45*y <= 20000,
    20*x + 25*y <= 13000,
    x >= 0,
    y >= 0
]

prob = cp.Problem(objective, constraints)

prob.solve()

print(prob.value)

Wait, but in cvxpy, the default is to have variables be non-negative. So maybe the x >=0 and y >=0 are redundant. But perhaps it's better to include them. But maybe the constraints are already handled. 

But when I create variables with cp.Variable(), they are non-negative by default. So the constraints for x and y being non-negative are not needed. So the code can be written as:

constraints = [
    60*x +45*y <= 20000,
    20*x +25*y <=13000
]

But I should check if that's sufficient. 

But in any case, let me try to write the code. However, when I run this, perhaps there's an error. Wait, but the problem is feasible. So the code should work. 

But what if the problem is unbounded? Well, in this case, since the constraints are on mover and setup time, the problem is bounded. So the maximum profit exists. 

So the code would output the optimal value. 

But let me check. Let me think about solving this problem manually. Let me find the intersection of the constraints. 

The two constraints are:

60x +45y = 20000

20x +25y = 13000

Let me solve these equations. 

Multiply the second equation by 3: 60x +75y = 39000

Subtract the first equation: (60x +75y) - (60x +45y) = 39000 - 20000 → 30y = 19000 → y = 19000/30 ≈ 633.33. Wait, but that's larger than the setup time constraint. Let me check. 

Wait, if we have 20x +25y = 13000. Let me plug y=633.33 into that equation. 

20x +25*(19000/30) = 13000. 

Let me compute 25*(19000/30) = (25*19000)/30 = (475000)/30 ≈ 15833.33. 

Then 20x = 13000 - 15833.33 = negative. Which is impossible. So this suggests that the two constraints are not intersecting in the feasible region. So the maximum occurs at one of the corners. 

Wait, so the feasible region is determined by the two constraints and x,y ≥0. Let me find the feasible region. 

Let me find the intersection points. 

First, find where 60x +45y = 20000 and 20x +25y = 13000. Let me solve the system:

Let me divide the first equation by 15: 4x + 3y = 1333.333... 

Second equation: 20x +25y = 13000 → divide by 5: 4x +5y = 2600. 

So now we have:

Equation 1: 4x +3y = 1333.333...

Equation 2: 4x +5y = 2600

Subtract equation 1 from equation 2:

(4x +5y) - (4x +3y) = 2600 - 1333.333...

Which is 2y = 1266.666..., so y = 633.333... 

Then substituting back into equation 1: 4x +3*(633.333) = 1333.333. 

Calculate 3*633.333 is 1900. So 4x = 1333.333 - 1900 = -566.666... which is negative. So this solution is not feasible. 

So the two constraints do not intersect in the feasible region. Therefore, the feasible region is bounded by the two constraints and the axes. 

So the feasible region is such that the two constraints are not overlapping. So the maximum must be at one of the corner points. 

Let me find the corner points. 

First, the intercepts of the constraints. 

For the mover time constraint: 60x +45y = 20000. 

If x=0, y = 20000 /45 ≈ 444.44. 

If y=0, x= 20000/60 ≈ 333.33. 

For the setup time constraint: 20x +25y = 13000. 

If x=0, y= 13000/25 = 520. 

If y=0, x=13000/20 = 650. 

But the feasible region is where both constraints are satisfied. 

So, the feasible region is the set of (x,y) such that 60x +45y ≤ 20000 and 20x +25y ≤ 13000. 

So, the corner points would be:

1. (0,0) → profit 0.

2. (0, 444.44) → profit 260*444.44 ≈ 115,555.56.

3. (0, 520) → but check if that satisfies the mover time constraint. 20x +25y = 13000 → when x=0, y=520. Then 60x +45y = 45*520 = 23400 > 20000. So this is not allowed. So the point (0,520) is not feasible. 

So the feasible region is bounded by the two constraints. So the intersection of the two constraints would be where one constraint is binding and the other is not. 

So, perhaps the feasible region is bounded by the mover time constraint and the setup time constraint. Let me find the point where the setup time constraint is binding and the mover time is not. 

Alternatively, maybe the feasible region is bounded by the two constraints. So to find the corner points, we need to find where each constraint is binding with the axes. 

Alternatively, let's find the intersection of the setup time constraint with the mover time constraint. But earlier calculation shows that the intersection is at negative x, which is not feasible. So the feasible region is bounded by the two constraints. 

So, perhaps the feasible region is bounded by the setup time constraint and the mover time constraint. Let me think. 

Let me consider the two constraints. Let me find the point where the setup time constraint is binding and the mover time is not. For example, if we take the setup time constraint as active, and the mover time constraint is not. 

But how to find the corner points. 

Alternatively, maybe the feasible region is bounded by the setup time constraint and the mover time constraint. Let me think. Let me imagine the two lines. 

The setup time constraint line (20x +25y = 13000) is steeper than the mover time constraint line (60x +45y = 20000). Wait, let me compute the slope. 

For the mover time constraint: solving for y: 45y = 20000 -60x → y = (20000/45) - (60/45)x → y = 444.44 - 1.333x. 

Slope is -1.333. 

For setup time constraint: 25y = 13000 -20x → y = 520 - 0.8x. Slope is -0.8. 

So the setup time constraint line is less steep. 

So, the two lines cross at a point where x is negative. So, the feasible region is where both constraints are satisfied. So the feasible region is a polygon bounded by the two lines and the axes. 

But since the two lines cross at a negative x, the feasible region is bounded by the setup time constraint line from x=0 to where it meets the mover time constraint line. Wait, but the intersection is not in the feasible region. 

So, the feasible region is the area where both constraints are satisfied. So, for example, when x increases, the setup time constraint may be the limiting factor. 

Alternatively, perhaps the feasible region is bounded by the setup time constraint and the mover time constraint. 

But perhaps the optimal solution is where one of the constraints is binding. 

Let me think of the two constraints. 

Let me find the point where the setup time constraint is binding and the mover time constraint is not. 

For example, if the setup time constraint is binding (20x +25y =13000), then we can express y = (13000 -20x)/25. Substitute into the mover time constraint: 60x +45*( (13000 -20x)/25 ) ≤ 20000. 

Let me compute that:

Multiply out:

60x + (45/25)*(13000 -20x) ≤ 20000

Simplify 45/25 = 9/5 = 1.8.

So 60x + 1.8*(13000 -20x) ≤ 20000.

Calculate 1.8*13000 = 23400, 1.8*(-20x) = -36x.

So 60x -36x +23400 ≤ 20000 → 24x ≤ -3400 → x ≤ -3400/24 → negative. Which is impossible. So when the setup time constraint is binding, the mover time constraint is not satisfied. 

So that suggests that the feasible region is where the mover time constraint is binding, and the setup time constraint is not. 

Alternatively, perhaps the setup time constraint is more restrictive. Let me find for some x and y. 

For example, take the point where the setup time constraint is binding (y = (13000 -20x)/25). Let me check if that satisfies the mover time constraint. 

For example, if x=0, then y= 520. But then 60x +45y = 45*520 = 23400 > 20000. So not allowed. 

So, the setup time constraint is not binding when the mover time constraint is binding. 

Alternatively, perhaps the optimal solution is where the mover time constraint is binding. 

So, let me assume that the optimal solution is on the mover time constraint. 

So, 60x +45y = 20000. 

And we can express y = (20000 -60x)/45. 

Then substitute into the setup time constraint: 20x +25y ≤13000. 

So substituting y:

20x +25*( (20000 -60x)/45 ) ≤ 13000. 

Let me compute that:

Multiply numerator and denominator:

25*(20000 -60x) /45 = (500000 - 1500x)/45 

So:

20x + (500000 -1500x)/45 ≤ 13000 

Multiply both sides by 45 to eliminate denominator:

20x *45 + 500000 -1500x ≤ 13000 *45 

Calculate:

900x + 500000 -1500x ≤ 585000 

Combine like terms:

-600x + 500000 ≤ 585000 

→ -600x ≤ 85000 

→ x ≥ -85000 / 600 → x ≥ -141.666... 

Which is always true since x ≥0. 

So this means that when the mover time constraint is binding, the setup time constraint is automatically satisfied. 

So the setup time constraint is not binding here. 

Therefore, the feasible region is bounded by the mover time constraint and the setup time constraint. Wait, but earlier when we tried to find the intersection of the two constraints, it was not feasible. 

So, the feasible region is the area where both constraints are satisfied. So the setup time constraint is 20x +25y ≤13000. 

But for x and y ≥0. 

So, the maximum occurs at the point where the mover time constraint is binding, and the setup time constraint is not binding. 

Wait, but when we substitute the mover time constraint into the setup time constraint, we found that the setup time constraint is always satisfied. 

So, the feasible region is all points where 60x +45y ≤20000 and 20x +25y ≤13000, and x,y ≥0. 

But given that when the mover time is binding, the setup time is satisfied. 

So the maximum profit would be achieved when the mover time is binding. 

But let me check. 

Let me consider the profit function: 400x +260y. 

If I express y in terms of x from the mover time constraint: y = (20000 -60x)/45. 

Substitute into profit function:

Profit = 400x + 260*( (20000 -60x)/45 )

Simplify:

Let me compute 260/45 = 52/9 ≈5.777...

So Profit = 400x + (52/9)*(20000 -60x)

= 400x + (52*20000)/9 - (52*60x)/9 

= 400x + (1,040,000)/9 - (3120x)/9 

Convert 400x to 3600x/9. 

So:

Profit = (3600x - 3120x)/9 + 1,040,000/9 

= (480x)/9 + 1,040,000/9 

= (480x + 1,040,000)/9 

This is a linear function in x. The coefficient of x is positive (480/9 ≈53.33). So to maximize profit, x should be as large as possible. 

But x is constrained by the setup time constraint. 

Wait, but earlier substitution showed that when the mover time is binding, the setup time constraint is automatically satisfied. 

Wait, but that can't be right. Because if x is very large, then y would be small, but maybe the setup time constraint would be violated. 

Wait, earlier calculation said that substituting the mover time constraint into setup time constraint gives that x ≥ -141.66, which is always true. But this is not correct. 

Let me redo the substitution. 

Let me take the setup time constraint: 20x +25y ≤13000. 

If I substitute y from the mover time constraint (y = (20000 -60x)/45) into this:

20x +25*( (20000 -60x)/45 ) ≤13000 

Let me compute this again. 

Multiply out:

20x + (25 * 20000 - 25*60x)/45 ≤13000 

= 20x + (500000 - 1500x)/45 ≤13000 

Let me convert 20x to 900x/45 to have the same denominator:

900x/45 + (500000 - 1500x)/45 ≤13000 

Combine numerators:

(900x +500000 -1500x)/45 ≤13000 

Which is (-600x +500000)/45 ≤13000 

Multiply both sides by 45:

-600x +500000 ≤ 585000 

→ -600x ≤ 85000 

→ x ≥ -85000/600 

Which is x ≥ -141.666... 

But x is non-negative, so this inequality holds for all x ≥0. 

So, this suggests that when the mover time constraint is binding, the setup time constraint is automatically satisfied. Therefore, the feasible region for the mover time constraint is the entire line, and the setup time constraint is automatically satisfied. 

Wait, but that can't be true. For example, take x=333.33 (the maximum x when mover time is binding). Then y=0. Let's check the setup time: 20*333.33 +25*0 = 6666.66, which is ≤13000. So yes. 

Another example: take x=0, y=444.44. Setup time: 20*0 +25*444.44 = 11111.11 ≤13000. Also okay. 

So, the setup time constraint is automatically satisfied when the mover time is binding. Therefore, the feasible region is all points on the mover time constraint line and below. 

So the maximum profit is achieved when x is as large as possible. 

Wait, but earlier substitution shows that the profit increases with x. So the maximum occurs at the maximum x possible. Which is when x=20000/60 ≈ 333.33, and y=0. 

But then the profit would be 400*333.33 ≈ 133,333.33. 

But earlier when I considered x=0, y=444.44, profit was 260*444.44 ≈ 115,555.56. So the profit is higher when x is larger. 

So why is this the case? Because the profit per refrigerator is higher than the profit per stove. 

So, the optimal solution is to make as many refrigerators as possible. 

But wait, but what if there's a combination where the setup time constraint is binding? 

But according to the previous analysis, when the mover time is binding, the setup time is not a constraint. 

So, the maximum profit is achieved at x=333.33, y=0. 

But since the number of refrigerators and stoves must be integers? Wait, the problem didn't specify that they need to be integers. It just says "how many of each should they sell". So it's possible that the optimal solution is fractional. But since the problem is about maximizing profit, and the question says to print the optimal objective value, which could be fractional. 

But the problem says "how many of each should they sell", which implies that the answer should be integers. However, in linear programming, the solution may not be integer. But the question doesn't specify whether to assume integer solutions. 

Wait, the original problem says "how many of each should they sell in order to maximize profit". So the problem is a linear programming problem, and the answer could be fractional. However, in practice, the company can't sell a fraction of a refrigerator. So perhaps this is an integer programming problem. But the user hasn't specified that. 

Wait, the user says "formulates this problem and solves it with a suitable solver library". So the problem is linear programming, and the code should solve it as LP. So the answer could be fractional. 

But let me check if the problem is unbounded. But since the constraints are there, it's bounded. 

But according to the previous analysis, the optimal solution is at x=333.33, y=0. 

But let me check with the code. 

If I run the code with the constraints as written, the solver should return that value. 

But let me think again. What if there's a better combination where both constraints are binding? 

Wait, earlier when trying to find the intersection, the solution was not feasible. But maybe there's a point where the setup time constraint is binding and the mover time is not. 

But according to the previous analysis, when the setup time constraint is binding, the mover time constraint is not. 

Let me try to find the point where the setup time constraint is binding and the mover time is not. 

So, 20x +25y =13000. 

Express y = (13000 -20x)/25. 

Substitute into the mover time constraint: 60x +45y ≤20000. 

So:

60x +45*( (13000 -20x)/25 ) ≤20000 

Calculate:

60x + (45/25)(13000 -20x) ≤ 20000 

Which is 60x + 1.8*(13000 -20x) ≤ 20000 

As before, this becomes 60x + 23400 -36x ≤ 20000 

Which is 24x +23400 ≤ 20000 

→ 24x ≤ -3400 → x ≤ -3400/24 → x is negative. 

Which is not feasible. 

So, the setup time constraint cannot be binding when the mover time constraint is not. 

Therefore, the feasible region is bounded by the mover time constraint and the setup time constraint. But the setup time constraint is automatically satisfied when the mover time constraint is binding. 

Therefore, the optimal solution is to maximize x, i.e., x=20000/60 ≈ 333.33, y=0. 

So the profit would be 400 * 333.33 = 133,333.33. 

But let me check if there's another point where the profit is higher. 

For example, if we take some x and y that are within the constraints. 

Let me think: suppose we take some x and y where both constraints are satisfied. 

But according to the previous analysis, the profit increases with x. So the maximum is at x=333.33. 

So, the code should return that value. 

But let me check with the code. 

Let me try to write the code. 

Using cvxpy, the code would be:

import cvxpy as cp

x = cp.Variable()
y = cp.Variable()

objective = cp.Maximize(400*x + 260*y)

constraints = [
    60*x + 45*y <= 20000,
    20*x + 25*y <= 13000,
    x >= 0,
    y >= 0
]

prob = cp.Problem(objective, constraints)

prob.solve()

print(prob.value)

But wait, in cvxpy, the variables are non-negative by default. So the x >=0 and y >=0 are redundant. 

But maybe including them is better. 

But let me run this code. 

Assuming that the code is correct, the optimal value would be 133333.33... 

But let me check with another approach. 

Alternatively, using the simplex method. 

The optimal solution is at x=333.33, y=0. 

But let me check the setup time constraint for this point. 

20x +25y = 20*333.33 + 0 = 6666.66, which is less than 13000. 

So it is feasible. 

So the profit is 400*333.33 = 133,333.33. 

But what if there's a better solution where both constraints are binding? 

But earlier calculation shows that the two constraints can't bind at the same time. 

So, the code should return this value. 

But wait, maybe there's another corner point. 

For example, the intersection of the setup time constraint with the y-axis (x=0, y=520) is not feasible. 

But what about the intersection of the setup time constraint with the mover time constraint? 

As before, it's at negative x. 

So, the only other corner points are where one of the constraints is binding and the other is not. 

So, the other corner point is where the setup time constraint is binding and the mover time is not. 

But earlier, when trying to find this, the solution was not feasible. 

So, the only other possible corner point is where the setup time constraint is binding and the mover time is not. 

But since that's not feasible, the only corner points are (0,0), (0, 444.44), (333.33, 0), and possibly (some other point). 

But according to the previous analysis, the optimal solution is at (333.33, 0). 

But let me check if there's another point where the setup time constraint is binding and the mover time is not. 

Wait, no. Because when setup time is binding, the mover time constraint is not satisfied. 

So the feasible region is bounded by the mover time constraint and the setup time constraint. 

But since the setup time constraint is not binding for any x ≥0, the optimal solution is at (333.33, 0). 

Thus, the code should output 133333.333... 

But the problem says to print the optimal objective value. 

But the user says to print only the optimal objective value. 

But in the code, the problem may return that value. 

But let me think about the code again. 

Wait, when using cvxpy, sometimes the solver may not return the exact value. But in this case, the problem is simple and the solution is straightforward. 

But I need to write the code. 

So the code would be as follows. 

But I should also handle the case where the problem is infeasible or unbounded. However, in this case, the problem is feasible and bounded. 

So the code should output the optimal value. 

But in the problem statement, the user says to print only the optimal objective value. 

So the code would be:

import cvxpy as cp

x = cp.Variable()
y = cp.Variable()

objective = cp.Maximize(400 * x + 260 * y)

constraints = [
    60 * x + 45 * y <= 20000,
    20 * x + 25 * y <= 13000,
    x >= 0,
    y >= 0
]

prob = cp.Problem(objective, constraints)
prob.solve()

if prob.status == 'optimal':
    print(prob.value)
else:
    print("No Best Solution")

But wait, the problem is feasible and bounded, so the status should be 'optimal'. 

But in practice, sometimes the solver may have issues. 

Alternatively, maybe the code is correct. 

But let me think again. 

Another way to solve this is to use the scipy.optimize.linprog function, but since it's for minimization, I would have to minimize the negative of the profit. 

But let me try that. 

For example:

import scipy.optimize as opt

# Coefficients for the objective function (to minimize)
c = [-400, -260]  # because we want to maximize 400x + 260y, so minimize -400x -260y

# Inequality constraints: A_ub * x <= b_ub
A_ub = [
    [60, 45],
    [20, 25]
]
b_ub = [20000, 13000]

# Bounds for variables
bounds = [(0, None), (0, None)]

# Solve the linear programming problem
result = opt.linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')

if result.success:
    print(-result.fun)
else:
    print("No Best Solution")

But in this case, the result.fun would be the minimal value of the negative profit, so the actual profit is -result.fun. 

Let me check what this code would return. 

For the optimal solution x=333.33, y=0, the profit is 400*333.33 = 133333.33. 

The result.fun would be -133333.33, so -result.fun would be 133333.33. 

So this would return the correct value. 

But in the code, the method 'highs' is used, which is the default for scipy.optimize.linprog. 

But scipy.optimize.linprog may have some issues with the problem. 

But in this case, the code should work. 

But the user asked for a complete Python program. 

So, which library to use? The user mentioned that any of the libraries is acceptable. 

But for the code to be correct, perhaps using cvxpy is better. 

But I need to make sure that the code is correct. 

But perhaps the code using scipy.optimize is easier. 

But in any case, the code needs to be written. 

But the user says to print only the optimal objective value. 

So, the code would be something like:

import cvxpy as cp

x = cp.Variable()
y = cp.Variable()

objective = cp.Maximize(400*x + 260*y)

constraints = [60*x +45*y <= 20000, 20*x +25*y <=13000]

prob = cp.Problem(objective, constraints)

prob.solve()

print(prob.value)

But what if there's an error? 

Alternatively, using the scipy approach. 

But the user said to use any of the libraries. 

But the problem is that the user might not have installed cvxpy, but scipy is more commonly available. 

But the user may prefer to use OR-Tools. 

But for simplicity, let's proceed with the scipy code. 

But let me check if the code using scipy.optimize.linprog would work. 

In the case of the scipy code, when I run it, it should return the correct value. 

But I should test it. 

But since I can't run the code here, I need to proceed. 

Alternatively, using OR-Tools. 

But the code using OR-Tools would be:

from ortools.linear_solver import pywraplp

solver = pywraplp.Solver.CreateSolver('SCIP')

x = solver.NumVar(0, solver.infinity(), 'x')
y = solver.NumVar(0, solver.infinity(), 'y')

# Objective function
profit = 400 * x + 260 * y
solver.Maximize(profit)

# Constraints
solver.Constraint(60 * x + 45 * y <= 20000)
solver.Constraint(20 * x + 25 * y <= 13000)

# Solve
status = solver.Solve()

if status == pywraplp.Solver.OPTIMAL:
    print("Optimal solution found.")
    print("Objective value:", solver.Objective().Value())
else:
    print("No Best Solution")

But this would output the objective value. 

But in this case, the code would output the same as the previous methods. 

But which library is better? 

The user says to use whichever fits. 

But the code with scipy.optimize.linprog is shorter. 

But in practice, for this problem, all three approaches should work. 

But I need to choose one. 

Let me proceed with the scipy.optimize approach. 

But in the problem, the user says to print only the optimal objective value. 

So the code would be:

import scipy.optimize as opt

c = [-400, -260]
A_ub = [
    [60, 45],
    [20, 25]
]
b_ub = [20000, 13000]
bounds = [(0, None), (0, None)]

result = opt.linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')

if result.success:
    print(-result.fun)
else:
    print("No Best Solution")

But in this case, the code would output the correct value. 

But what if the problem is unbounded? For example, if the constraints are not properly defined. 

But in this case, the problem is bounded. 

So the code should work. 

But the user wants the code to be in a single code block. 

So the final code would be as above. 

But the user may not have scipy installed. 

But the user said to use any of the libraries. 

But the question is, which one is more likely to be available. 

Alternatively, using the cvxpy code. 

But I need to make sure that the code is correct. 

But I think that the scipy.optimize approach is more straightforward. 

But I need to write the code. 

But the user might prefer to use OR-Tools. 

But since the problem is simple, the code with scipy.optimize should work. 

But the code with scipy.optimize may have issues with the 'highs' method. 

Alternatively, using the cvxpy code. 

But I think that the code using cvxpy is correct. 

So the code would be:

import cvxpy as cp

x = cp.Variable()
y = cp.Variable()

objective = cp.Maximize(400 * x + 260 * y)

constraints = [
    60 * x + 45 * y <= 20000,
    20 * x + 25 * y <= 13000
]

prob = cp.Problem(objective, constraints)
prob.solve()

print(prob.value)

But in this case, the code would print the optimal value. 

But if the problem is feasible and bounded, it should return the correct value. 

But in the previous analysis, the optimal value is 133333.33. 

But I need to confirm that the code would return that. 

But I think it would. 

So, the code is as above. 

But the user wants the code to print only the optimal objective value, and if no solution exists, print "No Best Solution". 

But in this case, the code should return the value. 

So, the final code would be:

import cvxpy as cp

x = cp.Variable()
y = cp.Variable()

objective = cp.Maximize(400 * x + 260 * y)

constraints = [
    60 * x + 45 * y <= 20000,
    20 * x + 25 * y <= 13000
]

prob = cp.Problem(objective, constraints)
prob.solve()

if prob.status == 'optimal':
    print(prob.value)
else:
    print("No Best Solution")

But I need to check what the status is. 

In this case, the status should be 'optimal'. 

So this code should work. 

But I think that the code is correct. 

Thus, the final answer is to write this code. 

But the user wants the code in a single code block. 

So, the code is as written above. 

But I need to make sure that all the variables are properly defined. 

Yes. 

So, the code should be written as follows.

## THINK code
```python
import cvxpy as cp

# Define variables
x = cp.Variable()
y = cp.Variable()

# Define the objective function to maximize
objective = cp.Maximize(400 * x + 260 * y)

# Define the constraints
constraints = [
    60 * x + 45 * y <= 20000,
    20 * x + 25 * y <= 13000,
    x >= 0,
    y >= 0
]

# Create and solve the problem
prob = cp.Problem(objective, constraints)
prob.solve()

# Print the optimal objective value if a solution is found
if prob.status == 'optimal':
    print(prob.value)
else:
    print("No Best Solution")

```
