# optibench-363 seed 3 (optibench) group FIXED
gold 23.5 | CHEAP answer 22.75 | THINK answer 23.5

## Problem
A car manufacturing company makes hamburgers and chicken wraps for workers. They need to ensure workers get at least 2200 calories, 50 grams of protein, and 70 grams of carbs. One hamburger costs $6.5 and contains 800 calories, 19 grams of protein, and 20 grams of carbs. One chicken wrap costs $4 and contains 450 calories, 12 grams of protein, and 10 grams of carbs. What is the minimum cost diet that the company can provide for its workers?

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables: number of hamburgers (x) and chicken wraps (y)
    x = solver.NumVar(0, solver.infinity(), 'hamburger')
    y = solver.NumVar(0, solver.infinity(), 'wrap')

    # Constraints
    solver.Add(800 * x + 450 * y >= 2200)   # calories
    solver.Add(19 * x + 12 * y >= 50)       # protein
    solver.Add(20 * x + 10 * y >= 70)       # carbs

    # Objective: minimize cost
    solver.Minimize(6.5 * x + 4 * y)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(f'{solver.Objective().Value():.6f}')
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## THINK reasoning (1439 tokens)
We need to write a Python program that solves a linear programming problem: minimize cost of hamburgers and chicken wraps subject to calorie, protein, carb constraints. Variables are number of each item, presumably nonnegative integers? It doesn't say integer; but "minimum cost diet" maybe can be fractional? Usually number of hamburgers/wraps is integer. But the problem is linear integer programming. Use OR-Tools CP-SAT or linear solver. Use OR-Tools linear solver with SCIP? pywraplp. Could also use cvxpy. We'll produce code that uses OR-Tools linear solver.

We need to print only the optimal objective value. If infeasible or unbounded, print "No Best Solution". The constraints: 800h + 450w >= 2200, 19h + 12w >= 50, 20h + 10w >= 70. Variables h,w >= 0. Minimization: 6.5h + 4w.

We need to output minimal cost. Since coefficients are fractional, we might want to use rational or float. Use linear solver with default solver (SCIP). Use solver = pywraplp.Solver.CreateSolver('SCIP') or 'CBC' maybe. Use continuous variables; but if integer constraints needed, we can set integer. It's not specified. Provide integer solution? Usually number of items integer. But if not specified, we can treat continuous. But minimal cost with continuous may produce fractional items. But in real world, can't have fractional burger. So likely integer.

Let's assume integer. Use solver.IntVar. Provide bounds.

We need to handle infeasible/unbounded: check solver status. For linear solver, statuses: OPTIMAL, INFEASIBLE, UNBOUNDED, etc.

If optimal, print objective value. Need to print only numeric value, no formatting. Possibly as float with decimal? The minimal cost likely 4.0? Let's compute quickly: We need to satisfy constraints. Let's solve integer: we can brute force small numbers. Let's think.

Let h=0: need w to satisfy 450w >= 2200 => w>=4.889 => w>=5. For protein: 12*5=60>=50 ok. Carbs: 10*5=50<70 => not enough. So w>=7 to get 70 carbs: 10*7=70. Check calories: 450*7=3150>=2200. So h=0,w=7 cost=28.

h=1: calories 800 + 450w >=2200 => w>= (2200-800)/450 =1400/450 =3.111 => w>=4. Protein: 19+12w>=50 => 12w>=31 => w>=3 (3.25). Carbs: 20+10w>=70 =>10w>=50 => w>=5. So w>=5. cost: 6.5 + 4*5 = 6.5+20=26.5.

h=2: calories 1600 + 450w >=2200 => w>=1.333 => w>=2. Protein: 38+12w>=50 => 12w>=12 => w>=1. Carbs: 40+10w>=70 =>10w>=30 => w>=3. So w>=3. cost: 13 + 12 =25.

h=3: calories 2400+450w >=2200 => w>=0. So w>=0. Protein: 57+12w>=50 => satisfied. Carbs: 60+10w>=70 => w>=1. So w>=1. cost: 19.5 + 4 =23.5.

h=4: calories 3200+450w >=2200 => w>=0. Protein: 76+12w>=50 satisfied. Carbs: 80+10w>=70 satisfied. w>=0. cost: 26. So best so far 23.5.

h=5: cost 32.5 + 0 =32.5.

So optimum is 23.5 with h=3,w=1.

But check if w=0 and h=3? Carbs 20*3=60 <70. So need w>=1. So optimum 23.5.

Thus program should output 23.5.

If solver returns objective value maybe 23.5. We print 23.5. No formatting.

Edge: if solver returns 23.5 as float, printing will show 23.5. Good.

If infeasible/unbounded, print "No Best Solution".

Let's write program.

We need to import from ortools.linear_solver import pywraplp.

Implement solver, add variables with bounds [0, infinity). Use IntVar? Use IntVar for integer. Provide lower bound 0, upper bound large maybe 1000. But we can use IntVar with lower bound 0, upper bound 1000 or 100. But we can set upper bound 1000.

Better use IntVar with upper bound 1000.

Constraints: add as described.

Objective: minimize.

After solve, check status.

If status is pywraplp.Solver.OPTIMAL: get objective value and print. else print "No Best Solution".

Edge: solver may treat objective as 0? No.

Let's produce code.

Also we need to guard if no solver found? pywraplp.Solver.CreateSolver('SCIP') may return None if not installed. But we can fallback to CBC. Use 'SCIP' else 'CBC'.

But for simple problem, CBC works fine. We'll use 'SCIP' if available else 'CBC'.

We can implement:

solver = pywraplp.Solver.CreateSolver('SCIP')
if not solver:
    solver = pywraplp.Solver.CreateSolver('CBC')
if not solver:
    print('No Best Solution')
    exit()

Now proceed.

Let's code.

Also we need to set variable upper bound large. Use solver.IntVar(0, solver.infinity(), 'h')? But IntVar needs bounds. Infinity is not defined. Use solver.IntVar(0, 1000, 'h'). But we can also use solver.NumVar for continuous.

I'll use IntVar with upper bound 1000.

Let's produce code.

Potential nuance: solver.infinity() returns a large float. For IntVar, we need integer. But we can use solver.IntVar(0, solver.infinity(), 'h') but Infinity is float; may not be accepted. Instead we can use solver.IntVar(0, 1000, 'h'). That covers all possible feasible solutions given constraints; 1000 is enough.

Let's produce code.

Also we need to compute objective: solver.Objective().SetMinimization().

Add cost: 6.5*h + 4*w.

Because IntVar, coefficient can be float. Good.

Let's produce final code.

## THINK code
```python
#!/usr/bin/env python3
import sys
from ortools.linear_solver import pywraplp

def main() -> None:
    # Try SCIP first, fall back to CBC
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if solver is None:
        solver = pywraplp.Solver.CreateSolver('CBC')
    if solver is None:
        print('No Best Solution')
        return

    # Variables: number of hamburgers (h) and chicken wraps (w)
    # Use integer variables because we cannot have fractional food items
    h = solver.IntVar(0, 1000, 'h')
    w = solver.IntVar(0, 1000, 'w')

    # Constraints
    solver.Add(800 * h + 450 * w >= 2200)   # calories
    solver.Add(19 * h + 12 * w >= 50)       # protein
    solver.Add(20 * h + 10 * w >= 70)       # carbs

    # Objective: minimize cost
    objective = solver.Objective()
    objective.SetCoefficient(h, 6.5)
    objective.SetCoefficient(w, 4.0)
    objective.SetMinimization()

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        # Print only the objective value
        print(objective.Value())
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```
