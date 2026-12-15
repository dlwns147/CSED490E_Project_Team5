# optibench-309 seed 1 (optibench) group NOT_FIXED_same_wrong
gold 5900.0 | CHEAP answer 4000.0 | THINK answer 4000.0

## Problem
Glueco produces three types of glue on two different production lines. Each line can be utilized by up to seven workers at a time. Workers are paid $500 per week on production line 1, and $900 per week on production line 2. A week of production costs $1,000 to set up production line 1 and $2,000 to set up production line 2. During a week on a production line, each worker produces the number of units of glue shown in the following Table. Each week, at least 120 units of glue 1, at least 150 units of glue 2, and at least 200 units of glue 3 must be produced. Minimize the total cost of meeting weekly demands.

Table (The number of units of glue produced by each worker on each production line during a week):
| Glue Type | Production Line 1 | Production Line 2 |
| ---------- | ----------------- | ----------------- |
| Glue 1     | 20                | 50                |
| Glue 2     | 30                | 35                |
| Glue 3     | 40                | 45                |

## CHEAP code (no reasoning)
```python
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Decision variables
    w1 = model.NewIntVar(0, 7, 'workers_line1')
    w2 = model.NewIntVar(0, 7, 'workers_line2')
    x1 = model.NewBoolVar('use_line1')
    x2 = model.NewBoolVar('use_line2')

    # Link workers to usage
    model.Add(w1 <= 7 * x1)
    model.Add(w2 <= 7 * x2)

    # Production constraints
    model.Add(20 * w1 + 50 * w2 >= 120)   # Glue 1
    model.Add(30 * w1 + 35 * w2 >= 150)   # Glue 2
    model.Add(40 * w1 + 45 * w2 >= 200)   # Glue 3

    # Objective: minimize total cost
    total_cost = (1000 * x1 + 2000 * x2 + 500 * w1 + 900 * w2)
    model.Minimize(total_cost)

    # Solve
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(solver.ObjectiveValue())
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## THINK reasoning (3156 tokens)
We need to formulate a mixed integer linear programming (MILP) problem: choose number of workers on each line, binary decisions for whether to set up each line (since setup cost). There are two production lines, each can have up to 7 workers. Workers produce units as per table. Workers pay per week. Setup cost per line. We need to meet minimum units of each glue type. Minimize total cost: sum of setup cost + wages.

Variables: Let x1_i be number of workers on line1 for glue type i? Wait each worker can produce all glue types; but the production is per worker per week, not per glue type. Actually the table shows each worker produces that many units of glue type per week. So if we have w1 workers on line 1, then production of glue 1 = 20*w1, glue 2 = 30*w1, glue 3 = 40*w1. Similarly w2 workers on line2 produce 50*w2, 35*w2, 45*w2. But we might consider that workers on each line produce all glue types simultaneously? The table seems to indicate each worker produces that number of units of each glue type. So each worker on line 1 produces 20 units of glue1, 30 of glue2, 40 of glue3. So total production across lines: glue1 = 20*w1 + 50*w2, glue2 = 30*w1 + 35*w2, glue3 = 40*w1 + 45*w2.

But each line can have up to 7 workers. So 0 <= w1 <= 7, 0 <= w2 <= 7. They are integer.

We also need binary variables s1, s2 indicating if line is set up. Setup cost applies if s1=1 or s2=1. But if w1>0, then s1 must be 1. Similarly w2>0 -> s2=1. We can enforce w1 <= 7*s1, w2 <= 7*s2. Since w1 integer 0-7, that ensures if w1>0, s1 must be 1.

Objective: minimize 1000*s1 + 2000*s2 + 500*w1 + 900*w2.

Constraints: glue1 >= 120, glue2 >= 150, glue3 >= 200.

Additionally, w1,w2 integer 0-7. s1,s2 binary.

This is a small MILP. Solve with OR-Tools CP-SAT or pywraplp with SCIP. CP-SAT is easier. We'll use OR-Tools CP-SAT.

We need to print only optimal objective value. If infeasible or unbounded print "No Best Solution". But with binary constraints, it will be bounded.

Implementation steps:

- import ortools.sat.python cp_model
- model = cp_model.CpModel()
- define IntVar for w1,w2 (0..7). s1,s2 (0..1).
- Add constraints: w1 <= 7*s1, w2 <= 7*s2.
- Add production constraints: 20*w1 + 50*w2 >= 120, 30*w1 + 35*w2 >= 150, 40*w1 + 45*w2 >= 200.
- Objective: minimize 1000*s1 + 2000*s2 + 500*w1 + 900*w2.
- Solve with CpSolver.
- Check status: if status == cp_model.OPTIMAL or cp_model.FEASIBLE, print objective value.
- If infeasible or unbounded: print "No Best Solution".

But we need to ensure objective value is printed as integer? It may be integer. But solver may return objective value as integer. We'll cast to int.

Edge: if unbounded? Not possible.

Let's compute optimal solution manually: We'll find minimal cost.

Let's solve by enumeration quickly:

w1 0-7, w2 0-7.

Compute glue production and cost.

We need glue1 >=120, glue2>=150, glue3>=200.

Let's brute force mentally.

For each pair (w1,w2):

Compute production:
g1 = 20w1 + 50w2
g2 = 30w1 + 35w2
g3 = 40w1 + 45w2

Check constraints.

Compute cost = 1000*s1 + 2000*s2 + 500w1 + 900w2. s1=1 if w1>0 else 0; s2=1 if w2>0 else 0.

We can brute.

Let's enumerate:

w1=0:

- w2 must satisfy all constraints.

If w1=0, g1 = 50w2 >= 120 => w2 >= ceil(120/50)=3 (since 3*50=150). g2 = 35w2 >= 150 => w2 >= ceil(150/35)=5 (since 5*35=175). g3 = 45w2 >=200 => w2 >= ceil(200/45)=5 (since 5*45=225). So w2>=5. Minimum w2=5.

Check cost: s1=0, s2=1. cost = 2000 + 900*5 = 2000 + 4500 = 6500.

w1=0,w2=5 cost 6500.

w1=0,w2=6 cost = 2000 + 5400 = 7400.

w1=0,w2=7 cost = 2000 + 6300 = 8300.

So best with w1=0 is 6500.

w1=1:

Now we need to find minimal w2.

Compute constraints:

g1 = 20 + 50w2 >=120 => 50w2 >=100 => w2 >= 2 (since 2*50=100). g2 = 30 + 35w2 >=150 => 35w2 >=120 => w2 >= ceil(120/35)=4 (since 4*35=140). g3 = 40 + 45w2 >=200 => 45w2 >=160 => w2 >= ceil(160/45)=4 (since 4*45=180). So w2>=4.

Check w2=4: g1=20+200=220>=120 ok, g2=30+140=170>=150 ok, g3=40+180=220>=200 ok. So w2=4 works.

Cost: s1=1,s2=1. cost = 1000+2000+500*1+900*4 = 3000 + 500 + 3600 = 7100? Wait 500*1=500, 900*4=3600, sum wages 4100. Plus setup 3000 = 7100. So cost 7100.

w2=3: check constraints: g1=20+150=170>=120 ok; g2=30+105=135<150 fails. So w2=4 minimal.

Cost 7100 > 6500.

w1=2:

Constraints: g1=40+50w2>=120 => 50w2>=80 => w2>=2 (since 2*50=100). g2=60+35w2>=150 => 35w2>=90 => w2>=3 (since 3*35=105). g3=80+45w2>=200 => 45w2>=120 => w2>=3 (since 3*45=135). So w2>=3.

Check w2=3: g1=40+150=190 ok, g2=60+105=165 ok, g3=80+135=215 ok. So w2=3 works.

Cost: s1=1,s2=1. cost = 3000 + 500*2 + 900*3 = 3000 + 1000 + 2700 = 6700. Wait 500*2=1000, 900*3=2700, sum wages 3700. Total 6700. This is less than 7100 and 6500? 6700 > 6500. So 6500 still best.

w1=3:

Constraints: g1=60+50w2>=120 => 50w2>=60 => w2>=2 (since 2*50=100). g2=90+35w2>=150 => 35w2>=60 => w2>=2 (since 2*35=70). g3=120+45w2>=200 => 45w2>=80 => w2>=2 (since 2*45=90). So w2>=2.

Check w2=2: g1=60+100=160 ok, g2=90+70=160 ok, g3=120+90=210 ok. So w2=2 works.

Cost: s1=1,s2=1. cost = 3000 + 500*3 + 900*2 = 3000 + 1500 + 1800 = 6300. This is lower than 6500. So best so far 6300.

w1=4:

Constraints: g1=80+50w2>=120 => 50w2>=40 => w2>=1 (since 1*50=50). g2=120+35w2>=150 => 35w2>=30 => w2>=1 (since 1*35=35). g3=160+45w2>=200 => 45w2>=40 => w2>=1 (since 1*45=45). So w2>=1.

Check w2=1: g1=80+50=130 ok, g2=120+35=155 ok, g3=160+45=205 ok. So w2=1 works.

Cost: s1=1,s2=1. cost = 3000 + 500*4 + 900*1 = 3000 + 2000 + 900 = 5900. That's lower.

w1=5:

Constraints: g1=100+50w2>=120 => 50w2>=20 => w2>=1? 20/50=0.4 so w2>=1. g2=150+35w2>=150 => w2>=0. g3=200+45w2>=200 => w2>=0. So w2>=1 due to g1.

Check w2=1: g1=100+50=150 ok, g2=150+35=185 ok, g3=200+45=245 ok. So w2=1 works.

Cost: s1=1,s2=1. cost = 3000 + 500*5 + 900*1 = 3000 + 2500 + 900 = 6400. Wait 500*5=2500. Sum wages 3400. Total 6400. Higher than 5900.

w1=6:

Constraints: g1=120+50w2>=120 => w2>=0. g2=180+35w2>=150 always. g3=240+45w2>=200 always. So w2 can be 0.

Check w2=0: g1=120>=120, g2=180>=150, g3=240>=200. So w2=0 works.

Cost: s1=1,s2=0. cost = 1000 + 500*6 = 1000 + 3000 = 4000. That's lower.

w1=7:

Constraints: g1=140>=120 ok, g2=210>=150 ok, g3=280>=200 ok. So w2 can be 0.

Cost: s1=1,s2=0. cost = 1000 + 500*7 = 1000 + 3500 = 4500. Higher than 4000.

Thus optimal is w1=6, w2=0 cost 4000.

Check if w1=7, w2=0 cost 4500. So 4000 is best.

Thus solver should output 4000.

Now code: We'll use OR-Tools CP-SAT.

Potential issues: CP-SAT uses integer variables but objective is linear. We'll set objective accordingly.

Implementation:

```
from ortools.sat.python import cp_model

model = cp_model.CpModel()

w1 = model.NewIntVar(0, 7, 'w1')
w2 = model.NewIntVar(0, 7, 'w2')
s1 = model.NewBoolVar('s1')
s2 = model.NewBoolVar('s2')

model.Add(w1 <= 7*s1)
model.Add(w2 <= 7*s2)

# production constraints
model.Add(20*w1 + 50*w2 >= 120)
model.Add(30*w1 + 35*w2 >= 150)
model.Add(40*w1 + 45*w2 >= 200)

# objective
model.Minimize(1000*s1 + 2000*s2 + 500*w1 + 900*w2)

solver = cp_model.CpSolver()
solver.parameters.max_time_in_seconds = 30.0
status = solver.Solve(model)

if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
    print(solver.ObjectiveValue())
else:
    print('No Best Solution')
```

However solver.ObjectiveValue() returns float. We'll cast to int.

Also we might need to import cp_model, but we need to add `from ortools.sat.python import cp_model`.

Also we might want to enforce that if w1>0 then s1=1. The constraint w1 <= 7*s1 ensures that. But also we might need to enforce s1 <= w1? Actually w1 <= 7*s1 ensures that if w1>0, then s1 must be 1, but if s1=1, w1 can be 0 up to 7. That's fine.

Alternatively we can use `model.AddImplication(s1 == 1, w1 >= 1)` but not necessary.

Edge: If w1=0, s1 can be 0 or 1. But s1=1 would add unnecessary cost. Minimization will set s1=0. So fine.

Now printing objective: `print(int(solver.ObjectiveValue()))`.

But solver.ObjectiveValue() might be float 4000.0. int conversion yields 4000.

Edge: If solver returns infeasible, we print 'No Best Solution'.

Also if unbounded? Not possible.

Now we must output only the objective value. So print 4000.

Wrap code in triple backticks.

Let's produce final answer.

## THINK code
```python
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Decision variables
    w1 = model.NewIntVar(0, 7, 'w1')   # workers on line 1
    w2 = model.NewIntVar(0, 7, 'w2')   # workers on line 2
    s1 = model.NewBoolVar('s1')        # line 1 setup flag
    s2 = model.NewBoolVar('s2')        # line 2 setup flag

    # Linking workers with setup
    model.Add(w1 <= 7 * s1)
    model.Add(w2 <= 7 * s2)

    # Production constraints
    model.Add(20 * w1 + 50 * w2 >= 120)  # glue 1
    model.Add(30 * w1 + 35 * w2 >= 150)  # glue 2
    model.Add(40 * w1 + 45 * w2 >= 200)  # glue 3

    # Objective: minimize total cost
    model.Minimize(1000 * s1 + 2000 * s2 + 500 * w1 + 900 * w2)

    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(int(solver.ObjectiveValue()))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```
