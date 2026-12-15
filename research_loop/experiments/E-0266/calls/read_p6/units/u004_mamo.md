# mamo_complex-201 seed 1 (mamo) group FIXED
gold 148.6 | CHEAP answer 149.0 | THINK answer 148.61089494163426

## Problem
International Wool Company operates a large farm on which sheep are raised. The farm manager determined that for the sheep to grow in the desired fashion, they need at least minimum amounts of four nutrients (the nutrients are nontoxic so the sheep can consume more than the minimum without harm). The manager is considering three different grains to feed the sheep. The nutrients listed are A, B, C, and D. For Grain 1: Nutrient A is present in the amount of 20 units per pound. Nutrient B is present in the amount of 10 units per pound. Nutrient C is present in the amount of 50 units per pound. Nutrient D is present in the amount of 6 units per pound. The cost of Grain 1 is 41 cents per pound. For Grain 2: Nutrient A is present in the amount of 30 units per pound. Nutrient B is present in the amount of 10 units per pound. Nutrient C is present in the amount of 30 units per pound. Nutrient D is present in the amount of 2.5 units per pound. The cost of Grain 2 is 36 cents per pound. For Grain 3: Nutrient A is present in the amount of 70 units per pound. Nutrient B is present in the amount of 0 units per pound. Nutrient C is present in the amount of 0 units per pound. Nutrient D is present in the amount of 10 units per pound. The cost of Grain 3 is 96 cents per pound. The minimum daily requirement for each nutrient is also listed: Nutrient A requires 110 units daily. Nutrient B requires 18 units daily. Nutrient C requires 90 units daily. Nutrient D requires 14 units daily. The manager believes that as long as a sheep receives the minimum daily amount of each nutrient, it will be healthy and produce a standard amount of wool. The manager wants to raise the sheep at minimum cost. Find the minimum cost in cents.

## CHEAP code (no reasoning)
```python
#!/usr/bin/env python3
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables: pounds of each grain (continuous, >=0)
    g1 = solver.NumVar(0, solver.infinity(), 'g1')
    g2 = solver.NumVar(0, solver.infinity(), 'g2')
    g3 = solver.NumVar(0, solver.infinity(), 'g3')

    # Nutrient constraints
    # A: 20 g1 + 30 g2 + 70 g3 >= 110
    solver.Add(20 * g1 + 30 * g2 + 70 * g3 >= 110)
    # B: 10 g1 + 10 g2 + 0  g3 >= 18
    solver.Add(10 * g1 + 10 * g2 >= 18)
    # C: 50 g1 + 30 g2 + 0  g3 >= 90
    solver.Add(50 * g1 + 30 * g2 >= 90)
    # D: 6  g1 + 2.5 g2 + 10 g3 >= 14
    solver.Add(6 * g1 + 2.5 * g2 + 10 * g3 >= 14)

    # Objective: minimize cost
    solver.Minimize(41 * g1 + 36 * g2 + 96 * g3)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(round(solver.Objective().Value())))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## THINK reasoning (6902 tokens)
We need to formulate linear program. Decision variables: amount of each grain in pounds. Since grains can be fractional? Likely continuous. No integer constraints needed. So linear program. Use OR-Tools linear solver. We set variables x1, x2, x3 continuous non-negative.

Constraints:

20 x1 + 30 x2 + 70 x3 >= 110 (nutrient A)
10 x1 + 10 x2 + 0 x3 >= 18 (nutrient B)
50 x1 + 30 x2 + 0 x3 >= 90 (nutrient C)
6 x1 + 2.5 x2 + 10 x3 >= 14 (nutrient D)

Objective: minimize 41 x1 + 36 x2 + 96 x3.

All variables continuous >=0.

This is a linear program; solution exists.

Let's solve manually to confirm. But we just need code. But we need to print only objective value.

We need to use OR-Tools: solver = pywraplp.Solver.CreateSolver('SCIP').

If solver is None: print "No Best Solution".

Set variables with solver.NumVar(0.0, solver.infinity(), 'x1') etc.

Constraints: solver.Add(... >= ...). Use solver.GtOrEq? Actually use solver.Add(expr >= value). Use solver.Add(expr >= value). In OR-Tools, constraint is equality or inequality.

Objective: solver.Minimize.

Solve: status = solver.Solve(). If status == pywraplp.Solver.OPTIMAL: print int(round(solver.Objective().Value()))? But objective value might be fractional. We need to print the optimal objective value in cents, which could be fractional? But cost per pound is integer cents, but variables could be fractional, so objective may be fractional. The problem statement says print ONLY the optimal objective value. Might be fractional. Should print as integer? Not specified. Usually print objective value as integer if it's integer. But could be fractional. Let's compute optimum to see if fractional.

We can solve LP quickly. Use linear programming.

Let’s solve. Use linear programming by hand or quick reasoning.

We want minimize cost. Grain 3 is expensive but high in A and D. Grain 1 and 2 cheaper.

We need to satisfy all nutrients.

Set up: variables x1, x2, x3.

Objective: 41x1+36x2+96x3.

Constraints:

A: 20x1+30x2+70x3 >=110
B: 10x1+10x2 >=18 (since grain3 has B=0)
C: 50x1+30x2 >=90
D: 6x1+2.5x2+10x3 >=14

We can try to find optimal solution maybe with x3=0? Let's check feasibility with only x1 and x2.

We need B: 10x1+10x2 >=18 => x1+x2 >=1.8

C: 50x1+30x2 >=90 => 5x1+3x2 >=9

A: 20x1+30x2 >=110 => 2x1+3x2 >=11

D: 6x1+2.5x2 >=14 => 12x1+5x2 >=28

We can solve linear program with 2 variables.

Let's find intersection of constraints:

We can try to satisfy all with x1 and x2 minimal cost. Since cost per unit: 41 for x1, 36 for x2. So cheaper per pound is grain2, but need to check nutrient composition.

We need to find minimal cost solution with x3=0.

We can treat as linear programming with 2 variables. Let's find extreme points.

Constraints as inequalities. We'll find feasible region.

We can try to find intersection of two constraints at a time.

First, consider binding constraints:

Case 1: Use constraints B and C as equalities: x1+x2=1.8 and 5x1+3x2=9.

Solve: From first, x2=1.8 - x1. Plug into second: 5x1+3(1.8 - x1)=9 => 5x1+5.4 -3x1=9 => 2x1=3.6 => x1=1.8. Then x2=0. So x1=1.8, x2=0.

Check other constraints: A: 2*1.8+3*0=3.6 >=11? No. So not feasible.

Case 2: B and A: x1+x2=1.8, 2x1+3x2=11. Solve: Multiply first by 2: 2x1+2x2=3.6. Subtract from second: (2x1+3x2)-(2x1+2x2)=x2=11-3.6=7.4. Then x2=7.4, x1=1.8-7.4=-5.6 not allowed. So infeasible.

Case 3: B and D: x1+x2=1.8, 12x1+5x2=28. Solve: from first, x2=1.8 - x1. Plug: 12x1+5(1.8 - x1)=28 => 12x1+9 -5x1=28 => 7x1=19 => x1≈2.714. Then x2=1.8-2.714=-0.914 negative. infeasible.

Case 4: C and A: 5x1+3x2=9, 2x1+3x2=11. Subtract: (5x1+3x2)-(2x1+3x2)=3x1=9-11=-2 => x1=-0.666, infeasible.

Case 5: C and D: 5x1+3x2=9, 12x1+5x2=28. Solve. Multiply first by 5: 25x1+15x2=45. Multiply second by 3: 36x1+15x2=84. Subtract: (36-25)x1=84-45 => 11x1=39 => x1=3.54545. Then from 5x1+3x2=9 => 5*3.54545+3x2=9 => 17.7273+3x2=9 => 3x2=-8.7273 => x2=-2.9091 negative. infeasible.

Case 6: A and D: 2x1+3x2=11, 12x1+5x2=28. Solve. Multiply first by 5: 10x1+15x2=55. Multiply second by 3: 36x1+15x2=84. Subtract: 26x1=29 => x1≈1.11538. Then from 2x1+3x2=11 => 2*1.11538+3x2=11 => 2.23076+3x2=11 => 3x2=8.76924 => x2≈2.92308. Both positive. Check B: x1+x2=1.11538+2.92308=4.03846 >=1.8, ok. Check C: 5x1+3x2=5*1.11538+3*2.92308=5.5769+8.76924=14.34614 >=9, ok. So this point is feasible. So with x1≈1.11538, x2≈2.92308, x3=0.

Cost: 41*1.11538 + 36*2.92308 = 45.6923 + 105.2308 = 150.9231 cents.

But maybe we can reduce cost using grain3? Grain3 is expensive but high in A and D, but maybe can replace some x1 or x2 to reduce cost? Let's consider using x3 positive.

We could consider extreme point where constraints A and D are active with x3 positive. But we also have B and C constraints.

But maybe optimum uses all three grains.

We can solve LP with all 3 variables. Let's do linear programming solving quickly by reasoning.

We can set up as standard LP. Use linear programming solver or manually compute extreme points.

We can consider that B constraint only involves x1 and x2. Since grain3 has B=0, we need x1+x2 >=1.8. So we need some x1 or x2.

Also C only x1 and x2: 5x1+3x2 >=9.

We also have A: 2x1+3x2+7x3 >=11 (since divide by 10? Wait: A: 20x1+30x2+70x3 >=110 => divide by 10: 2x1+3x2+7x3 >=11.

D: 6x1+2.5x2+10x3 >=14 => divide by 2.5: 2.4x1+1x2+4x3 >=5.6? Wait 6/2.5=2.4, 2.5/2.5=1, 10/2.5=4, RHS 14/2.5=5.6. So D: 2.4x1 + x2 + 4x3 >=5.6.

Objective: 41x1+36x2+96x3.

We can try to use LP solver conceptually: Since grain3 is expensive (96 vs 41,36) but provides high A and D. Maybe we can reduce x1 or x2 by using x3 to satisfy A and D, but must still meet B and C with x1 and x2. Let's see.

We can treat x1 and x2 as variables that supply B and C, and x3 to supply A and D. Since B and C only from x1 and x2, we need to satisfy B and C constraints. Let's solve for minimal cost for x1,x2 subject to B and C, ignoring A and D for now. Then we can add x3 to satisfy A and D.

Given B: x1+x2 >=1.8. C: 5x1+3x2 >=9. We want minimize cost 41x1+36x2, ignoring A and D. Solve LP: This is 2-variable.

We found earlier feasible point x1≈1.11538, x2≈2.92308 giving cost 150.9231. But maybe there is cheaper point? Let's solve LP: minimize 41x1+36x2 subject to constraints. Since cost per unit for x2 is cheaper (36 vs 41), we might want more x2, but x2 also has lower A? Actually C: 5x1+3x2 >=9. Since x2 coefficient 3, x1 coefficient 5. So x1 gives more C per unit. For cost, x2 cheaper but gives less C per unit. For B, both equal coefficient 1. So we need to find optimum: Might be at intersection of B and C constraints (since both binding) or maybe only C binding and B slack? Let's examine.

Set x1=0. Then B: x2>=1.8. C: 3x2>=9 => x2>=3. So x2=3 gives B satisfied (3>=1.8). Cost = 36*3=108. This is cheaper than earlier 150.9. So x1=0, x2=3 is feasible. Check A and D later.

Similarly, x2=0, then x1>=1.8 from B, and 5x1>=9 => x1>=1.8. So x1=1.8 gives B satisfied, C satisfied. Cost 41*1.8=73.8. That's even cheaper. But we need to check A and D constraints: With x1=1.8, x2=0, x3=0, A: 20*1.8=36 <110 => fails. D: 6*1.8=10.8<14 fails. So we need x3 to satisfy A and D.

Thus we need to add x3 to satisfy A and D. Let's see if we can adjust x1 and x2 to reduce cost after adding x3. The LP will choose x3 to satisfy A and D. Since x3 is expensive, we want to minimize x3. So we need to satisfy A and D with minimal x3 given x1,x2. Let's derive x3 needed.

Constraints:

A: 20x1 + 30x2 + 70x3 >=110
D: 6x1 + 2.5x2 + 10x3 >=14

Given x1,x2, we can compute required x3 to satisfy both constraints. Since both are linear, we can compute needed x3 as maximum of two values: x3 >= (110 - 20x1 - 30x2)/70 and x3 >= (14 - 6x1 - 2.5x2)/10. Also x3 >=0.

Thus objective cost: 41x1+36x2+96x3. So we can treat as 2-variable problem with x1,x2 >=0, constraints B and C, and cost function including x3 computed as above.

Thus we can search for optimum by considering all extreme points of x1,x2 satisfying B and C. The feasible region for x1,x2 is intersection of half-planes: x1+x2>=1.8, 5x1+3x2>=9, x1>=0, x2>=0. This is a convex polygon unbounded. The objective includes x3 as function of x1,x2, which is piecewise linear convex? x3 = max(0, f1(x1,x2), f2(x1,x2)). So cost = 41x1+36x2+96*max(...). This is convex piecewise linear. The optimum will occur at a vertex of the region or along intersection where two constraints are binding.

We can evaluate candidate points: intersection of B and C: we solved earlier x1=1.8, x2=0 (B & C). Also intersection of B and x2=0: x1=1.8. Intersection of B and x1=0: x2=1.8. Intersection of C and x1=0: x2=3. Intersection of C and x2=0: x1=1.8. Intersection of B and x1=0? we did: x2=1.8. But that fails C. So not feasible. Intersection of C and x2=0: x1=1.8. That's feasible. So we have points: (1.8,0), (0,3), maybe (1.8,0) is same as before. Also point where B and C both binding gives (1.8,0). Wait earlier we solved intersection of B and C gave x1=1.8, x2=0. Yes. So only two vertices: (1.8,0) and (0,3). Also the region extends beyond these points to infinity. But cost will increase with x1,x2 due to cost coefficients. So optimum likely at one of these vertices or somewhere along the line between them? But the line between them is B or C binding? Let's examine.

The line segment between (1.8,0) and (0,3) is where both constraints B and C are active? Let's check. For any point on segment, B: x1+x2 = 1.8? Wait at (1.8,0) sum=1.8; at (0,3) sum=3. So B is not constant. C: 5x1+3x2 =9? At (1.8,0) 5*1.8=9; at (0,3) 3*3=9. So C is constant at 9 along segment. So along segment, C binding but B slack except at (1.8,0). So all points satisfy C, B >=1.8.

Thus we consider continuous segment of points (x1,x2) such that 5x1+3x2=9, x1>=0, x2>=0. Also B constraint: x1+x2>=1.8. The segment from (1.8,0) to (0,3). For points where x1+x2<1.8 (i.e., near (0,3) with sum 3 >1.8, so always >=1.8. Actually sum at (0,3)=3>1.8. So B is satisfied for all points on segment? Let's check any point: x1+x2 =? For point t from 0 to1: x1 = 1.8*(1-t), x2=3*t. Sum =1.8-1.8t+3t=1.8+1.2t >=1.8. So yes B satisfied. So all points on segment satisfy both constraints.

Thus the feasible region for x1,x2 is the segment plus area beyond. But cost increases with x1,x2. So optimum will be at one of the endpoints or maybe at a point where x3 is minimized.

Now compute cost for each candidate:

1) (1.8,0): compute x3 needed.

A: 20*1.8=36; need 110-36=74 => x3>=74/70=1.05714. D: 6*1.8=10.8; need 14-10.8=3.2 => x3>=3.2/10=0.32. So x3>=1.05714. So choose x3=1.05714. Cost = 41*1.8 + 96*1.05714 = 73.8 + 101.5 = 175.3 approx.

2) (0,3): A: 30*3=90; need 20 => x3>=20/70=0.285714. D: 2.5*3=7.5; need 6.5 => x3>=6.5/10=0.65. So x3>=0.65. Cost = 36*3 + 96*0.65 = 108 + 62.4 = 170.4.

So (0,3) gives lower cost 170.4 vs 175.3.

But maybe a point on segment yields lower cost. Let's param t: x1=1.8-1.8t, x2=3t. 0<=t<=1. Compute x3 needed: from A: x3>= (110-20x1-30x2)/70 = (110-20(1.8-1.8t)-30*3t)/70 = (110-36+36t-90t)/70 = (74 -54t)/70 = (74/70) - (54/70)t = 1.05714 - 0.77143 t. From D: x3>= (14-6x1-2.5x2)/10 = (14-6(1.8-1.8t)-2.5*3t)/10 = (14-10.8+10.8t-7.5t)/10 = (3.2 +3.3t)/10 = 0.32 + 0.33 t. So x3 must be >= max(1.05714 -0.77143 t, 0.32+0.33t). For t=0: max(1.05714,0.32)=1.05714. For t=1: max(0.28571,0.65)=0.65. The two lines cross when 1.05714 -0.77143 t = 0.32 +0.33t => 1.05714-0.32 = 0.77143 t +0.33 t =1.10143 t => 0.73714 = 1.10143 t => t = 0.669. At t=0.669, both equal. For t<0.669, the A line dominates; for t>0.669, D line dominates. So x3 piecewise linear.

Cost function: C(t) = 41x1 + 36x2 + 96x3(t). Compute x1=1.8-1.8t, x2=3t.

Compute base cost: 41x1+36x2 = 41(1.8-1.8t)+36(3t)=73.8-73.8t+108t=73.8+34.2t.

Now x3(t):

For t <=0.669: x3=1.05714-0.77143 t. Then cost add 96x3=101.5 - 74.0 t (since 96*0.77143=74.0 approx). So total cost = 73.8+34.2t +101.5 -74.0 t = 175.3 -39.8 t. So cost decreases with t until t=0.669. At t=0.669, cost = 175.3 -39.8*0.669 ≈175.3 -26.6 =148.7.

For t >=0.669: x3=0.32+0.33t. 96x3=30.72+31.68t. Total cost = 73.8+34.2t +30.72+31.68t = 104.52 +65.88 t. For t=0.669, cost = 104.52 +65.88*0.669 = 104.52 +44.0 =148.52. Slight difference due to rounding. So optimum at t around 0.669 gives cost ~148.5. That's lower than earlier 170.4. So optimum seems near t=0.669.

Thus optimum occurs when both constraints A and D are binding? Actually at intersection of the two lines for x3, we have both A and D constraints binding, and also C binding. So all three constraints binding. B is slack. So optimum at point where C, A, D all binding, with x3 positive. That gives minimal cost.

We can compute exact solution by solving equations:

Constraints:
C: 5x1 + 3x2 = 9
A: 20x1 + 30x2 + 70x3 = 110
D: 6x1 + 2.5x2 + 10x3 = 14
B: x1 + x2 >= 1.8 (should hold automatically).

Solve for x1,x2,x3.

We have 3 equations, 3 unknowns. Solve.

From C: 5x1 + 3x2 = 9 -> x1 = (9-3x2)/5.

Plug into A: 20*((9-3x2)/5) + 30x2 + 70x3 = 110 => 4*(9-3x2) + 30x2 + 70x3 = 110 => 36 -12x2 + 30x2 + 70x3 = 110 => 18x2 + 70x3 = 74 => divide by 2: 9x2 + 35x3 = 37.

From D: 6*((9-3x2)/5) + 2.5x2 + 10x3 = 14 => (54-18x2)/5 + 2.5x2 + 10x3 = 14. Multiply 5: 54 -18x2 + 12.5x2 + 50x3 = 70 => 54 -5.5x2 + 50x3 = 70 => -5.5x2 + 50x3 = 16 => multiply 2: -11x2 + 100x3 = 32.

Now we have two linear equations:

(1) 9x2 + 35x3 = 37
(2) -11x2 + 100x3 = 32

Solve for x2,x3. Multiply (1) by 11: 99x2 + 385x3 = 407. Multiply (2) by 9: -99x2 + 900x3 = 288. Add: 0x2 + 1285x3 = 695 => x3 = 695/1285 ≈ 0.540. Compute exactly: 695/1285 reduce? 695 and 1285 share gcd? 5 divides both: 695/5=139, 1285/5=257. So x3 = 139/257 ≈ 0.541. Wait 695/1285 simplified to 139/257. So x3=139/257.

Now find x2 from (1): 9x2 = 37 - 35x3 => x2 = (37 - 35x3)/9.

Compute 35x3 = 35*(139/257) = 4865/257 ≈ 18.93. 37 = 37*257/257 = 951? 37*257 = 951? Actually 37*257 = 951? Let's compute: 257*30=7710; 257*7=1799; sum=9509. Wait 257*37: 257*30=7710, 257*7=1799, sum=9509. So 37 = 9509/257. Then 9509/257 - 4865/257 = (9509-4865)/257 = 4644/257. Then x2 = (4644/257)/9 = 4644/(2313) = simplify? 4644/2313 = divide by 3: 1548/771 = divide by 3: 516/257. So x2 = 516/257 ≈ 2.0078.

Now x1 from C: 5x1 + 3x2 = 9 => 5x1 = 9 - 3x2 = 9 - 3*(516/257) = 9 - 1548/257 = (9*257 -1548)/257 = (2313-1548)/257 = 765/257. So x1 = (765/257)/5 = 765/(1285) = simplify? 765 and 1285 share gcd 5: 765/5=153, 1285/5=257. So x1 = 153/257 ≈ 0.5957.

Check B: x1+x2 = (153+516)/257 = 669/257 ≈ 2.602 > 1.8. Good.

Thus optimal solution: x1=153/257, x2=516/257, x3=139/257. Cost: 41x1+36x2+96x3 = compute:

41*(153/257) = (628? 41*153=628? 153*40=6120? Wait 153*41: 153*40=6120, +153=6273. So 6273/257.

36*(516/257)= (36*516)= 18576? 516*30=15480, +516*6=3096 => 18576. So 18576/257.

96*(139/257)= (96*139)= 13344? 139*100=13900 -139*4=556 => 13344. So 13344/257.

Sum numerator: 6273+18576+13344 = 382? Let's compute: 6273+18576=24849, +13344=38193. So cost = 38193/257 ≈ 148.5. Compute 38193/257: 257*148=380? 257*148=257*100=25700, +257*40=10280 => 35980, +257*8=2056 => 38036. Difference 38193-38036=157. So 148 remainder 157. 157/257 ≈ 0.611. So cost ≈ 148.611. Wait earlier we had 148.5. Let's compute precisely: 38193/257. 257*148=380? Let's compute: 257*148: 257*150=38550, subtract 257*2=514 => 38036. Yes. Remainder 38193-38036=157. So 148 + 157/257 = 148 + 0.611 = 148.611. So cost ~148.611.

Thus optimum objective value 148.611... So we need to print that value. Problem statement: "print ONLY the optimal objective value." Could be printed as a number maybe with decimals. Usually they'd want integer? But cost in cents might be fractional. But perhaps they expect to print the integer value? However, the solver will produce floating point. We should print the objective value as integer if it's integer? But it's not integer. So we should print the float maybe with default formatting. But to avoid trailing zeros, we can print the float with maybe as integer if it's close to integer. But better to print the float value as is. Since no specific formatting given, we can print the value with default str. That will output something like "148.611349..." depending on solver. But due to floating point, maybe 148.611349... But we might want to round to nearest integer? Problem statement: "minimum cost in cents." If fractional cents possible, they might want fractional cents. So print float.

Thus code: solver = pywraplp.Solver('solve', pywraplp.Solver.SCIP). Use solver.NumVar. Add constraints.

After solving, if status == pywraplp.Solver.OPTIMAL: print(f'{solver.Objective().Value():.0f}')? That would round to integer. But we want maybe print the float. Let's print the objective value with maybe 6 decimal places? But no formatting requirement.

I'll just print the objective value with default Python printing: print(solver.Objective().Value()). That prints something like 148.611349... Might include many decimals.

Alternatively, we can round to nearest integer? Let's check typical contest expects integer. But cost in cents could be fractional if fractional pounds. They didn't specify rounding. So print the float.

Also need to handle infeasible/unbounded: print "No Best Solution".

Thus code:

from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return
    x1 = solver.NumVar(0.0, solver.infinity(), 'x1')
    x2 = solver.NumVar(0.0, solver.infinity(), 'x2')
    x3 = solver.NumVar(0.0, solver.infinity(), 'x3')
    # constraints
    solver.Add(20*x1 + 30*x2 + 70*x3 >= 110)
    solver.Add(10*x1 + 10*x2 >= 18)
    solver.Add(50*x1 + 30*x2 >= 90)
    solver.Add(6*x1 + 2.5*x2 + 10*x3 >= 14)
    solver.Minimize(41*x1 + 36*x2 + 96*x3)
    status = solver.Solve()
    if status == pywraplp.Solver.OPTIMAL:
        print(solver.Objective().Value())
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

That's it.

We need to ensure we import pywraplp. Also print only objective value.

Thus final answer.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables: pounds of each grain
    x1 = solver.NumVar(0.0, solver.infinity(), 'x1')
    x2 = solver.NumVar(0.0, solver.infinity(), 'x2')
    x3 = solver.NumVar(0.0, solver.infinity(), 'x3')

    # Nutrient constraints
    solver.Add(20 * x1 + 30 * x2 + 70 * x3 >= 110)   # Nutrient A
    solver.Add(10 * x1 + 10 * x2 >= 18)              # Nutrient B
    solver.Add(50 * x1 + 30 * x2 >= 90)              # Nutrient C
    solver.Add(6 * x1 + 2.5 * x2 + 10 * x3 >= 14)    # Nutrient D

    # Objective: minimize cost
    solver.Minimize(41 * x1 + 36 * x2 + 96 * x3)

    status = solver.Solve()
    if status == pywraplp.Solver.OPTIMAL:
        print(solver.Objective().Value())
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```
