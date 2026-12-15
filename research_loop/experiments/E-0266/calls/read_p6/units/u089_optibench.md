# optibench-435 seed 2 (optibench) group FIXED
gold 12800.0 | CHEAP answer 12857.0 | THINK answer 12800.0

## Problem
East Oak Designs are famous for its high-end furniture. Each sofa produced by East Oak Designs nets the company a profit of $400. Each kitchen cabinet yields a $1200 profit. Every week, 100 gallons of lacquer and 300 lengths of high-quality oak are available. Each sofa requires approximately 3 gallon of lacquer and 10 length of oak. Each kitchen cabinet takes 10 gallon of lacquer and 24 lengths of wood. What should the production plan for East Oak Designs to make a maximum profit?

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

# Create a linear solver with SCIP backend
solver = pywraplp.Solver.CreateSolver('SCIP')
if not solver:
    print('No Best Solution')
    exit()

# Decision variables: number of sofas and cabinets (continuous, can be fractional)
sofas = solver.NumVar(0, solver.infinity(), 'sofas')
cabinets = solver.NumVar(0, solver.infinity(), 'cabinets')

# Objective: maximize profit
solver.Maximize(400 * sofas + 1200 * cabinets)

# Resource constraints
solver.Add(3 * sofas + 10 * cabinets <= 100)   # lacquer
solver.Add(10 * sofas + 24 * cabinets <= 300)  # oak lengths

# Solve
status = solver.Solve()

# Check for optimal solution
if status == pywraplp.Solver.OPTIMAL:
    print(int(solver.Objective().Value()))
else:
    print('No Best Solution')

```

## THINK reasoning (3505 tokens)
We need to formulate linear programming: maximize profit = 400 * sofas + 1200 * cabinets. Constraints: 3*sofas + 10*cabinets <= 100 (lacquer gallons). 10*sofas + 24*cabinets <= 300 (oak lengths). Variables presumably nonnegative. They didn't specify integer, but high-end furniture production counts likely integer. But linear programming can yield fractional; but we can choose integer or not. Problem says "high-end furniture" but not "integer". Might be integer but not required. Let's use linear programming with continuous variables. Use OR-Tools cp-sat? That's integer solver but we can use linear solver. Use pywraplp. Solve. Print objective value. If infeasible or unbounded, print "No Best Solution". But with bounded constraints, it's bounded. So output objective.

Compute optimal solution: Solve linear program.

Let x = sofas, y = cabinets.

Constraints:
3x + 10y <= 100
10x + 24y <= 300
x >= 0, y >= 0

Objective: maximize 400x + 1200y.

We can solve manually. Two constraints.

Graph intersection: Solve equality 3x + 10y = 100 -> y = (100-3x)/10 = 10 - 0.3x.

Second: 10x + 24y = 300 -> y = (300-10x)/24 = 12.5 - (10/24)x = 12.5 - 0.4166667x.

Intersection: set equal:
10 - 0.3x = 12.5 - 0.4166667x
Bring terms: 0.4166667x - 0.3x = 12.5 - 10 => 0.1166667x = 2.5 => x = 2.5 / 0.1166667 ≈ 21.428571? Let's compute: 0.1166667 = 7/60? Actually 0.3 = 3/10, 0.4166667=5/12. difference = 5/12 - 3/10 = (25-18)/60 = 7/60 ≈ 0.1166667. So x = 2.5 / (7/60) = 2.5 * 60/7 = 150/7 ≈ 21.42857. y from first: y = 10 - 0.3*21.42857 = 10 - 6.42857 = 3.57143. Or second: y = 12.5 - 0.4166667*21.42857 = 12.5 - 8.92857 = 3.57143. Good.

Check nonnegativity: both positive.

Now evaluate profit: 400*21.42857 = 8571.428? 400*21.42857 = 8571.428. 1200*3.57143 = 4285.714. Sum = 12857.142. So about 12857.14.

Check corner points: (x=0,y=0) profit 0. (x=0, y from first constraint: y <= 10; from second: y <= 12.5. So y=10. Profit 12000. (x=0,y=10) profit 12000. (x=0,y=12.5) violates first? Actually 10y <=100 -> y<=10. So max y=10. So 12000.

Similarly x from first: x <= 100/3 ≈ 33.33; from second: x <= 30. So x=30 is feasible? Check first: 3*30 = 90 <=100 OK; second: 10*30 = 300 <=300 OK. So x=30, y=0. Profit 400*30=12000. So same.

The intersection gives 12857 > 12000, so optimum at intersection.

Thus optimum objective 12857.142857... But solver will produce rational maybe 12857.142857142857? For linear solver, objective will be rational? Might be 12857.142857142857. But we need to print the optimal objective value exactly? It says print ONLY the optimal objective value. Usually print as a number. We'll print as a float maybe. But need to ensure no extra formatting. We can print using print(opt_value) where opt_value is a float. Might produce 12857.142857142857. Or maybe 12857.142857142857? That's fine.

But we must consider if solver uses integer variables, then optimum might be integer. Let's check integer optimum. Solve integer linear program: maximize 400x + 1200y with constraints as above. Since constraints are small, we can brute force or solve with CP-SAT. Let's brute: x integer 0-30, y integer 0-10. For each, check constraints. Let's find optimum integer.

We can search manually: Because profit coefficient ratio: 1200/400=3. So cabinet yields 3 times profit of sofa. But requires 10 lacquer vs 3 for sofa, ratio ~3.33; oak: 24 vs 10, ratio 2.4. So cabinets produce higher profit per resource? Let's check profit per gallon: sofa 400/3 ≈133.33; cabinet 1200/10=120. So sofa slightly higher per gallon. Profit per oak: sofa 400/10=40; cabinet 1200/24=50. So cabinet higher per oak. So tradeoff.

Check integer optimum by exploring boundary intersection: x=21, y=3? Let's test x=21, y=3: constraints: 3*21+10*3=63+30=93 <=100 ok. 10*21+24*3=210+72=282 <=300 ok. Profit 400*21+1200*3=8400+3600=12000. Not as good as 12857.

Try x=22, y=3: 3*22+10*3=66+30=96 <=100 ok. 10*22+24*3=220+72=292 <=300 ok. Profit=400*22+1200*3=8800+3600=12400.

x=23, y=3: 3*23+30=69+30=99 <=100. 10*23+72=230+72=302 >300 violates.

x=22, y=4: 3*22+10*4=66+40=106 >100 fails.

x=21, y=4: 3*21+40=63+40=103 >100 fails.

x=20, y=4: 60+40=100 OK. 200+96=296 <=300. Profit=400*20+1200*4=8000+4800=12800.

x=20, y=4 gives 12800.

x=20, y=5: 60+50=110 >100 fails.

x=19, y=4: 57+40=97 OK. 190+96=286 OK. Profit=400*19+1200*4=7600+4800=12400.

x=19, y=5: 57+50=107 >100 fails.

x=18, y=5: 54+50=104 >100 fails.

x=17, y=5: 51+50=101 >100 fails.

x=16, y=5: 48+50=98 OK. 160+120=280 OK. Profit=400*16+1200*5=6400+6000=12400.

x=15, y=5: 45+50=95 OK. 150+120=270 OK. Profit=6000+6000=12000.

x=15, y=6: 45+60=105 >100 fails.

x=14, y=6: 42+60=102 >100 fails.

x=13, y=6: 39+60=99 OK. 130+144=274 OK. Profit=5200+7200=12400.

x=12, y=6: 36+60=96 OK. 120+144=264 OK. Profit=4800+7200=12000.

x=11, y=6: 33+60=93 OK. 110+144=254 OK. Profit=4400+7200=11600.

x=10, y=6: 30+60=90 OK. 100+144=244 OK. Profit=4000+7200=11200.

x=9, y=7: 27+70=97 OK. 90+168=258 OK. Profit=3600+8400=12000.

x=8, y=7: 24+70=94 OK. 80+168=248 OK. Profit=3200+8400=11600.

x=7, y=7: 21+70=91 OK. 70+168=238 OK. Profit=2800+8400=11200.

x=6, y=7: 18+70=88 OK. 60+168=228 OK. Profit=2400+8400=10800.

x=5, y=8: 15+80=95 OK. 50+192=242 OK. Profit=2000+9600=11600.

x=4, y=8: 12+80=92 OK. 40+192=232 OK. Profit=1600+9600=11200.

x=3, y=8: 9+80=89 OK. 30+192=222 OK. Profit=1200+9600=10800.

x=2, y=9: 6+90=96 OK. 20+216=236 OK. Profit=800+10800=11600.

x=1, y=9: 3+90=93 OK. 10+216=226 OK. Profit=400+10800=11200.

x=0, y=10: 0+100=100 OK. 0+240=240 OK. Profit=12000.

x=30,y=0: 90+0=90 <=100; 300+0=300 <=300. Profit=12000.

We also need to consider x=21, y=4? Already fails.

x=22,y=3 gives 12400. x=20,y=4 gives 12800. x=21,y=3 gives 12000. x=20,y=4 best so far 12800. x=21,y=4 fails. x=19,y=4 gives 12400. x=18,y=5 fails. x=17,y=5 fails. x=16,y=5 gives 12400. x=15,y=5 gives 12000. So integer optimum appears to be 12800 at (20,4). Check maybe x=21,y=3? 12000. So optimum integer is 12800. But we should confirm if any other integer yields higher: maybe x=19,y=5? fails. x=18,y=5 fails. x=17,y=5 fails. x=20,y=4 is highest so far. x=22,y=3 12400. So yes optimum integer 12800.

Now which solver? OR-Tools linear solver can handle continuous and integer. If we set variables as integers, we get 12800. But problem didn't specify integer. But typical production planning might be integer. But we can choose continuous. The question: "What should the production plan for East Oak Designs to make a maximum profit?" That implies integer. But they didn't ask for plan, just print objective. So we need to choose.

But we need to print optimal objective value. If we choose integer, we output 12800. If we choose continuous, we output 12857.142857142857. Which one is expected? Hard to know. But typical simple linear programming example might use continuous. But since they talk about "sofa" and "kitchen cabinet" production, usually integer. But the problem statement: "Each sofa produced by East Oak Designs nets the company a profit of $400. Each kitchen cabinet yields a $1200 profit." Usually we can't produce fractional sofa or cabinet. So integer. So I think we should use integer solver. OR-Tools CP-SAT or linear solver with integer variables. Use OR-Tools CP-SAT because it's integer solver. But CP-SAT is a constraint programming solver, but can solve integer linear programming. Use cp_model. Add constraints. Solve. Then objective. Print objective. If infeasible or unbounded, print "No Best Solution". But with CP-SAT, we can get optimum. If unbounded, we can detect? CP-SAT might not detect unbounded. But constraints bound variables.

Thus code:

```
from ortools.sat.python import cp_model

model = cp_model.CpModel()
x = model.NewIntVar(0, 1000, 'sofas')
y = model.NewIntVar(0, 1000, 'cabinets')
model.Add(3*x + 10*y <= 100)
model.Add(10*x + 24*y <= 300)
model.Maximize(400*x + 1200*y)
solver = cp_model.CpSolver()
status = solver.Solve(model)
if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
    print(solver.ObjectiveValue())
else:
    print('No Best Solution')
```

But cp_model.ObjectiveValue returns float? Actually cp_model returns int? It returns float. But objective is integer. So print integer.

But cp_model may return 12800.0. Print as int? The print will produce 12800.0. Might be okay. But maybe they want integer. We can cast int.

Also need to consider if solver returns unbounded: cp_model has status cp_model.OPTIMAL, cp_model.FEASIBLE, cp_model.INFEASIBLE, cp_model.MODEL_INVALID, cp_model.OPTIMAL? There is also cp_model.UNBOUNDED? Actually CP-SAT supports unbounded? I'm not sure. According to docs, cp_model.OPTIMAL or cp_model.FEASIBLE. There is no unbounded. But for linear programming with continuous variables we can use pywraplp. But we can use linear solver with integer variables. pywraplp's solver can be used with integer. Let's use pywraplp with SCIP solver. That can handle linear integer.

```
from ortools.linear_solver import pywraplp

solver = pywraplp.Solver.CreateSolver('SCIP')
```

Set variables as integer: solver.IntVar(0, solver.infinity(), 'sofas') etc.

Set constraints. Set objective. Solve. Get solver.Status().

Check status: if solver.Status() == pywraplp.Solver.OPTIMAL or solver.Status() == pywraplp.Solver.FEASIBLE: print objective. Else: print 'No Best Solution'.

Thus code.

We need to ensure we print only objective value. No other prints.

Also consider that solver may produce 12800.0. We can convert to int.

Implement.

Edge: if no best solution, print exactly "No Best Solution".

Let's write code accordingly.

Check pywraplp.Solver.OPTIMAL: It's a constant. So we can do:

```
status = solver.Solve()
if status == pywraplp.Solver.OPTIMAL or status == pywraplp.Solver.FEASIBLE:
    print(int(solver.Objective().Value()))
else:
    print('No Best Solution')
```

But solver.Objective().Value() returns float. Cast to int. If objective is 12800.0, int is 12800.

But if objective is fractional, cast to int truncates. But we want exact. But integer solver gives integer. Good.

Thus code.

Potential pitfalls: In pywraplp, solver.Status() is returned by solver.Solve().

So we do:

```
status = solver.Solve()
if status == pywraplp.Solver.OPTIMAL or status == pywraplp.Solver.FEASIBLE:
    print(int(solver.Objective().Value()))
else:
    print('No Best Solution')
```

Test.

Thus final code.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables: number of sofas and cabinets (non‑negative integers)
    sofas = solver.IntVar(0, solver.infinity(), 'sofas')
    cabinets = solver.IntVar(0, solver.infinity(), 'cabinets')

    # Resource constraints
    solver.Add(3 * sofas + 10 * cabinets <= 100)   # lacquer (gallons)
    solver.Add(10 * sofas + 24 * cabinets <= 300)   # oak (lengths)

    # Objective: maximize profit
    profit = solver.Objective()
    profit.SetCoefficient(sofas, 400)
    profit.SetCoefficient(cabinets, 1200)
    profit.SetMaximization()

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL or status == pywraplp.Solver.FEASIBLE:
        # Objective value is an integer for this integer program
        print(int(profit.Value()))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```
