# optibench-255 seed 3 (optibench) group FIXED
gold 395000.0 | CHEAP answer 1220.0 | THINK answer 395000.0

## Problem
A logistics company is managing the distribution of three types of goods: GoodsX, GoodsY, and GoodsZ. The company needs to determine the number of trucks allocated to each type of goods and the number of trips per truck for each type of goods will make in the upcoming month. For ease of management, the number of trips per truck is the same for all trucks of the same type of goods. Additionally, the company wants to invest in fuel-efficient upgrades of trucks for each type of goods, which will reduce fuel costs per trip. The initial fuel cost per trip, revenue generated per trip, and the effect of fuel efficiency investment for each type of goods are given in the following Table.

| Goods | Initial Fuel Cost per Trip | Revenue per Trip | Fuel Efficiency Investment Effect |
|-------|---------------------------|------------------|----------------------------------|
| GoodsX | $200                      | $500             | $10 reduction per $10,000 invested |
| GoodsY | $250                      | $600             | $10 reduction per $10,000 invested |
| GoodsZ | $300                      | $700             | $10 reduction per $10,000 invested |

The company has a total of 50 trucks available for the month. The total investment in fuel efficiency upgrades cannot exceed $60,000. Due to operational constraints, each truck can make no more than 20 trips in the month. The company must ensure that at least 10 trucks are allocated to GoodsX and 15 trucks to GoodsY. The company aims to maximize the total profit from all goods.

## CHEAP code (no reasoning)
```python
#!/usr/bin/env python3
import sys
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables
    tX = solver.IntVar(0, 50, 'tX')
    tY = solver.IntVar(0, 50, 'tY')
    tZ = solver.IntVar(0, 50, 'tZ')

    tripsX = solver.IntVar(0, 20, 'tripsX')
    tripsY = solver.IntVar(0, 20, 'tripsY')
    tripsZ = solver.IntVar(0, 20, 'tripsZ')

    invX = solver.NumVar(0.0, 60000.0, 'invX')
    invY = solver.NumVar(0.0, 60000.0, 'invY')
    invZ = solver.NumVar(0.0, 60000.0, 'invZ')

    # Constraints
    solver.Add(tX + tY + tZ == 50)
    solver.Add(tX >= 10)
    solver.Add(tY >= 15)
    solver.Add(invX + invY + invZ <= 60000)

    # Profit components
    revX, initX = 500, 200
    revY, initY = 600, 250
    revZ, initZ = 700, 300
    # Reduction factor per $10k invested
    factor = 10.0 / 10000.0

    # Objective: maximize total profit
    profitX = solver.Sum([tX, tripsX, revX - initX + factor * invX])
    profitY = solver.Sum([tY, tripsY, revY - initY + factor * invY])
    profitZ = solver.Sum([tZ, tripsZ, revZ - initZ + factor * invZ])

    solver.Maximize(profitX + profitY + profitZ)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(solver.Objective().Value()))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## THINK reasoning (6768 tokens)
We need to formulate optimization problem. Variables: number of trucks allocated to each goods type: tX, tY, tZ integers (>=0). Number of trips per truck for each goods type: rX, rY, rZ, continuous? but likely integer trips per truck, but could be real. Each truck <=20 trips, so rX <=20, rY <=20, rZ <=20. Total trucks <=50. Investment per goods type: iX, iY, iZ, continuous >=0, sum <=60000. Fuel cost per trip after investment: fuelX = 200 - (iX/10000)*10? Actually effect: $10 reduction per $10,000 invested. So each $10,000 reduces fuel cost by $10. So fuelX = 200 - 0.001 * iX? Let's compute: iX invested, fuel reduction = (iX/10000)*10 = iX/1000. So fuelX = 200 - iX/1000. Similarly for Y: 250 - iY/1000. Z: 300 - iZ/1000. But fuel cost can't be negative; maybe lower bound 0. But we can add constraint fuelX >=0 etc. Also, cannot invest more than 10,000? Not given. But maybe we can invest unlimited, but cost per trip reduces accordingly. But fuel cost cannot be negative; we can add lower bound.

Profit per trip: revenue - fuel cost. So profit per trip for each goods: pX = 500 - (200 - iX/1000) = 300 + iX/1000. Similarly, pY = 600 - (250 - iY/1000) = 350 + iY/1000. pZ = 700 - (300 - iZ/1000) = 400 + iZ/1000.

Total profit: sum over goods of t_g * r_g * p_g.

We need to maximize profit.

Constraints:

tX + tY + tZ <= 50

tX >=10, tY >=15, tZ >=0 integer.

rX, rY, rZ <=20 (maybe integer but we can treat continuous).

tX, tY, tZ integer, rX,rY,rZ continuous.

iX,iY,iZ >=0, sum <=60000.

Also, we might need to ensure that fuel cost per trip non-negative: 200 - iX/1000 >=0 => iX <=200000. But investment <=60000 so okay.

We might also want to bound rX,rY,rZ >=0.

We should consider that profit per trip increases with investment linearly, so investing all money into goods with highest marginal profit per trip might be beneficial. Profit per trip increase per dollar invested: For each $10,000, profit per trip increases by $10. So per dollar, increase 0.001. So equal for all goods. So we want to invest all $60k into any goods; but maybe allocate to goods with more trips? Because profit per trip increase is same, but total trips depend on t and r. Since t and r are independent, we can invest all into goods with highest number of trips. But we need to consider constraints: each truck <=20 trips. So maximum trips per goods type: t_g * 20. So total trips per goods type.

Profit = sum t_g * r_g * (base_profit_per_trip + i_g/1000). The base profit per trip: 300, 350, 400.

Investment increases profit per trip by i_g/1000. So total profit increase from investment is sum t_g * r_g * (i_g/1000). Since we have constraint sum i_g <=60000, we maximize sum t_g * r_g * i_g/1000. This is a linear objective: maximize sum t_g * r_g * i_g. Since i_g are continuous and t_g,r_g are decision variables, this is a bilinear term. Problem is nonlinear.

But we can linearize by noting that t_g and r_g are integer and continuous but small. We can treat product t_g * r_g as a new variable s_g = t_g * r_g. Since t_g integer, r_g continuous <=20, we can express s_g <=20 * t_g and s_g >=0. But r_g is also variable; we can express r_g as s_g / t_g but that's fractional. But we can use product linearization using binary expansion? But maybe we can treat r_g as integer as well. Then s_g is integer product. But product of two integer variables is still nonlinear. So we need a more advanced approach: maybe we can use CP-SAT with non-linear? CP-SAT can handle linear constraints only; product is not allowed. But we can use a Mixed Integer Quadratic Programming (MIQP) solver? The problem is linear objective but with bilinear product of continuous and integer variables; not linear. But we can treat r_g as integer and t_g integer, product can be linearized using big-M and binary variables.

Alternatively, we can treat r_g as integer 0..20, and t_g integer 0..50. Then product s_g = t_g * r_g is integer 0..1000. We can linearize using standard technique: for each g, for each possible r value, we create binary variable y_g_r indicating r_g = r. Then s_g = sum r * t_g * y_g_r? Wait t_g is variable. We can linearize product of t and r by using binary representation: r_g is integer variable with domain 0..20. Then we can write s_g = t_g * r_g as t_g times r_g. We can linearize using product of integer with integer by using decomposition: r_g = sum_{k=0}^{19} k * y_g_k where y_g_k binary. Then s_g = t_g * sum k*y_g_k = sum k * t_g * y_g_k. Then product t_g * y_g_k is product of integer and binary, which can be linearized: let z_g_k = t_g * y_g_k. Constraints: z_g_k <= M * y_g_k, z_g_k <= t_g, z_g_k >= t_g - (1 - y_g_k)*M, z_g_k >= 0. Where M is upper bound on t_g (50). So we can linearize.

But this becomes many binary variables: for each goods type 3, r possible 21 values => 63 binaries. Might be okay.

Alternatively, we can treat r_g as integer and t_g as integer but product appears only in objective and in investment profit term. We could treat total trips per goods type as variable T_g = t_g * r_g. Then constraints: T_g <=20 * t_g. Also T_g <=20 * (50 - t_other?) Not necessary. But we also need lower bound: T_g >=0. But we also need to ensure that T_g is integer but not necessarily equal to t_g * r_g? Actually T_g <=20*t_g ensures at most 20 trips per truck. But we also need T_g >=0. But can T_g be less than 20*t_g? Yes, if r_g less than 20. So we need to decide r_g. But we don't need r_g separately, we can directly decide T_g (total trips for that goods). Then we can treat r_g as variable but not necessary. We need to maximize profit: sum T_g * (base_profit + i_g/1000). Investment effect depends on i_g. So objective: maximize sum (T_g * base_profit_g) + sum (T_g * i_g/1000). Investment constraint: sum i_g <=60000. Now we have product T_g * i_g/1000. That's still bilinear. But we can linearize T_g * i_g using similar technique: T_g is integer up to 20*50=1000. i_g continuous. product of integer and continuous: can linearize with piecewise? Not straightforward.

Maybe we can treat i_g as integer multiples of $10,000? Since effect is per $10,000. We could discretize i_g in steps of 10,000, but we have only 60k budget, so 0,10k,...,60k => 7 possibilities. That would make i_g integer variable with domain 0..60. Then product T_g * i_g is integer * integer, can linearize with binary as before. But we can also treat i_g as integer variable in $10,000 units. Then the profit per trip increase per unit is $10. So profit per trip = base + 10 * i_g. So objective: sum T_g * base + sum T_g * 10 * i_g. So product T_g * i_g appears again.

But we can treat T_g * i_g as variable S_g. Use linearization: S_g <= M * i_g? Actually T_g <=1000, i_g <=6. So product <=6000. Use big-M with binary variables for each possible T_g? Not good.

Alternative approach: treat all variables continuous and solve as linear programming with linearization? Actually we can treat t_g and r_g continuous. Then product t_g * r_g is bilinear but we can maybe apply transformation: since objective is linear in each product, we can treat product as variable and linearize using McCormick envelopes. Since both variables are bounded (t_g in [0,50], r_g in [0,20]), we can linearize product using McCormick constraints. Similarly for product T_g * i_g. So we can use a linear programming solver with linearization. But we have integer t_g? Not required maybe; we can treat t_g continuous as number of trucks; but trucks must be integer. But maybe we can relax integer requirement; but problem demands integer trucks. So we need integer variables.

Thus we have Mixed Integer Linear Program with bilinear terms. We can linearize each bilinear term with McCormick. For product t_g * r_g, t_g integer 0..50, r_g continuous 0..20. Use McCormick: let s_g = t_g * r_g. Then constraints:

s_g >= L_t * r_g + t_g * L_r - L_t * L_r
s_g >= U_t * r_g + t_g * U_r - U_t * U_r
s_g <= U_t * r_g + t_g * L_r - U_t * L_r
s_g <= L_t * r_g + t_g * U_r - L_t * U_r

where L_t=0, U_t=50, L_r=0, U_r=20. So:

s_g >= 0 * r_g + t_g * 0 - 0 =0
s_g >= 50 * r_g + t_g * 20 - 1000
s_g <= 50 * r_g + t_g * 0 - 0
s_g <= 0 * r_g + t_g * 20 - 0

Simplify:

s_g >= 0
s_g >= 50 r_g + 20 t_g - 1000
s_g <= 50 r_g
s_g <= 20 t_g

Also s_g >= 0 already implied. These constraints ensure s_g is product of t_g and r_g within bounds. But we also need s_g <=20*t_g ensures product <=20*t_g. But we also need s_g <=50*r_g ensures product <=50*r_g. The lower bound ensures s_g >= 50 r_g + 20 t_g - 1000. For small values, this might be negative, but s_g>=0 anyway. So we need also s_g <=? We also need s_g <=? Already have. So product linearization works.

Similarly for product T_g * i_g: Let u_g = T_g * i_g. T_g = s_g. i_g continuous 0..60? Actually i_g in $10k units, but we treat continuous in units of $10,000? Let's keep i_g continuous in $10,000 units. So i_g <=6. So bounds: T_g in [0,1000], i_g in [0,6]. Then McCormick:

u_g >= 0 + 0 - 0 =0
u_g >= 1000 * i_g + 0 * T_g - 6000? Wait U_T=1000, U_i=6, L_T=0, L_i=0.

Constraints:

u_g >= L_T * i_g + T_g * L_i - L_T * L_i = 0
u_g >= U_T * i_g + T_g * U_i - U_T * U_i = 1000 * i_g + 6 * T_g - 6000
u_g <= U_T * i_g + T_g * L_i - U_T * L_i = 1000 * i_g
u_g <= L_T * i_g + T_g * U_i - L_T * U_i = 6 * T_g

So u_g <= 1000 * i_g
u_g <= 6 * T_g

Also u_g >= 1000 * i_g + 6 * T_g - 6000. This ensures product.

Objective: maximize sum base_profit_g * T_g + 10 * u_g (since profit per trip increase is 10 per unit invested). Wait profit per trip increase per $10k unit = $10. So total profit increase from investment: 10 * u_g. Because u_g = T_g * i_g where i_g is number of $10k units invested. So objective: maximize sum base_profit_g * T_g + 10 * u_g.

Now we need constraints:

tX + tY + tZ <= 50
tX >=10, tY >=15
tX, tY, tZ integer
rX, rY, rZ continuous in [0,20]
iX,iY,iZ continuous in [0,6]
sX,sY,sZ continuous >=0
uX,uY,uZ continuous >=0

Additionally, we need to link s_g to t_g,r_g: we already have linearization constraints above.

Also, T_g = s_g.

Also, each truck can make no more than 20 trips: s_g <=20 * t_g ensures that.

Also, total investment constraint: 10000 * (iX + iY + iZ) <= 60000? Wait i_g is in $10k units, so investment amount = 10000 * i_g. Sum <=60000 => iX + iY + iZ <=6. So constraint: iX + iY + iZ <=6.

Now objective: maximize sum base_profit_g * s_g + 10 * u_g.

But we also need to ensure that profit per trip cannot be negative? Not needed.

Now we have linear constraints with product linearization using McCormick. But we still have product T_g * i_g linearized with McCormick. So the model is Mixed Integer Linear Program.

We can solve with OR-Tools CP-SAT? CP-SAT cannot handle linear constraints with multiplication, but we used McCormick to linearize. CP-SAT can handle linear constraints, but we also have integer variables. So we can use OR-Tools CP-SAT with linear constraints. But CP-SAT uses integer arithmetic only; but we can use integer variables for t_g, s_g, u_g, i_g? i_g is continuous but we can discretize to integer units of $10k. So i_g integer 0..6. Then u_g integer? u_g = T_g * i_g, but T_g integer up to 1000. So u_g integer up to 6000. So all variables integer. Great! Then we can use CP-SAT.

But we need linear constraints for product s_g = t_g * r_g with r_g continuous? We can also discretize r_g to integer 0..20. Then we can eliminate r_g variable and use s_g <= 20 * t_g and s_g >=0. But we also need lower bound s_g >= t_g * r_g? Actually if r_g integer 0..20, then s_g = t_g * r_g is product of two integers. We can linearize product using binary variables: but CP-SAT can handle linear constraints only. But we can linearize product with big-M and binary variables. That may be heavy but manageable.

Alternatively, we can treat r_g as integer but we can use product linearization with binary variables: For each goods g, we can express r_g as binary representation: r_g = sum_{k=0}^{19} k * y_g_k, with y binary. Then s_g = t_g * r_g = t_g * sum k*y_g_k = sum k * t_g * y_g_k. Then product t_g * y_g_k is product of integer and binary: we can linearize by introducing z_g_k variables with constraints: z_g_k <= M * y_g_k, z_g_k <= t_g, z_g_k >= t_g - (1 - y_g_k)*M, z_g_k >= 0. M = 50. Then s_g = sum k * z_g_k.

This will add many binary variables. But we can also linearize product directly using CP-SAT's built-in linear constraints for product of integer and binary: we can use "AddMultiplicationEquality" for product of two integer variables? CP-SAT has AddMultiplicationEquality? Actually CP-SAT supports multiplication of two integer variables but only if one is a variable and the other is a constant? Wait CP-SAT supports linear constraints only, but there is a "AddMultiplicationEquality" that adds linear constraints to enforce product equality (works with integer variables). It uses binary decomposition. So we can use that to linearize product of two integer variables. So we can use cp_model.AddMultiplicationEquality(s_g, t_g, r_g). That will linearize product automatically. Good. Then we don't need to manually create binary variables. So we can use CP-SAT with integer variables for all.

Thus we can formulate CP-SAT model:

Variables:

tX, tY, tZ int >=0
rX, rY, rZ int in [0,20]
iX,iY,iZ int in [0,6]
sX,sY,sZ int >=0
uX,uY,uZ int >=0

Constraints:

tX + tY + tZ <= 50
tX >=10
tY >=15
iX + iY + iZ <=6

s_g = t_g * r_g (use AddMultiplicationEquality)
u_g = s_g * i_g (use AddMultiplicationEquality)

Objective: maximize sum base_profit_g * s_g + 10 * u_g

where base_profit: 300, 350, 400.

Now all variables integer, constraints linearized automatically.

We must ensure s_g <=20 * t_g? Not needed because product ensures s_g = t_g * r_g and r_g <=20 ensures that. But we need to enforce r_g <=20. So we set r_g <=20.

Also, t_g <=50 ensures s_g <=50*20=1000. Good.

Now we need to add constraints that s_g >=0, u_g >=0 automatically by variable bounds.

Now we can solve with cp-sat.

Edge case: The objective may be unbounded? But variables bounded: t <=50, r <=20, i <=6. So bounded.

Now we need to print only optimal objective value. If infeasible, print "No Best Solution". Let's test feasibility: tX >=10, tY >=15, tZ >=0, sum <=50 => tZ <=25. So feasible. Investment <=6 units, okay. So solution exists.

Now we need to compute optimum.

Let's approximate: Since profit per trip increase per $10k unit is same for all goods, we want to invest in goods with highest total trips. That is maximize sum s_g * i_g. Since i_g sum <=6, we want to allocate all investment to goods with highest s_g. So we need to maximize sum base_profit_g * s_g + 10 * sum s_g * i_g.

Since i_g only multiplies s_g, we can think of effective profit per trip after investment: base + 10 * i_g. So we want to allocate investment to goods with highest base profit per trip? Actually base profit per trip: X=300, Y=350, Z=400. So base profit of Z highest. So we want to allocate investment to Z to increase profit per trip. But we also need to consider trucks and trips. But s_g can be increased by increasing t_g and r_g. However, increasing tZ increases sZ and also uses trucks, reducing ability to allocate to X and Y. But we have constraints tX>=10, tY>=15. So we can allocate remaining trucks to Z up to 25. Each truck can make up to 20 trips. So maximum sZ = 20 * tZ. So we can choose tZ between 0 and 25. Since base profit of Z is highest, we want to maximize sZ. So we set tZ=25. Then sZ = 20*25=500. Then sX = tX * rX. We can choose rX up to 20. tX min 10. To maximize profit, we might set tX=10, rX=20 => sX=200. Similarly, tY min 15, rY=20 => sY=300. So total s sum=200+300+500=1000. That uses all 50 trucks. Good.

Now we can invest all 6 units into Z to maximize profit. So iZ=6, iX=0,iY=0. Then uZ = sZ * iZ = 500 * 6 = 3000. uX=uY=0.

Profit = base: 300*200 + 350*300 + 400*500 = 300*200=60000, 350*300=105000, 400*500=200000 => total base=365000. Investment profit: 10*uZ = 10*3000 = 30000. So total profit=395000. Is this optimal? Let's check if maybe we could allocate some investment to X or Y to increase profit more. But base profit per trip lower. But maybe we could allocate some investment to X or Y while reducing some trips of Z? But investment per $10k gives $10 per trip. So if we invest 1 unit into X, we get 10 * sX increase. sX <=200. So each unit invested in X yields 2000 profit increase. Investment in Z yields 10 * sZ = 10 * 500 = 5000 per unit. So Z gives more profit per unit. So invest all in Z is best.

Now is there any benefit to increasing rX or rY beyond 20? No, limited.

Thus optimum likely as above.

But we must check if any constraints missing: s_g = t_g * r_g ensures product, but we didn't enforce r_g <=20? We did. Good.

Now we need to implement CP-SAT.

Implementation details:

from ortools.sat.python import cp_model

model = cp_model.CpModel()

Define variables:

tX = model.NewIntVar(0, 50, 'tX')
tY = model.NewIntVar(0, 50, 'tY')
tZ = model.NewIntVar(0, 50, 'tZ')
rX = model.NewIntVar(0, 20, 'rX')
rY = model.NewIntVar(0, 20, 'rY')
rZ = model.NewIntVar(0, 20, 'rZ')
iX = model.NewIntVar(0, 6, 'iX')
iY = model.NewIntVar(0, 6, 'iY')
iZ = model.NewIntVar(0, 6, 'iZ')
sX = model.NewIntVar(0, 1000, 'sX')
sY = model.NewIntVar(0, 1000, 'sY')
sZ = model.NewIntVar(0, 1000, 'sZ')
uX = model.NewIntVar(0, 6000, 'uX')
uY = model.NewIntVar(0, 6000, 'uY')
uZ = model.NewIntVar(0, 6000, 'uZ')

Add constraints:

model.Add(tX + tY + tZ <= 50)
model.Add(tX >= 10)
model.Add(tY >= 15)
model.Add(iX + iY + iZ <= 6)

model.AddMultiplicationEquality(sX, [tX, rX])? Actually cp_model.AddMultiplicationEquality(sX, tX, rX). Similarly for others.

model.AddMultiplicationEquality(uX, sX, iX). Similarly for Y,Z.

Objective: maximize sum of base_profit * s_g + 10 * u_g.

Define base profits: baseX=300, baseY=350, baseZ=400.

Use model.Maximize(baseX * sX + baseY * sY + baseZ * sZ + 10 * (uX + uY + uZ))

Now solve.

Set solver = cp_model.CpSolver()
solver.parameters.max_time_in_seconds = 60? not needed.

result = solver.Solve(model)

If result == cp_model.OPTIMAL or cp_model.FEASIBLE? We want optimal objective. If solver.StatusName() etc. If not optimal, print "No Best Solution".

We need to print only objective value as integer? Because all variables integer, objective integer. So print int(solver.ObjectiveValue()). But cp_model uses objective value as float maybe. Use int(solver.ObjectiveValue()).

But we must confirm that objective value is integer: baseX*sX etc all integer. So objective integer.

Thus final program prints only integer.

But check if solver finds optimum: should be 395000. Let's test quickly mentally: tX=10, rX=20 => sX=200; tY=15,rY=20 => sY=300; tZ=25,rZ=20 => sZ=500. iZ=6 => uZ=500*6=3000. So objective: 300*200+350*300+400*500+10*3000 = 60000+105000+200000+30000=395000. Good.

But we need to check if any alternative yields higher objective: Suppose we reduce sZ by some amount to invest in X or Y. But investment per unit is same 10 per trip. So if we invest in X, each unit yields 10*200=2000, while in Z yields 10*500=5000. So invest all in Z. So optimum as above.

But maybe we could increase rZ beyond 20? Not allowed.

Thus optimum is 395000.

Edge: maybe we could allocate fewer trucks to Z to allocate more to X or Y to increase sX or sY? But base profit of X and Y lower; but if we invest in them, we get same per trip benefit. So we prefer Z.

Thus optimum is 395000.

But we also need to consider tZ <= 25 due to total trucks. So tZ=25 yields sZ=500. So optimum as above.

Thus program prints 395000.

Let's produce code accordingly.

But we must ensure that cp_model.AddMultiplicationEquality expects two arguments? Actually cp_model.AddMultiplicationEquality(var, var1, var2). So call model.AddMultiplicationEquality(sX, tX, rX). Yes.

Also for uX: model.AddMultiplicationEquality(uX, sX, iX).

Now we need to import cp_model from ortools.sat.python.

Also we need to check if cp_model has objective variable; use solver.ObjectiveValue().

We also need to handle infeasibility: if result == cp_model.INFEASIBLE or cp_model.MODEL_INVALID: print "No Best Solution".

But cp_model returns cp_model.OPTIMAL or cp_model.FEASIBLE. For optimum we can accept either. But we need to print only optimal objective value. If solver can't find optimum due to time limit? We'll set solver.parameters.max_time_in_seconds = 30 maybe. But we can just not set.

Now produce final program:

```python
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Truck counts
    tX = model.NewIntVar(0, 50, 'tX')
    tY = model.NewIntVar(0, 50, 'tY')
    tZ = model.NewIntVar(0, 50, 'tZ')
    # Trips per truck
    rX = model.NewIntVar(0, 20, 'rX')
    rY = model.NewIntVar(0, 20, 'rY')
    rZ = model.NewIntVar(0, 20, 'rZ')
    # Investment units ($10k)
    iX = model.NewIntVar(0, 6, 'iX')
    iY = model.NewIntVar(0, 6, 'iY')
    iZ = model.NewIntVar(0, 6, 'iZ')
    # Total trips per goods
    sX = model.NewIntVar(0, 1000, 'sX')
    sY = model.NewIntVar(0, 1000, 'sY')
    sZ = model.NewIntVar(0, 1000, 'sZ')
    # Product of trips and investment
    uX = model.NewIntVar(0, 6000, 'uX')
    uY = model.NewIntVar(0, 6000, 'uY')
    uZ = model.NewIntVar(0, 6000, 'uZ')

    # Constraints
    model.Add(tX + tY + tZ <= 50)
    model.Add(tX >= 10)
    model.Add(tY >= 15)
    model.Add(iX + iY + iZ <= 6)

    model.AddMultiplicationEquality(sX, tX, rX)
    model.AddMultiplicationEquality(sY, tY, rY)
    model.AddMultiplicationEquality(sZ, tZ, rZ)

    model.AddMultiplicationEquality(uX, sX, iX)
    model.AddMultiplicationEquality(uY, sY, iY)
    model.AddMultiplicationEquality(uZ, sZ, iZ)

    # Objective
    baseX = 300
    baseY = 350
    baseZ = 400
    model.Maximize(baseX * sX + baseY * sY + baseZ * sZ + 10 * (uX + uY + uZ))

    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(int(solver.ObjectiveValue()))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()
```

We need to ensure we import cp_model. That should work.

But we should test if cp_model.AddMultiplicationEquality expects var, var1, var2. Yes.

Also, we should set solver parameters maybe to allow optimum. But default is fine.

Edge: cp_model may treat objective value as float; but we cast to int.

Now produce final answer.

## THINK code
```python
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Truck numbers
    tX = model.NewIntVar(0, 50, 'tX')
    tY = model.NewIntVar(0, 50, 'tY')
    tZ = model.NewIntVar(0, 50, 'tZ')

    # Trips per truck (integer, 0‑20)
    rX = model.NewIntVar(0, 20, 'rX')
    rY = model.NewIntVar(0, 20, 'rY')
    rZ = model.NewIntVar(0, 20, 'rZ')

    # Investment in $10 k units (0‑6)
    iX = model.NewIntVar(0, 6, 'iX')
    iY = model.NewIntVar(0, 6, 'iY')
    iZ = model.NewIntVar(0, 6, 'iZ')

    # Total trips for each goods type
    sX = model.NewIntVar(0, 1000, 'sX')
    sY = model.NewIntVar(0, 1000, 'sY')
    sZ = model.NewIntVar(0, 1000, 'sZ')

    # Product of trips and investment
    uX = model.NewIntVar(0, 6000, 'uX')
    uY = model.NewIntVar(0, 6000, 'uY')
    uZ = model.NewIntVar(0, 6000, 'uZ')

    # Truck and investment constraints
    model.Add(tX + tY + tZ <= 50)
    model.Add(tX >= 10)
    model.Add(tY >= 15)
    model.Add(iX + iY + iZ <= 6)

    # Linearisation of products
    model.AddMultiplicationEquality(sX, tX, rX)
    model.AddMultiplicationEquality(sY, tY, rY)
    model.AddMultiplicationEquality(sZ, tZ, rZ)

    model.AddMultiplicationEquality(uX, sX, iX)
    model.AddMultiplicationEquality(uY, sY, iY)
    model.AddMultiplicationEquality(uZ, sZ, iZ)

    # Objective: maximize profit
    baseX, baseY, baseZ = 300, 350, 400
    model.Maximize(baseX * sX + baseY * sY + baseZ * sZ + 10 * (uX + uY + uZ))

    # Solve
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(int(solver.ObjectiveValue()))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```
