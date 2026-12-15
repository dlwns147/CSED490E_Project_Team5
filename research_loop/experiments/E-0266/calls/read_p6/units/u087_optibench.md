# optibench-36 seed 2 (optibench) group FIXED
gold 12600.0 | CHEAP answer 12860.0 | THINK answer 12600.0

## Problem
A hospital can transport their patients either using a type II ambulance or hospital van. The hospital needs to transport 320 patients every day. A type II ambulance is mounted on a truck-style chassis and can move 20 patients every shift and costs the hospital (including gas and salary) $820. A hospital van can move 15 patients and costs the hospital $550 every shift. The hospital can have at most 60% of shifts be hospital vans due to union limitations of the type II ambulance drivers. How many of shift using each type of vehicle should be scheduled to minimize the total cost to the hospital?

## CHEAP code (no reasoning)
```python
#!/usr/bin/env python3
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Decision variables: number of ambulance and van shifts
    x = model.NewIntVar(0, 1000, 'ambulance')
    y = model.NewIntVar(0, 1000, 'van')

    # Capacity constraint: 20 patients per ambulance, 15 per van
    model.Add(20 * x + 15 * y >= 320)

    # Union limitation: at most 60% of shifts are vans
    # y <= 0.6*(x + y)  -> 10*y <= 6*(x + y) -> 4*y <= 3*x
    model.Add(4 * y <= 3 * x)

    # Objective: minimize cost
    model.Minimize(820 * x + 550 * y)

    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(int(solver.ObjectiveValue()))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## THINK reasoning (4533 tokens)
We need to write a Python 3 program that solves a linear integer programming problem: minimize cost subject to capacity constraints. Variables: number of shifts with ambulance (A) and van (V). Each shift can be either ambulance or van? Probably each shift uses one vehicle. Each shift can be either type II ambulance or van. Need to transport 320 patients per day. Each ambulance shift moves 20 patients, van moves 15 patients. So 20*A + 15*V >= 320? Actually exactly? It says transport 320 patients every day. So maybe exactly 320 patients. But typical such problems: capacity must be at least 320. We can minimize cost while meeting capacity. If we allow exceeding capacity, cost might increase. But we can also use equality. Let's choose >= 320. But maybe equality is better. Let's think: Suppose we have 320 patients exactly. Then we can use 16 ambulance shifts: 16*20=320, cost 16*820=13120. Or we could use van: 22 shifts: 22*15=330, cost 22*550=12100. Actually 22*15=330 > 320, but capacity >. So cost 12100 < 13120. But we could use mix. Let's solve.

Let A integer >=0, V integer >=0. Minimize 820 A + 550 V subject to 20 A + 15 V >= 320 and V <= 0.6*(A+V) because at most 60% of shifts be vans. Equivalent V <= 0.6*(A+V) => V <= 0.6A + 0.6V => V - 0.6V <= 0.6A => 0.4V <= 0.6A => V <= 1.5 A. So constraint: V <= 1.5 A. Also A+V integer.

We need to find minimal cost. Let's solve manually: cost per patient: ambulance 820/20=41, van 550/15=36.666... So van cheaper per patient. But union constraint: V <= 1.5A. So we cannot have too many vans relative to ambulances. So we need to find optimum.

Let’s express V <= 1.5 A. Also we want to minimize cost. Since van cheaper, we want as many vans as possible. So we will set V = 1.5 A (tight constraint). Then capacity: 20A + 15V = 20A + 15*1.5A = 20A + 22.5A = 42.5A >= 320 => A >= 320/42.5 = 7.529... So A >= 8. Then V = 1.5*8 = 12. So capacity: 20*8 + 15*12 = 160 + 180 = 340 >= 320. Cost: 8*820 + 12*550 = 6560 + 6600 = 13160. If A=9, V=13.5 not integer. But V must be integer. We need integer variables. So we need to search integer solutions. Let's brute force.

We can write a small program to find optimum. But let's do mental: Let's consider A from 0 to maybe 20. For each A, V must be integer <=1.5A. So V max = floor(1.5A). To minimize cost, we want maximum V allowed. So V = floor(1.5A). Then check capacity: 20A + 15V >= 320. Compute cost. Let's compute quickly:

A=0: V <=0, capacity 0 < 320, invalid.

A=1: V <=1.5 => floor 1. So V=1. capacity 20+15=35 < 320.

A=2: V <=3 => V=3. capacity 40+45=85 < 320.

A=3: V <=4.5 => V=4. capacity 60+60=120 < 320.

A=4: V <=6 => V=6. capacity 80+90=170 < 320.

A=5: V <=7.5 => V=7. capacity 100+105=205 < 320.

A=6: V <=9 => V=9. capacity 120+135=255 < 320.

A=7: V <=10.5 => V=10. capacity 140+150=290 < 320.

A=8: V <=12 => V=12. capacity 160+180=340 >=320. cost = 8*820 + 12*550 = 6560+6600=13160.

A=9: V <=13.5 => V=13. capacity 180+195=375 >=320. cost = 9*820 + 13*550 = 7380 + 7150 = 14530.

A=10: V <=15 => V=15. capacity 200+225=425 >=320. cost = 10*820 + 15*550 = 8200 + 8250 = 16450.

A=11: V <=16.5 => V=16. capacity 220+240=460 >=320. cost = 11*820 + 16*550 = 9020 + 8800 = 17820.

A=12: V <=18 => V=18. capacity 240+270=510. cost = 12*820 + 18*550 = 9840 + 9900 = 19740.

So best is A=8, V=12 with cost 13160. But maybe other combos where V < floor(1.5A) but capacity requirement could be met with fewer V? Actually we want cost minimal. If we reduce V relative to max, capacity decreases, might need more A. But cost per shift: ambulance is more expensive. So increasing A increases cost more per shift. So to minimize cost, we want as many vans as possible, but if we can't satisfy capacity with max V, we need to increase A. But we already found capacity satisfied with A=8, V=12. So this is minimal cost.

But we should check if any solution with V less than max but A slightly less could produce lower cost? For example A=7, V=12? But V <=1.5*7=10.5 so V can't be 12. So no.

What about A=6, V=12? V <=9, so no.

Thus best is A=8, V=12.

Check if any solution with A=5, V=15? V <=7.5, no.

Thus optimum cost 13160.

But we might consider using equality 20A+15V = 320 to reduce over capacity. But that might produce lower cost? Let's test.

We want 20A + 15V = 320. Solve integer solutions. Equivalent to 4A + 3V = 64. Solve integer solutions. Let's search. V = (64-4A)/3. For integer V, 64-4A must be divisible by 3. 4A mod3 cycles: A mod3 gives 4A mod3 = (A mod3)*1? Since 4 mod3=1, so 4A mod3 = A mod3. So 64-4A mod3 = 64 mod3 - A mod3 = 1 - A mod3. So need 1 - A mod3 =0 => A mod3 =1. So A = 1,4,7,10,... But A must be such that V >=0 integer. Let's try:

A=1 => V=(64-4)/3=60/3=20. V <=1.5 =>1.5 => V<=1, so V=20 violates. So not feasible.

A=4 => V=(64-16)/3=48/3=16. V <=6 => 16>6 invalid.

A=7 => V=(64-28)/3=36/3=12. V <=10 =>12>10 invalid.

A=10 => V=(64-40)/3=24/3=8. V <=15 => 8 <=15 OK. So A=10, V=8 satisfies equality 20*10+15*8=200+120=320. And V <=1.5A? 8 <=15 => OK. Cost = 10*820 + 8*550 = 8200+4400=12600. Wait cost lower than 13160. So this is better! But we must check union constraint: at most 60% of shifts be hospital vans. That is V <= 0.6*(A+V). For A=10, V=8, total shifts = 18. V=8, 8/18 = 44.44% <=60%. So constraint satisfied. So this solution is feasible and has lower cost 12600. Did we miss earlier because we assumed V max allowed? We set V to floor(1.5A) but we didn't enforce union constraint properly. Wait we used V <=1.5A derived from V <= 0.6*(A+V). That is correct. But V <=1.5A is a derived inequality. For A=10, V=8, we have V <=1.5A => 8 <=15 => true. So it's allowed. But we also must satisfy capacity: 20A+15V >=320. For A=10, V=8: 200+120=320 => ok. So solution feasible.

But we found cost 12600 which is lower. So the optimum is A=10, V=8. Let's verify if any other combination yields lower cost.

Let's brute force search for A up to maybe 20. We'll compute cost for all feasible combos. Let's do mental quickly.

We need 20A+15V >= 320. Also V <= 1.5A. Both A,V integers >=0.

Let's iterate A from 0 to maybe 20:

A=0: V <=0; capacity 0 -> no.

A=1: V <=1.5 => V=1. capacity 35 <320.

A=2: V <=3 => V=3 capacity 85<320.

A=3: V <=4.5 => V=4 capacity 120<320.

A=4: V <=6 => V=6 capacity 170<320.

A=5: V <=7.5 => V=7 capacity 205<320.

A=6: V <=9 => V=9 capacity 255<320.

A=7: V <=10.5 => V=10 capacity 290<320.

A=8: V <=12 => V=12 capacity 340 >=320. cost=13160.

A=9: V <=13.5 => V=13 capacity 375>=320. cost=14530.

A=10: V <=15 => V=15 capacity 425>=320. cost=16450. But we can also try V=8? But we need to satisfy capacity. Actually we can choose V less than max, as long as capacity >=320. For A=10, we can choose V=8: capacity 320 exactly. So we must consider all V values from 0 up to floor(1.5A). So we need to search. Let's do for each A, find minimal cost among V values satisfying capacity and union.

We can do quick mental: For each A, we want to minimize cost 820A + 550V. Since ambulance cost per shift is higher, we want V as large as possible, but also need capacity. But maybe a smaller V with larger A could give lower cost? Actually increasing A increases cost 820 per shift, while decreasing V reduces cost 550 per shift. So trade-off. We need to minimize cost subject to capacity. This is linear optimization.

We can solve via simple enumeration.

Let's compute for A=8: V must satisfy capacity 20*8+15V >=320 => 160+15V >=320 => 15V >=160 => V >= 10.667 => V >=11. But also V <=12. So feasible V = 11 or 12. Let's compute costs:

V=11: cost 8*820 + 11*550 = 6560 + 6050 = 12610. Wait 11*550 = 6050. So total 12610. V=12: cost 13160. So V=11 gives lower cost 12610. But we need to check union: V <=1.5A => 11 <=12 => OK. So A=8, V=11 is feasible with cost 12610. That's less than 12600? No, 12610 >12600. So still not best.

Check A=9: capacity: 20*9+15V >=320 => 180+15V >=320 => 15V >=140 => V>=9.333 => V>=10. V <=13. So feasible V=10,11,12,13.

Compute costs:

V=10: cost 9*820 + 10*550 = 7380+5500=12880.

V=11: 7380+6050=13430.

V=12: 7380+6600=13980.

V=13: 7380+7150=14530.

So best V=10 cost 12880. Still >12600.

A=10: capacity: 200+15V>=320 => V>=8.666 => V>=9? Actually 320-200=120, 120/15=8. So V>=8. Wait 200+15V>=320 => 15V>=120 => V>=8. So V>=8. V <=15. So feasible V=8..15.

Compute cost for each:

V=8: 10*820+8*550=8200+4400=12600.

V=9: 8200+4950=13150.

V=10: 8200+5500=13700.

V=11: 8200+6050=14250.

V=12: 8200+6600=14800.

V=13: 8200+7150=15350.

V=14: 8200+7700=15900.

V=15: 8200+8250=16450.

So best V=8 cost 12600.

A=11: capacity: 220+15V>=320 => 15V>=100 => V>=6.667 => V>=7. V <=16. So V=7..16.

Compute cost for each:

V=7: 11*820+7*550=9020+3850=12870.

V=8: 9020+4400=13420.

V=9: 9020+4950=13970.

V=10: 9020+5500=14520.

V=11: 9020+6050=15070.

V=12: 9020+6600=15620.

V=13: 9020+7150=16170.

V=14: 9020+7700=16720.

V=15: 9020+8250=17270.

V=16: 9020+8800=17820.

So best V=7 cost 12870 >12600.

A=12: capacity: 240+15V>=320 => 15V>=80 => V>=5.333 => V>=6. V <=18. So V=6..18.

Compute cost for each:

V=6: 12*820+6*550=9840+3300=13140.

V=7: 9840+3850=13690.

...

We can see cost will increase.

Thus best is A=10, V=8 cost 12600. So optimum objective 12600.

Check if any solution with A=9, V=10? cost 12880 >12600.

Thus optimum cost 12600.

Now we need to produce program that prints only the optimal objective value (12600). Use OR-Tools. We'll define variables A and V as IntVar. Minimize cost. Add constraints: 20*A + 15*V >= 320, V <= 1.5*A. But V <= 1.5*A is not linear integer, we can rewrite as 2*V <= 3*A? Let's derive: V <= 1.5A => 2V <= 3A. Since integer, we can use 2*V <= 3*A. That is linear.

Also V >=0, A>=0.

We also need to ensure integer variables.

We need to solve with OR-Tools. We'll use cp-sat or linear solver? Since it's linear integer problem, we can use cp-sat. But we can also use linear solver with MIP. Use cp-sat.

But cp-sat uses integer variables and linear constraints. The cost is linear objective.

We need to set model. Use cp.Solver? Actually OR-Tools cp-sat uses cp.Solver() from cp module. Wait we can use from ortools.sat.python import cp_model. We'll use cp_model.CpModel().

Define A = model.NewIntVar(0, 1000, 'A') (upper bound large). V = model.NewIntVar(0, 1000, 'V'). Add constraints: 20*A + 15*V >= 320. Add 2*V <= 3*A. Add objective: minimize 820*A + 550*V.

Then solve. If solution found, print objective value.

We need to handle infeasible/unbounded. But this is bounded. But we can still check if solver status is optimal. Use solver.Status. If status == cp_model.OPTIMAL or cp_model.FEASIBLE? Actually we want optimal. If status is cp_model.OPTIMAL, we can get solution. If status is cp_model.FEASIBLE, maybe it's not optimal? But cp-sat might return FEASIBLE for optimum if you don't set search parameters? But we can check if status is OPTIMAL or FEASIBLE. But we can also set solver parameters to optimize. Use solver.Solve(model). It will find optimum. But we can check status. We'll treat any status that is not cp_model.OPTIMAL as no solution? But if it's FEASIBLE, maybe it's optimal? Let's just check if status is cp_model.OPTIMAL or cp_model.FEASIBLE. But if FEASIBLE but not optimal, we might need to enforce optimum. But we can set solver parameters: solver.parameters.max_time_in_seconds = ... but not necessary.

We'll just check if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE. If not, print "No Best Solution".

But the problem states: If the problem has no optimal solution (infeasible or unbounded), print exactly `No Best Solution`. So if no solution, print that.

Thus code prints only objective value.

Let's implement.

Edge: We need to import cp_model. Let's produce code:

```
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()
    # Variables
    A = model.NewIntVar(0, 1000, 'A')
    V = model.NewIntVar(0, 1000, 'V')
    # Constraints
    model.Add(20 * A + 15 * V >= 320)
    model.Add(2 * V <= 3 * A)
    # Objective
    model.Minimize(820 * A + 550 * V)
    # Solver
    solver = cp_model.CpSolver()
    status = solver.Solve(model)
    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        print(int(solver.ObjectiveValue()))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()
```

But we need to ensure that solver.ObjectiveValue() returns a float? In cp-sat, it returns a float. So cast to int.

Edge: In cp-sat, objective value may be large. But it's fine.

Let's test mentally: The solver will find optimum 12600. So prints 12600.

Double-check constraints: 2*V <= 3*A ensures V <= 1.5A. But we also need to ensure union constraint: at most 60% of shifts be vans. That's V <= 0.6*(A+V). Equivalent 2V <= 3A? Let's confirm: V <= 0.6*(A+V). Multiply both sides by 10: 10V <= 6A + 6V => 4V <= 6A => 2V <= 3A. Yes. Good.

Also we need to consider that number of shifts can be any integer. No other constraints.

Edge: We need to ensure objective minimized. cp-sat will find optimum.

Thus code is ready.

But we must ensure we import cp_model properly.

Also we need to set solver parameters? Not necessary.

Thus final answer: code block with above.

Check that the output is only the objective value. No other prints.

Thus final.

## THINK code
```python
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Decision variables: number of ambulance and van shifts
    A = model.NewIntVar(0, 1000, 'ambulance_shifts')
    V = model.NewIntVar(0, 1000, 'van_shifts')

    # Constraints
    model.Add(20 * A + 15 * V >= 320)          # Transport at least 320 patients
    model.Add(2 * V <= 3 * A)                  # At most 60% of shifts are vans

    # Objective: minimize total cost
    model.Minimize(820 * A + 550 * V)

    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(int(solver.ObjectiveValue()))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```
