# optibench-309 seed 3 (optibench) group NOT_FIXED_same_wrong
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
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables
    x1 = solver.IntVar(0, 7, 'workers_line1')
    x2 = solver.IntVar(0, 7, 'workers_line2')
    y1 = solver.BoolVar('setup_line1')
    y2 = solver.BoolVar('setup_line2')

    # Capacity constraints
    solver.Add(x1 <= 7 * y1)
    solver.Add(x2 <= 7 * y2)

    # Production constraints
    solver.Add(20 * x1 + 50 * x2 >= 120)   # Glue 1
    solver.Add(30 * x1 + 35 * x2 >= 150)   # Glue 2
    solver.Add(40 * x1 + 45 * x2 >= 200)   # Glue 3

    # Objective: minimize cost
    cost = 1000 * y1 + 2000 * y2 + 500 * x1 + 900 * x2
    solver.Minimize(cost)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(solver.Objective().Value()))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```

## THINK reasoning (2658 tokens)
We need to formulate integer problem: decision variables: binary variables for whether each line is used (set up cost). Each line can have up to 7 workers. Workers produce per worker units. We need meet minimum demands.

Let x1_i: number of workers on line1 for glue i? Wait each worker on a line produces same across glue types? The table shows each worker on a line produces units of glue: meaning each worker on line 1 produces 20 of glue1, 30 of glue2, 40 of glue3? That seems unrealistic: a worker produces all glue types? But maybe each worker is specialized? Actually the table indicates production per worker on each line for each glue type. So each worker on line1 produces 20 units of glue1, 30 units of glue2, 40 units of glue3. Similarly on line2: 50, 35, 45.

Thus each worker can produce all glue types simultaneously? That would mean each worker produces 20 glue1 etc. That seems unrealistic but okay.

Thus if we assign w1 workers on line1, w2 workers on line2. Then production of glue1: 20*w1 + 50*w2 >= 120. glue2: 30*w1 + 35*w2 >=150. glue3: 40*w1 +45*w2 >=200. w1,w2 <=7 integers. Also setup cost: if w1>0 then cost 1000; if w2>0 cost 2000. Workers cost: 500*w1 + 900*w2.

Total cost: 500*w1+900*w2 + (w1>0?1000:0)+(w2>0?2000:0). Minimize.

We need integer programming. Use OR-Tools CP-SAT or SCIP. We'll use OR-Tools CP-SAT because integer.

Implement constraints. Use boolean variable y1 indicates line1 used, y2 for line2. Then constraints: w1 <= 7*y1, w2 <=7*y2. Also y1,w1 integer? y1 binary.

Objective: minimize 500*w1+900*w2+1000*y1+2000*y2.

Check feasibility: compute manually. Let's solve quickly: We can brute.

We need to satisfy constraints. Let's compute possible w1,w2 0-7. Let's try enumerating mentally.

We need glue1: 20w1+50w2 >=120.
Glue2: 30w1+35w2 >=150.
Glue3: 40w1+45w2 >=200.

Let's try w1=0: Then constraints reduce: 50w2>=120 => w2>=3 (since 50*2=100 <120). 35w2>=150 => w2>=5 (since 35*4=140). 45w2>=200 => w2>=5 (45*4=180). So w2>=5. w2<=7. So feasible w2=5,6,7.

Cost: 500*0+900*w2+2000*y2. y2=1 if w2>0. So cost=900*w2+2000. For w2=5: 4500+2000=6500. w2=6: 5400+2000=7400. w2=7: 6300+2000=8300. So best with w1=0 is 6500.

Now w1=1: constraints: glue1:20+50w2>=120 => 50w2>=100 => w2>=2. Glue2:30+35w2>=150 =>35w2>=120 => w2>=4 (since 35*3=105). Glue3:40+45w2>=200 =>45w2>=160 => w2>=4 (45*3=135). So w2>=4. w2 <=7. So w2=4,5,6,7.

Cost: 500*1+900*w2+1000+2000*y2. y2=1. So cost=500+1000+900*w2+2000=3500+900*w2. w2=4 => 3500+3600=7100. w2=5 => 3500+4500=8000. w2=6 => 3500+5400=8900. w2=7 => 3500+6300=9800. So best with w1=1 is 7100 > 6500.

w1=2: glue1:40+50w2>=120 => w2>=2 (50*2=100). glue2:60+35w2>=150 =>35w2>=90 => w2>=3 (35*2=70). glue3:80+45w2>=200 =>45w2>=120 => w2>=3 (45*2=90). So w2>=3. feasible w2=3..7.

Cost: 500*2+1000 +900*w2+2000 = 2000+900*w2. w2=3 =>2000+2700=4700. w2=4 =>2000+3600=5600. w2=5 =>2000+4500=6500. w2=6 =>2000+5400=7400. w2=7 =>2000+6300=8300. Best 4700.

w1=3: glue1:60+50w2>=120 => w2>=2 (50*2=100). glue2:90+35w2>=150 =>35w2>=60 => w2>=2 (35*2=70). glue3:120+45w2>=200 =>45w2>=80 => w2>=2 (45*2=90). So w2>=2. feasible 2..7.

Cost: 500*3+1000 +900*w2+2000 = 2500+900*w2. w2=2 =>2500+1800=4300. w2=3 =>2500+2700=5200. w2=4 =>2500+3600=6100. w2=5 =>2500+4500=7000. w2=6 =>2500+5400=7900. w2=7 =>2500+6300=8800. Best 4300.

w1=4: glue1:80+50w2>=120 => w2>=1 (50*1=50). glue2:120+35w2>=150 =>35w2>=30 => w2>=1. glue3:160+45w2>=200 =>45w2>=40 => w2>=1. So w2>=1. feasible 1..7.

Cost: 500*4+1000 +900*w2+2000 = 3000+900*w2. w2=1 =>3000+900=3900. w2=2 =>3000+1800=4800. w2=3 =>3000+2700=5700. w2=4 =>3000+3600=6600. w2=5 =>3000+4500=7500. w2=6 =>3000+5400=8400. w2=7 =>3000+6300=9300. Best 3900.

w1=5: glue1:100+50w2>=120 => w2>=1 (50*1=50). glue2:150+35w2>=150 => w2>=0. glue3:200+45w2>=200 => w2>=0. So w2>=0. feasible 0..7.

Cost: 500*5+1000 +900*w2+2000 = 3500+900*w2. w2=0 =>3500. w2=1 =>3500+900=4400. w2=2 =>3500+1800=5300. etc. Best 3500.

w1=6: glue1:120+50w2>=120 => w2>=0. glue2:180+35w2>=150 => w2>=0. glue3:240+45w2>=200 => w2>=0. So any w2 0..7.

Cost: 500*6+1000 +900*w2+2000 = 4000+900*w2. w2=0 =>4000. w2=1 =>4900. etc. Best 4000.

w1=7: glue1:140+50w2>=120 => w2>=0. glue2:210+35w2>=150 => w2>=0. glue3:280+45w2>=200 => w2>=0. So any w2.

Cost: 500*7+1000 +900*w2+2000 = 4500+900*w2. w2=0 =>4500.

Thus best overall is w1=5,w2=0 cost 3500. Check constraints: w1=5, w2=0. Production: glue1 20*5=100 (<120). Wait but we need at least 120 units of glue1. So w1=5 fails glue1 constraint. I mis-evaluated earlier: For w1=5, glue1:20*5+50*0=100 <120. So w1=5, w2=0 not feasible. Let's re-evaluate constraints for w1=5: we required w2>=1 earlier but we incorrectly computed. Let's recompute.

For w1=5: glue1:20*5+50w2>=120 =>100+50w2>=120 => 50w2>=20 => w2>=1 (since integer). So w2>=1. So w2 must be >=1. So w2 cannot be 0. So best w1=5, w2=1 cost 3500+900=4400. Wait cost formula: 500*5+1000 +900*w2+2000 = 3500+900*w2. So w2=1 cost 4400. w2=2 cost 5300 etc. So best 4400.

Check w1=4, w2=1 cost 3900 earlier. That is feasible: glue1:80+50=130 >=120; glue2:120+35=155 >=150; glue3:160+45=205 >=200. So 3900 feasible.

w1=3, w2=2 cost 4300? Wait w1=3 w2=2 cost 4300. That is feasible: glue1 60+100=160; glue2 90+70=160; glue3 120+90=210. So cost 4300.

Thus best so far 3900 with w1=4, w2=1. Check w1=2,w2=3 cost 4700; w1=1,w2=4 cost 7100 etc. w1=0,w2=5 cost 6500. So optimum is 3900.

But maybe w1=7,w2=0 cost 4500 not better. So optimum 3900.

Thus the solver should output 3900.

We need to produce Python program using OR-Tools CP-SAT.

We need to print only objective value. If infeasible or unbounded print "No Best Solution". But problem is bounded. So output 3900.

Implementation details: use cp_model.CpModel, add variables w1,w2 IntVar 0..7. y1,y2 binary. constraints w1 <=7*y1, w2 <=7*y2. Production constraints: 20*w1 + 50*w2 >=120, etc. Objective: minimize 500*w1+900*w2+1000*y1+2000*y2.

Solve with cp_model.CpSolver. Check status. If status is cp_model.OPTIMAL or cp_model.FEASIBLE, print objective value via solver.ObjectiveValue() or solver.Value(var). But objective is linear. Use solver.ObjectiveValue() returns float. For integer, cast to int.

Better to compute objective manually from model: solver.ObjectiveValue().

Edge: If no solution, print "No Best Solution".

Let's code.

Also note that cp-sat uses integer variables, objective as linear expression.

We'll need to set solver parameters? Not necessary.

Let's produce final code.

## THINK code
```python
#!/usr/bin/env python3
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Decision variables
    w1 = model.NewIntVar(0, 7, 'workers_line1')
    w2 = model.NewIntVar(0, 7, 'workers_line2')
    y1 = model.NewBoolVar('setup_line1')
    y2 = model.NewBoolVar('setup_line2')

    # Linking setup and workers
    model.Add(w1 <= 7 * y1)
    model.Add(w2 <= 7 * y2)

    # Production constraints
    model.Add(20 * w1 + 50 * w2 >= 120)  # Glue 1
    model.Add(30 * w1 + 35 * w2 >= 150)  # Glue 2
    model.Add(40 * w1 + 45 * w2 >= 200)  # Glue 3

    # Objective: minimize total cost
    total_cost = (
        500 * w1
        + 900 * w2
        + 1000 * y1
        + 2000 * y2
    )
    model.Minimize(total_cost)

    # Solve
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        # Objective value is integer because all coefficients are integers
        print(int(solver.ObjectiveValue()))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```
