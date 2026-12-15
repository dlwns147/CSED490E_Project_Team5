# optibench-396 seed 3 (optibench) group FIXED
gold 75.0 | CHEAP answer -200.0 | THINK answer 75.0

## Problem
Gandhi Cloth Company is capable of manufacturing three types of clothing: shirts, shorts, and pants. The manufacture of each type of clothing requires that Gandhi have the appropriate type of machinery available. The machinery needed to manufacture each type of clothing must be rented at the following rates: shirt machinery, $200 per week; shorts machinery, $150 per week; pants machinery, $100 per week. The manufacture of each type of clothing also requires the amounts of cloth and labor as shown in the following Table 1. Each week, 150 hours of labor and 160 sq yd of cloth are available. The variable unit cost and selling price for each type of clothing are shown in Table 2. Maximize Gandhi's weekly profits.

Table 1 (The amount of labor hours and cloth required for each type of clothing):
| Clothing Type | Labor Hours | Cloth (sq yd) |
| ------------- | ----------- | ------------- |
| Shirt         | 3           | 4             |
| Shorts        | 2           | 3             |
| Pants         | 6           | 4             |

Table 2 (Revenue and Cost Information for each type of clothing):
| Clothing Type | Sales Price | Variable Cost |
| ------------- | ----------- | ------------- |
| Shirt         | $12         | $6            |
| Shorts        | $8          | $4            |
| Pants         | $15         | $8            |

## CHEAP code (no reasoning)
```python
#!/usr/bin/env python3
import sys
from ortools.linear_solver import pywraplp

def main():
    # Data
    labor_hours = {"shirt": 3, "shorts": 2, "pants": 6}
    cloth_sqyd = {"shirt": 4, "shorts": 3, "pants": 4}
    sell_price = {"shirt": 12, "shorts": 8, "pants": 15}
    var_cost = {"shirt": 6, "shorts": 4, "pants": 8}
    machine_rent = {"shirt": 200, "shorts": 150, "pants": 100}

    labor_limit = 150
    cloth_limit = 160

    # Solver
    solver = pywraplp.Solver.CreateSolver("SCIP")
    if not solver:
        print("No Best Solution")
        return

    # Decision variables: number of items produced
    x = {}
    for t in labor_hours:
        x[t] = solver.NumVar(0.0, solver.infinity(), t)

    # Constraints
    solver.Add(solver.Sum(labor_hours[t] * x[t] for t in labor_hours) <= labor_limit)
    solver.Add(solver.Sum(cloth_sqyd[t] * x[t] for t in cloth_sqyd) <= cloth_limit)

    # Objective: profit = revenue - variable cost - machine rent
    profit = solver.Sum((sell_price[t] - var_cost[t]) * x[t] - machine_rent[t] for t in labor_hours)
    solver.Maximize(profit)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(solver.Objective().Value()))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## THINK reasoning (3871 tokens)
We need to write a Python 3 program that sets up the linear programming problem: maximize profit with constraints.

Variables: x1 shirts, x2 shorts, x3 pants. Also machine rental decisions: maybe we need binary variables for renting each machine? But renting at rates per week: we need to rent at most once per week; renting cost per week is fixed. So we need binary decision variables for each machine type: m_shirt, m_shorts, m_pants. If a type is produced, we must rent machine; but maybe you can rent machine even if produce zero? That would be suboptimal, but could be considered. Typically we would include constraint: production <= large * machine variable. So binary ensures if produce >0, machine must be rented.

We need to maximize profit: revenue - variable cost - machine rental costs.

Revenue: 12*x1 + 8*x2 + 15*x3. Variable cost: 6*x1 + 4*x2 + 8*x3. Machine rental costs: 200*m_shirt + 150*m_shorts + 100*m_pants.

Profit = (12-6)*x1 + (8-4)*x2 + (15-8)*x3 - 200*m_shirt - 150*m_shorts - 100*m_pants
= 6*x1 + 4*x2 + 7*x3 - 200*m_shirt - 150*m_shorts - 100*m_pants

Constraints:

Labor: 3*x1 + 2*x2 + 6*x3 <= 150
Cloth: 4*x1 + 3*x2 + 4*x3 <= 160

Production non-negative: x1,x2,x3 >=0

Machine constraints: x1 <= M1 * m_shirt, x2 <= M2 * m_shorts, x3 <= M3 * m_pants, where M1 etc are big numbers, maybe 150 or 160? Use upper bound of possible production: from labor/clothes constraints. For shirts: maximum if only shirts: labor: 3x <=150 => x <=50. cloth: 4x <=160 => x <=40. So max 40. Similarly shorts: labor: 2x <=150 =>75, cloth:3x <=160 =>53. So max 53. Pants: labor: 6x <=150 =>25, cloth:4x <=160 =>40. So max 40. Use 100 as big M. Or simply use 150.

But we can also just include constraints: x1 <= 50*m_shirt etc.

We need to decide solver: use Google OR-Tools pywraplp. That supports linear programming with integer variables. We'll use linear solver 'SCIP' or 'GLOP' for continuous. But we have binary variables. We'll use SCIP.

Alternatively, we could use cvxpy but solver may need MILP. We'll use OR-Tools.

We need to print only optimal objective value. If infeasible or unbounded, print "No Best Solution".

We need to handle potential no solution. For linear programs, unbounded may happen if profit positive and no constraints limit production. But we have constraints, so bounded.

Edge: If solver can't find optimum due to numeric issues, we handle.

Implementation:

from ortools.linear_solver import pywraplp

solver = pywraplp.Solver.CreateSolver('SCIP')

Define variables: x1 = solver.NumVar(0, solver.infinity(), 'x1') etc. m_shirt = solver.IntVar(0,1,'m_shirt'), etc.

Set up constraints.

Objective: solver.Maximize(profit_expr).

Solve.

Check status: if status == solver.OPTIMAL: print profit value. else: print "No Best Solution".

Need to convert profit to integer? It's linear with integer coefficients. But x1,x2,x3 are continuous? We didn't set integer for production. Should production be integer? In manufacturing, number of items must be integer. But problem may treat as continuous. But they didn't specify integer. But we have machine binary. So production can be fractional but unrealistic. But the problem likely expects integer. But we can keep continuous; solver will produce fractional optimum. That might be fine. But we can also set integer variables for production. But then it's MILP. That may produce integer solution. But it's easier to keep continuous.

We need to print only the optimal objective value. Format: likely integer or float. We'll print as integer if it's integer else float with maybe no formatting.

Let's compute optimum manually: We can solve quickly. Let's attempt to solve by reasoning.

Profit per unit: shirt 6, shorts 4, pants 7.

Constraints:

Labor: 3x1 + 2x2 + 6x3 <=150
Cloth: 4x1 + 3x2 + 4x3 <=160

We want maximize 6x1+4x2+7x3 minus machine costs.

Machine costs: 200,150,100.

But we can consider that we must pay machine cost if produce any of that type. So we need to decide if produce each type.

Because machine costs are fixed per week, we might consider each type individually: For each type, if we produce at least one unit, we pay machine cost. So optimum may produce only one type if others are not profitable after machine cost.

Let's evaluate each type's net profit per unit: shirt 6, shorts 4, pants 7. Pants highest. But need to pay machine cost. Let's compute maximum possible units for each type given constraints.

Shirt: labor 3h, cloth 4yd. Max by labor: 150/3=50. By cloth:160/4=40. So max 40 shirts. Profit before machine cost: 6*40=240. Subtract machine cost 200: net 40.

Shorts: labor 2h, cloth 3yd. Max by labor:75, cloth:53. So max 53 shorts. Profit before machine cost: 4*53=212. Subtract 150: 62.

Pants: labor 6h, cloth 4yd. Max by labor:25, cloth:40. So max 25 pants. Profit before machine cost: 7*25=175. Subtract 100: 75.

So pants seems best if only produce one type. But we can mix.

But we need to pay machine cost only once each. So maybe produce some shirts and pants simultaneously.

Let's try to solve LP ignoring machine costs first: maximize 6x1+4x2+7x3 subject to constraints. Then subtract machine costs for each type used. But we might need to decide machine usage.

We can brute force by enumerating which types are produced (subset). For each subset, we solve LP with variables for those types only, and add machine cost. Since only 3 types, subsets 7. Solve each LP.

Let's do quick manual: Use python? But offline.

We'll do reasoning: For each subset, we solve LP.

Case 1: Only shirts: objective 6x1, constraints: 3x1 <=150 => x1 <=50; 4x1 <=160 => x1 <=40. So x1=40. Profit: 6*40=240 -200 =40.

Case 2: Only shorts: 4x2, constraints 2x2 <=150 => x2 <=75; 3x2 <=160 => x2 <=53.333. So x2=53.333... Actually 53.333 is fractional. But if we allow fractional, x2=53.333. Profit: 4*53.333=213.333 -150=63.333.

Case 3: Only pants: 7x3, constraints 6x3 <=150 => x3 <=25; 4x3 <=160 => x3 <=40. So x3=25. Profit: 7*25=175 -100=75.

Case 4: Shirts + shorts: maximize 6x1+4x2 subject to 3x1+2x2 <=150, 4x1+3x2 <=160. Solve LP. This is two variables. Solve constraints. We can find intersection of constraints: Solve 3x1+2x2=150 and 4x1+3x2=160 simultaneously. Solve linear system.

Let's solve: from first, 2x2 = 150 - 3x1 => x2 = (150-3x1)/2. Plug into second: 4x1 + 3*(150-3x1)/2 = 160. Multiply 2: 8x1 + 3*(150-3x1) = 320 => 8x1 + 450 -9x1 = 320 => -x1 +450 = 320 => x1 = 130. So x1=130 > constraints? But x1 cannot exceed from labor? Wait we used equality of constraints, but this gives x1=130, x2 = (150-3*130)/2 = (150-390)/2 = -120/2 = -60, negative. So intersection outside feasible region. So optimal at boundary of one constraint.

We need to solve LP: maximize 6x1+4x2 subject to constraints. We can use corner points: (0,0), (0, min(75,53.33)) = (0,53.33). (x1 max when x2=0: 3x1 <=150 => x1 <=50; 4x1 <=160 => x1 <=40. So x1 max 40. So (40,0). Also intersection of labor and cloth constraints? Solve 3x1+2x2=150, 4x1+3x2=160, we saw infeasible. Check intersection of labor with x2=0: 3x1=150 => x1=50 violates cloth: 4*50=200 >160, so not feasible. Intersection of cloth with x1=0: 3x2=160 => x2=53.33, labor: 2*53.33=106.66 <=150, feasible. Intersection of labor with cloth: we solved gives negative. So feasible vertices: (0,0),(0,53.33),(40,0). Evaluate objective: (0,53.33): 4*53.33=213.33. (40,0): 6*40=240. So best is (40,0). So produce only shirts. Profit: 240-200=40.

Case 5: Shirts + pants: maximize 6x1+7x3. Constraints: 3x1+6x3 <=150; 4x1+4x3 <=160. Solve.

Vertices: (0,0),(0, max x3?) from constraints: when x1=0: 6x3 <=150 => x3 <=25; 4x3 <=160 => x3 <=40. So x3 <=25. So (0,25). When x3=0: 3x1 <=150 => x1 <=50; 4x1 <=160 => x1 <=40. So x1 <=40. So (40,0). Intersection of constraints: Solve 3x1+6x3=150; 4x1+4x3=160. Solve linear system. Multiply second by 1.5: 6x1+6x3=240. Subtract first: (6x1+6x3)-(3x1+6x3)=240-150 => 3x1=90 => x1=30. Then plug into second: 4*30+4x3=160 => 120+4x3=160 => 4x3=40 => x3=10. So point (30,10). Evaluate objective: 6*30+7*10=180+70=250. Compare with (40,0): 240. (0,25): 175. So best is (30,10). Profit before machine costs: 250. Machine cost: 200 for shirts + 100 for pants = 300. So net = -50. So not good.

Case 6: Shorts + pants: maximize 4x2+7x3. Constraints: 2x2+6x3 <=150; 3x2+4x3 <=160. Feasible vertices: (0,0),(0, max x3?) x1=0: 6x3 <=150 => x3 <=25; 4x3 <=160 => x3 <=40. So (0,25). x3=0: 2x2 <=150 => x2 <=75; 3x2 <=160 => x2 <=53.33. So (0,53.33). Intersection: solve 2x2+6x3=150; 3x2+4x3=160. Solve linear: multiply first by 3: 6x2+18x3=450. Multiply second by 2: 6x2+8x3=320. Subtract: 10x3=130 => x3=13. Then 2x2+6*13=150 => 2x2+78=150 => 2x2=72 => x2=36. So (36,13). Evaluate objective: 4*36+7*13=144+91=235. Compare with (0,53.33): 4*53.33=213.33. (0,25): 175. So best is (36,13). Profit before machine costs: 235. Machine costs: 150+100=250. Net: -15.

Case 7: All three: maximize 6x1+4x2+7x3 subject to constraints. Solve LP. Could find optimum at intersection of two constraints? Let's find intersection of labor and cloth: Solve 3x1+2x2+6x3=150; 4x1+3x2+4x3=160. This is two equations with three variables; optimum will be at corner where one variable zero. Try each variable zero:

- x1=0: Solve 2x2+6x3=150; 3x2+4x3=160. Solve: Multiply first by 3: 6x2+18x3=450. Multiply second by 2: 6x2+8x3=320. Subtract: 10x3=130 => x3=13; then 2x2+6*13=150 => 2x2+78=150 => 2x2=72 => x2=36. So (0,36,13). Profit: 4*36+7*13=144+91=235.

- x2=0: Solve 3x1+6x3=150; 4x1+4x3=160. Solve: multiply second by 1.5: 6x1+6x3=240. Subtract first: (6x1+6x3)-(3x1+6x3)=240-150 => 3x1=90 => x1=30. Then 4*30+4x3=160 => 120+4x3=160 => 4x3=40 => x3=10. So (30,0,10). Profit: 6*30+7*10=180+70=250.

- x3=0: Solve 3x1+2x2=150; 4x1+3x2=160. Solve: multiply first by 3: 9x1+6x2=450. Multiply second by 2: 8x1+6x2=320. Subtract: x1=130, negative for x2. So infeasible.

Also corners where only one variable positive: (40,0,0),(0,53.33,0),(0,0,25). Evaluate objective: (40,0,0): 240; (0,53.33,0): 213.33; (0,0,25):175.

Also check intersection of labor with cloth and one variable zero? Already did. So best objective 250 at (30,0,10). But we also need machine costs: 200+100=300. Net: -50. So not good.

Thus best net profit is 75 with only pants. So optimal solution: produce 25 pants, no other types, rent pants machine. Profit 75. That is best among all subsets.

Thus optimal objective value is 75.

But we need to compute with solver and print 75.

We need to ensure solver chooses integer production? If we allow continuous, we got 25 pants exactly. So profit 75.

Thus program will output 75.

We need to print only 75. Should we print as integer? Probably print as integer: 75. So code prints 75.

Edge: If solver returns float, we print as int if close to integer. But we can just print profit_value with maybe int(profit_value) if it's near integer. But we can just print profit_value with default print. It might print 75.0. But problem says print ONLY the optimal objective value. It doesn't specify formatting. Usually they expect integer.

We can round to nearest integer.

We'll produce code:

- Import pywraplp
- Create solver
- Variables: x1,x2,x3 continuous, m_shirt,m_shorts,m_pants binary.
- Constraints: labor, cloth.
- Machine constraints: x1 <= 50*m_shirt, x2 <= 53*m_shorts, x3 <= 40*m_pants (big M). Or use 100.
- Objective: maximize 6*x1+4*x2+7*x3 - 200*m_shirt - 150*m_shorts - 100*m_pants
- Solve.
- If status==OPTIMAL: print(round(profit, 6)) but round to int if close to int.

Check status: solver.OPTIMAL, solver.FEASIBLE? For unbounded, solver.UNBOUNDED.

So code prints accordingly.

Let's write code accordingly.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Variables: production (continuous), machine rental (binary)
    x_shirt = solver.NumVar(0.0, solver.infinity(), 'x_shirt')
    x_short = solver.NumVar(0.0, solver.infinity(), 'x_short')
    x_pants = solver.NumVar(0.0, solver.infinity(), 'x_pants')

    m_shirt = solver.IntVar(0, 1, 'm_shirt')
    m_short = solver.IntVar(0, 1, 'm_short')
    m_pants = solver.IntVar(0, 1, 'm_pants')

    # Constraints: labor and cloth availability
    solver.Add(3 * x_shirt + 2 * x_short + 6 * x_pants <= 150)  # labor
    solver.Add(4 * x_shirt + 3 * x_short + 4 * x_pants <= 160)  # cloth

    # Machine constraints: if no machine rented, production must be zero
    BIG_M_SHIRT = 50   # maximum shirts possible by constraints
    BIG_M_SHORT = 54   # maximum shorts possible by constraints
    BIG_M_PANTS = 40   # maximum pants possible by constraints

    solver.Add(x_shirt <= BIG_M_SHIRT * m_shirt)
    solver.Add(x_short <= BIG_M_SHORT * m_short)
    solver.Add(x_pants <= BIG_M_PANTS * m_pants)

    # Objective: maximize profit
    profit = (
        6 * x_shirt + 4 * x_short + 7 * x_pants
        - 200 * m_shirt - 150 * m_short - 100 * m_pants
    )
    solver.Maximize(profit)

    # Solve the problem
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        obj_val = solver.Objective().Value()
        # Print as integer if close to integer, else as float
        if abs(obj_val - round(obj_val)) < 1e-6:
            print(int(round(obj_val)))
        else:
            print(obj_val)
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```
