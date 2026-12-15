# optibench-327 seed 3 (optibench) group FIXED
gold 9210.0 | CHEAP answer NBS | THINK answer 9209.999999999962

## Problem
A farmer is planning to plant three types of crops: Wheat, Corn, and Soybeans. The farmer needs to decide how many acres to allocate to each crop, as well as how many hours of labor to invest in each crop per acre. For Corn, the expected yield per acre is 700 kg, the price per kg is $0.15, and the labor cost per hour is $12. For Soybeans, the expected yield per acre is 400 kg, the price per kg is $0.25, and the labor cost per hour is $8. The farmer wants to maximize the net profit per acre. The farmer has a total of 100 acres available for planting. The farmer has a total of 500 hours of labor available. The farmer wants to ensure at least 30 acres are dedicated to Wheat. The hours of labor per acre for each crop should be at least 1. For Wheat, the expected yield per acre is 500 kg, the price per kg is $0.20, and the labor cost per hour is $10.

## CHEAP code (no reasoning)
```python
import cvxpy as cp

# Decision variables
x = cp.Variable(nonneg=True)  # acres Wheat
y = cp.Variable(nonneg=True)  # acres Corn
z = cp.Variable(nonneg=True)  # acres Soybeans

lw = cp.Variable(nonneg=True)  # labor hours per acre Wheat
lc = cp.Variable(nonneg=True)  # labor hours per acre Corn
ls = cp.Variable(nonneg=True)  # labor hours per acre Soybeans

# Parameters
yield_w, price_w, labor_w = 500, 0.20, 10
yield_c, price_c, labor_c = 700, 0.15, 12
yield_s, price_s, labor_s = 400, 0.25, 8

# Objective: maximize net profit per acre
profit_per_acre = (
    x * (yield_w * price_w - labor_w * lw) +
    y * (yield_c * price_c - labor_c * lc) +
    z * (yield_s * price_s - labor_s * ls)
)
objective = cp.Maximize(profit_per_acre)

# Constraints
constraints = [
    x + y + z == 100,                      # total acres
    x * lw + y * lc + z * ls <= 500,       # total labor hours
    x >= 30,                               # at least 30 acres Wheat
    lw >= 1, lc >= 1, ls >= 1              # hours per acre at least 1
]

# Problem
prob = cp.Problem(objective, constraints)

# Solve
try:
    prob.solve(solver=cp.SCS, verbose=False)
except Exception:
    print("No Best Solution")
    exit()

# Check feasibility
if prob.status not in ["optimal", "optimal_inaccurate"]:
    print("No Best Solution")
else:
    # Print only the optimal objective value
    print(prob.value)

```

## THINK reasoning (3638 tokens)
We need to write a Python program that sets up a linear programming problem: decision variables: acres for each crop (x_w, x_c, x_s) nonnegative, sum <= 100. hours per acre for each crop: h_w, h_c, h_s >= 1. labor hours per acre times acres <= 500. objective: maximize net profit per acre? Wait: "maximize the net profit per acre." That might mean maximize total profit divided by total acres? But typical would maximize total profit. But statement: "maximize the net profit per acre." Might mean maximize profit per acre of the farm? But we have variable acres, so per acre would be total profit / total acres (which is 100 fixed). Since total acres fixed at 100, maximizing per acre is same as maximizing total profit. So we can maximize total profit.

Profit per acre: yield * price - labor cost per hour * hours per acre. So profit per acre for each crop: 
Wheat: 500*0.20 - 10*h_w = 100 - 10*h_w.
Corn: 700*0.15 - 12*h_c = 105 - 12*h_c.
Soy: 400*0.25 - 8*h_s = 100 - 8*h_s.

Total profit = x_w*(100-10*h_w)+ x_c*(105-12*h_c)+ x_s*(100-8*h_s). All variables nonnegative. Constraints: x_w + x_c + x_s <= 100. x_w >= 30. h_* >=1. Labor constraint: x_w*h_w + x_c*h_c + x_s*h_s <= 500. No other constraints.

Objective is linear in variables. So linear programming. Use OR-Tools pywraplp.

We need to output only optimal objective value. If infeasible/unbounded, print "No Best Solution".

Implementation: Build solver = pywraplp.Solver.CreateSolver('SCIP') or 'GLOP' for linear programming. Use linear constraints.

We need to handle unbounded: In linear programming, unbounded means objective can increase indefinitely. But with constraints on acres and labor, bounded. But still handle.

In OR-Tools, after solving, we can check status. If status is OPTIMAL, print objective value to maybe 6 decimals? Problem says print ONLY the optimal objective value. So just print number. Likely want to print numeric value. Without formatting maybe default print.

Edge: If multiple solutions, same objective. Just print value.

We need to catch infeasible: status == pywraplp.Solver.INFEASIBLE or UNKNOWN. Unbounded: pywraplp.Solver.OPTIMAL? Actually unbounded is status == pywraplp.Solver.UNBOUNDED. So check.

We'll print "No Best Solution" if not OPTIMAL.

Now implement.

Also note: The variable names: x_w, x_c, x_s; h_w, h_c, h_s.

We need to define them as continuous variables (real). Use solver.NumVar(0, solver.infinity(), 'x_w') etc.

Constraints: sum acres <= 100, x_w >= 30. So we set lower bound on x_w: solver.NumVar(30, solver.infinity(), 'x_w'). For others, lower bound 0.

Labor hours per acre h_w >=1 etc: solver.NumVar(1, solver.infinity(), 'h_w').

Labor constraint: x_w*h_w + x_c*h_c + x_s*h_s <= 500.

Objective: solver.Maximize( x_w*(100-10*h_w)+ x_c*(105-12*h_c)+ x_s*(100-8*h_s) ).

We need to build linear expression. Use solver.Sum([ ... ]) but need to multiply variables. Use solver.MulTerm.

We can create terms: solver.Sum([ x_w * (100 - 10*h_w), ...]) but that's not linear? Actually product of variables is not linear. Wait: x_w*(100-10*h_w) is product of variable times variable -> quadratic. So it's not linear. So the objective is not linear. Wait: The expression includes product of acreage variable and labor variable. That is bilinear. So it's not linear. So the problem is a bilinear programming problem. But we could treat h_w as constant? No, hours per acre is decision variable. So objective includes product of x and h. So it's bilinear. But we can transform? Actually we can treat labor per acre as constant? No, it's decision variable. So the objective is not linear. So the problem is a bilinear program, maybe can be linearized? We can define variables p_w = x_w*h_w, etc. But constraints also involve these products: labor constraint uses x_w*h_w. So we can define new variables p_w, p_c, p_s representing total labor hours for each crop. Then we have constraints: p_w + p_c + p_s <= 500. Also p_w = x_w*h_w etc. But we can't linearize that product easily unless we use integer programming or nonlinear programming.

But we can use cvxpy for nonlinear but convex? The objective is bilinear but can be expressed as -10*x_w*h_w etc. That is concave? Actually -10*x_w*h_w is concave? Let's analyze: f(x,w)= -10*x*w. It's bilinear with negative coefficient, so it's concave? The Hessian is zero except cross terms? Actually bilinear term -10xy is neither convex nor concave over entire domain because it's indefinite? But since coefficients negative, the function is concave? Let's consider f(x,y) = -xy. The Hessian matrix is zero? Wait second derivatives: d^2/dx^2 = 0, d^2/dy^2 = 0, cross derivative -1? Actually f(x,y)= -xy. Partial derivatives: f_x = -y, f_y = -x. Second partials: f_xx = 0, f_yy = 0, f_xy = -1. Hessian matrix [[0, -1],[-1, 0]] has eigenvalues ±1. So indefinite. So objective is not convex or concave. So cannot solve with convex optimization.

But we can solve with mixed integer? No, it's continuous bilinear. We could solve with general nonlinear solver? But problem says "whichever fits the problem class: Google OR-Tools (pywraplp with SCIP for linear / mixed-integer models, CP-SAT), cvxpy (convex continuous models, including quadratic and second-order cone constraints) or scipy.optimize." None of these handle general bilinear continuous optimization except maybe SCIP can handle nonlinear? SCIP can handle nonlinear but limited? The pywraplp solver uses SCIP which can handle nonlinear? Not sure. But we could transform by linearizing? Since variables are continuous and domain bounded, we could use bilinear to linear conversion with McCormick envelopes. But that requires bounds on variables. We have bounds: x_w between 30 and 100 (since sum <=100). h_w between 1 and maybe some upper bound. We can bound h_w by labor constraint: x_w*h_w <=500, with x_w>=30, so h_w <=500/30 ~16.67. But also other constraints. So we can bound each h variable by 500/0? But x could be zero, so h could be arbitrarily large? But we can impose h <= 500 as maximum. So we have bounds: h_w, h_c, h_s between 1 and 500. x_w between 30 and 100; x_c, x_s between 0 and 100.

Then we can linearize product p = x*h using McCormick: p >= Lx*h + x*Lh - Lx*Lh; p >= Ux*h + x*Uh - Ux*Uh; p <= Ux*h + x*Lh - Ux*Lh; p <= Lx*h + x*Uh - Lx*Uh. Actually standard McCormick: lower bounds Lx, Ux; Lh, Uh. Then constraints:
p >= Lx*h + x*Lh - Lx*Lh
p >= Ux*h + x*Uh - Ux*Uh
p <= Ux*h + x*Lh - Ux*Lh
p <= Lx*h + x*Uh - Lx*Uh

But these constraints are linear.

Then we can express objective linear in p: objective = 100*x_w -10*p_w + 105*x_c -12*p_c + 100*x_s -8*p_s.

Labor constraint: p_w + p_c + p_s <= 500.

Acres constraint: x_w + x_c + x_s <= 100.

Also lower bound on x_w >= 30.

Thus linear program with additional variables p_w, p_c, p_s. This yields a linear relaxation of the bilinear problem. The McCormick linearization gives convex hull of bilinear term on bounded box? Actually McCormick gives convex hull of bilinear term for continuous variables. So the linear program will produce correct optimum? For maximizing a linear function of p, the relaxation may be exact because the objective uses p linearly. However, the bilinear term appears only in objective and labor constraint. But we replaced them with linear variables p and constraints. The solution might be fractional in p relative to x,h? But p must satisfy McCormick inequalities, which represent convex hull of the bilinear term over bounds. Since objective is linear, maximizing over convex hull yields extreme points that satisfy p = x*h? Actually the convex hull of bilinear terms over box is exactly the set of (x,h,p) satisfying McCormick inequalities. So any point in the hull can be achieved by some combination of x,h. But is it guaranteed that the optimum will correspond to actual product? For maximizing linear function of p, the optimum will be at a vertex of the polyhedron defined by McCormick constraints. At a vertex, p will equal x*h? Not necessarily; but because the objective is linear, the optimum will be at an extreme point of the feasible set. The extreme points of McCormick constraints correspond to p = x*h at extreme values of x,h? Actually the convex hull representation ensures that for any (x,h) within bounds, the p can be any value between lower and upper bounds consistent with linearization. But extreme points of the polyhedron are at boundaries where p equals either lower or upper bound. But does that guarantee p equals x*h? For maximizing a linear objective with p in objective, the optimum will push p to extreme of allowed range. But that extreme might not equal product. But we can then compute actual objective with product? But the linear program may overestimate? However, the convex hull ensures that the linear relaxation is exact for maximizing linear function? Wait, for bilinear function f(x,h) = -10 x h, we want maximize 100x -10 xh + ... This is not linear. The convex hull of bilinear term is not enough to capture product exactly because objective is not linear in product? Actually we replaced product by p. But we also have p in objective linearly. So we are maximizing linear function of p and x. So the linear relaxation is exact because we are using convex hull? Let's consider maximizing -10x*h subject to bounds. The convex hull of the set {(x,h,p) : p = x*h} is the set of all (x,h,p) satisfying McCormick constraints. The linear objective -10 p + 100 x is linear in p and x. The maximum of this linear function over the convex hull is same as maximum over original set? In general, for a bilinear function f(x,h) that is linear in p, the maximum over the convex hull equals maximum over the original set? Actually the convex hull is the smallest convex set containing the original set. The maximum of a linear function over a convex hull is equal to the maximum over the original set, because the extreme points of the convex hull are within the original set? Wait, the convex hull's extreme points are a subset of the convex hull of the original set but may include points not in the original set? But the convex hull is the convex combination of points in the original set, so extreme points of the convex hull are among the original set? Actually extreme points of convex hull of a set S are a subset of closure of S. For a finite set, convex hull extreme points are in S. For continuous S, the extreme points may not be in S. But for bilinear, the extreme points of the convex hull of graph may be at corners where x and h are at bounds. In such case, p = x*h. So optimum will be at corners of x,h bounds. So the linear relaxation may be exact. But it's a known technique: McCormick linearization is exact for bilinear objective with constraints if objective is linear in p and we are maximizing? I think it's exact for linear objective over the convex hull. So we can solve linear program.

Thus we can implement linear program with p variables and McCormick constraints.

Let's compute bounds: x_w: [30,100]. x_c: [0,100]. x_s: [0,100]. h_w: [1,500] maybe bound by labor: h_w <= 500/x_w? But we can use 500 as upper bound. h_c: [1,500]. h_s: [1,500].

Upper bound for h is 500 because if x=0, h could be arbitrarily large but we restrict to 500. That is safe.

Thus we can compute McCormick constraints with these bounds.

Implement:

Lx_w = 30; Ux_w=100
Lh_w=1; Uh_w=500

Define p_w variable.

Constraints:
p_w >= Lx_w*h_w + x_w*Lh_w - Lx_w*Lh_w
p_w >= Ux_w*h_w + x_w*Uh_w - Ux_w*Uh_w
p_w <= Ux_w*h_w + x_w*Lh_w - Ux_w*Lh_w
p_w <= Lx_w*h_w + x_w*Uh_w - Lx_w*Uh_w

Similarly for p_c and p_s.

Add labor constraint: p_w + p_c + p_s <= 500.

Add acres constraint: x_w + x_c + x_s <= 100.

Add x_w >= 30.

Now objective: maximize 100*x_w -10*p_w + 105*x_c -12*p_c + 100*x_s -8*p_s.

Solve.

If status is OPTIMAL, print objective value. Use solver.Objective().Value().

Let's code.

Potential issue: we used bounds 500 for h. But we also have labor constraint. That ensures p <=500. But h can be high but p limited by labor. But we still need to bound h to make McCormick bounds finite. 500 is fine.

Now implement with pywraplp.

Edge: We need to import from ortools.linear_solver import pywraplp.

Let's produce code.

Also we need to handle infeasible/unbounded: if status != OPTIMAL, print "No Best Solution".

Return only objective value.

Let's test conceptually: maybe solution will allocate maximum acres to corn because higher profit per acre? Let's compute profit per acre for each crop given minimal labor 1 hour: wheat: 100-10*1=90; corn: 105-12*1=93; soy: 100-8*1=92. So corn best. But labor per acre must be at least 1, and labor constraint 500 hours. If allocate all 100 acres to corn with 1 hour per acre, labor used 100 hours, leaving 400 hours. But we could increase hours per acre to increase profit? Wait profit per acre decreases with more labor because labor cost per hour is positive. So we want minimal labor per acre to maximize profit. So each crop will use exactly 1 hour per acre. Then labor used: x_w + x_c + x_s <= 500. Since acres <=100, labor <=100 if each uses 1 hour. So labor constraint not binding. So we can allocate all 100 acres to corn except at least 30 to wheat. So allocate 30 wheat, 70 corn. Profit: wheat: 30*(90)=2700; corn: 70*93=6510; soy: 0. Total 9210. That is maximum. But we could allocate some soy: soy profit 92 per acre. But corn 93 > soy, so allocate as much corn as possible. So solution: x_w=30, x_c=70, x_s=0, h_w=h_c=h_s=1. p_w=30, p_c=70, p_s=0. So objective 9210. That is optimum. So linear program should produce that.

Now produce code.

Edge: If solver uses double, objective may be 9210.0. We'll print 9210.0 or 9210? The problem says print only objective value. So print 9210.0.

Let's implement.

We'll use solver = pywraplp.Solver.CreateSolver('SCIP').

We need to set solver.SetNumThreads maybe? Not necessary.

Now code.

## THINK code
```python
#!/usr/bin/env python3
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    INF = solver.infinity()

    # Bounds
    Lx_w, Ux_w = 30.0, 100.0
    Lx_c, Ux_c = 0.0, 100.0
    Lx_s, Ux_s = 0.0, 100.0

    Lh, Uh = 1.0, 500.0   # common bounds for all labor hours per acre

    # Decision variables
    x_w = solver.NumVar(Lx_w, Ux_w, 'x_w')
    x_c = solver.NumVar(Lx_c, Ux_c, 'x_c')
    x_s = solver.NumVar(Lx_s, Ux_s, 'x_s')

    h_w = solver.NumVar(Lh, Uh, 'h_w')
    h_c = solver.NumVar(Lh, Uh, 'h_c')
    h_s = solver.NumVar(Lh, Uh, 'h_s')

    p_w = solver.NumVar(0.0, INF, 'p_w')  # product x_w * h_w
    p_c = solver.NumVar(0.0, INF, 'p_c')
    p_s = solver.NumVar(0.0, INF, 'p_s')

    # McCormick constraints for p = x * h
    def add_mccormick(x, h, p, Lx, Ux):
        solver.Add(p >= Lx * h + x * Lh - Lx * Lh)
        solver.Add(p >= Ux * h + x * Uh - Ux * Uh)
        solver.Add(p <= Ux * h + x * Lh - Ux * Lh)
        solver.Add(p <= Lx * h + x * Uh - Lx * Uh)

    add_mccormick(x_w, h_w, p_w, Lx_w, Ux_w)
    add_mccormick(x_c, h_c, p_c, Lx_c, Ux_c)
    add_mccormick(x_s, h_s, p_s, Lx_s, Ux_s)

    # Constraints
    solver.Add(x_w + x_c + x_s <= 100.0)
    solver.Add(p_w + p_c + p_s <= 500.0)

    # Objective: maximize total profit
    profit = (100.0 * x_w - 10.0 * p_w
              + 105.0 * x_c - 12.0 * p_c
              + 100.0 * x_s - 8.0 * p_s)
    solver.Maximize(profit)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(solver.Objective().Value())
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```
