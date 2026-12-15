# optibench-516 seed 3 (optibench) group FIXED
gold 147000.0 | CHEAP answer 170000.0 | THINK answer 147000.0

## Problem
A company seeks to deliver an ad with a limited budget, The  Exposure (people/ad or  commercial), Cost for Television Commercial are 20,000 $15,000. For Radio Commercial are 2,000  6,000. Newspaper Ad are 9,000 4,000. The Budget limit $100,000, television time for four commercials, Radio time for 10 commercials, Newspaper space for 7 ads. Resources for no more than 15 commercials and/or ads. How to maximize the exposure people with the budget?

## CHEAP code (no reasoning)
```python
# -*- coding: utf-8 -*-
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Parameters
    tv_exposure, tv_cost = 20000, 15000
    radio_exposure, radio_cost = 2000, 6000
    news_exposure, news_cost = 9000, 4000

    max_tv, max_radio, max_news = 4, 10, 7
    budget_limit = 100000
    max_total = 15

    # Decision variables: number of each ad type (integer)
    tv = [model.NewIntVar(0, max_tv, f'tv_{i}') for i in range(max_tv)]
    radio = [model.NewIntVar(0, max_radio, f'radio_{i}') for i in range(max_radio)]
    news = [model.NewIntVar(0, max_news, f'news_{i}') for i in range(max_news)]

    # Objective: maximize total exposure
    total_exposure = model.NewIntVar(0, 10**9, 'total_exposure')
    model.Add(total_exposure == sum(tv_exposure * tv[i] for i in range(max_tv)) +
              sum(radio_exposure * radio[i] for i in range(max_radio)) +
              sum(news_exposure * news[i] for i in range(max_news)))
    model.Maximize(total_exposure)

    # Budget constraint
    total_cost = model.NewIntVar(0, 10**9, 'total_cost')
    model.Add(total_cost == sum(tv_cost * tv[i] for i in range(max_tv)) +
              sum(radio_cost * radio[i] for i in range(max_radio)) +
              sum(news_cost * news[i] for i in range(max_news)))
    model.Add(total_cost <= budget_limit)

    # Total ads constraint
    model.Add(sum(tv) + sum(radio) + sum(news) <= max_total)

    # Solve
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 30.0
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(solver.Value(total_exposure))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## THINK reasoning (2203 tokens)
We need to parse the problem: The company wants to deliver an ad with limited budget. Exposure (people per ad or commercial) and cost for each medium. The data: Television Commercial: exposure 20,000? Wait: "Exposure (people/ad or commercial)" - they give 20,000 for Television, 15,000 for Radio, 9,000 for Newspaper? Wait they list: "Exposure (people/ad or commercial), Cost for Television Commercial are 20,000 $15,000. For Radio Commercial are 2,000  6,000. Newspaper Ad are 9,000 4,000." Might be mis-ordered. Let's interpret: For Television Commercial: Exposure = 20,000 people, Cost = $15,000. For Radio Commercial: Exposure = 2,000 people, Cost = $6,000. Newspaper Ad: Exposure = 9,000 people, Cost = $4,000.

But there might be confusion: The numbers 20,000 and 15,000 are for Television: exposure 20,000, cost 15,000. For Radio: exposure 2,000, cost 6,000. Newspaper: exposure 9,000, cost 4,000.

Also constraints: Budget limit $100,000. Television time for four commercials, Radio time for 10 commercials, Newspaper space for 7 ads. Resources for no more than 15 commercials and/or ads. So there are maximum numbers of each: TV <= 4, Radio <=10, Newspaper <=7. And total commercials+ads <=15.

Goal: maximize exposure (people) within budget and resource constraints.

Decision variables: integer number of each type of ad: t, r, n (nonnegative integers). The objective: maximize 20000*t + 2000*r + 9000*n.

Constraints:

1. Budget: 15000*t + 6000*r + 4000*n <= 100000.
2. t <= 4.
3. r <= 10.
4. n <= 7.
5. t + r + n <= 15.
6. t, r, n >= 0 integers.

We need to solve using e.g., OR-Tools CP-SAT or pywraplp.

We need to output only the optimal objective value. If infeasible or unbounded, print "No Best Solution".

We should handle potential unboundedness: but with budgets and bounds, it's bounded.

But need to consider integer constraints: all variables nonnegative integer. Use CP-SAT solver.

We also need to print only the objective value.

Edge: The objective is integer; we can get solution.

We need to produce code that reads nothing; just compute.

But maybe the problem statement might have ambiguous interpretation: "Exposure (people/ad or commercial), Cost for Television Commercial are 20,000 $15,000." Might be that cost for TV is 20,000 and exposure 15,000? Wait: They say "Exposure (people/ad or commercial), Cost for Television Commercial are 20,000 $15,000." So they mention two numbers: 20,000 and 15,000. Usually exposure is people, cost is dollars. So 20,000 people, 15,000 dollars. For Radio: "2,000 6,000." So 2,000 people, 6,000 dollars. Newspaper: "9,000 4,000." So 9,000 people, 4,000 dollars.

Thus objective: 20000*t + 2000*r + 9000*n.

Budget: 15000*t + 6000*r + 4000*n <= 100000.

Check: 4 TV commercials at 15000 each would cost 60000, exposure 80k. 10 radio at 6000 each cost 60000, exposure 20000. 7 newspaper at 4000 each cost 28000, exposure 63000. Combined cost 148000 > 100000. So constraints matter.

Also total <= 15.

So we need to find optimum.

Let's quickly solve manually maybe: We want maximize exposure per cost ratio: TV 20000/15000 ≈ 1.333, Radio 2000/6000=0.333, Newspaper 9000/4000=2.25. So Newspaper has highest exposure per cost. So likely use all 7 newspaper. That gives 63000 exposure, cost 28000. Then we can add TV and radio within budget and resource.

Remaining budget: 72000. Remaining slots: 15 - 7 = 8.

TV: each cost 15000, exposure 20000. Radio: cost 6000, exposure 2000.

We want to maximize exposure. TV is better ratio. So fill with TV up to 4. Cost 4*15000=60000, exposure 80000. Budget left: 12000. Slots left: 8-4=4. Use radio: each cost 6000, so can use 2 radio (cost 12000), exposure 4000. So final: t=4, r=2, n=7. Exposure = 80000+4000+63000 = 147000. Cost = 60000+12000+28000=100000. Total slots=13 <=15. Feasible.

Check if any other combination yields more exposure: maybe use fewer radio, more TV? But TV limited to 4. So all 4 used. Radio maybe 0? But radio less efficient. But maybe we could replace some newspaper with TV? Newspaper gives 2.25 ratio > TV's 1.333. So newspaper is better. So we use all 7. So optimum seems t=4, r=2, n=7. Exposure 147,000.

Let's test if any alternative uses less newspaper to free budget for more TV? But TV max 4 anyway. So no.

Thus optimum 147,000.

But we should still solve with solver.

Edge: Some might misinterpret numbers reversed. But we assume above.

We need to output only the objective value. So print 147000.

But if we misinterpret, solver will find optimum accordingly. We'll use solver to compute.

Implementation: Use cp-sat from ortools.sat.python import cp_model.

Set integer variables t, r, n. Add constraints. Solve. Get objective value. Print.

If solution not found or status unsatisfiable or unbounded? But CP-SAT can't produce unbounded. If unsat, print "No Best Solution".

Edge: Might be multiple solutions; but we only print objective.

We need to print exactly the integer value? No formatting required. Just print number.

Check if solver returns optimum objective value. Use model.Maximize. After solving, if status is OPTIMAL or FEASIBLE, get objective value. For CP-SAT, we can get model.ObjectiveValue() after solving. That returns float. Convert to int.

We need to import cp_model.

Also need to set solver parameters? Not necessary.

We need to produce a single code block.

Let's craft code.

Potential pitfalls: The solver may treat objective as float; we cast to int.

Also ensure we set constraints: t <= 4, etc.

Also ensure t+r+n <= 15.

Also ensure budget <= 100000.

Also ensure t,r,n >= 0 integers.

We'll also add upper bounds: t <= 4, r <=10, n <=7.

Now code:

from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()
    t = model.NewIntVar(0, 4, 't')
    r = model.NewIntVar(0, 10, 'r')
    n = model.NewIntVar(0, 7, 'n')
    # budget
    model.Add(15000*t + 6000*r + 4000*n <= 100000)
    # total slots
    model.Add(t + r + n <= 15)
    # objective
    model.Maximize(20000*t + 2000*r + 9000*n)
    solver = cp_model.CpSolver()
    status = solver.Solve(model)
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        obj = solver.ObjectiveValue()
        print(int(obj))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

We should also set solver parameters? Not necessary.

Potential unboundedness: not here.

Edge: If objective value is not integer? It will be integer because variables integer and coefficients integer. So cast to int.

Thus final output should be 147000.

Let's double-check by solving manually: we already did. So code will print 147000.

But we need to ensure that no better combination exists. Let's brute force mentally: The objective is linear. Constraints: t<=4, r<=10, n<=7, t+r+n<=15, cost <=100000. The cost per exposure ratio: Newspaper best. So use all 7. Then we have budget left 72000, slots left 8. Use 4 TV: cost 60000, slots 4. Budget left 12000, slots left 4. Use 2 radio: cost 12000, slots 2. So total cost 100000, slots 13. Exposure 147k.

What if we reduce some newspaper to get more radio? But radio gives lower exposure per cost, so no.

What if we reduce newspaper to get more TV? TV max 4 anyway.

Thus optimum found.

Thus code prints 147000.

Edge: if we misinterpret cost/exposure reversed: Then objective would be 15000*t + 6000*r + 4000*n, budget constraints reversed. But still optimum likely 147000? Let's test: Suppose exposure for TV is 15000, cost 20000. Then ratio 0.75; Radio 6000 exposure 2000 cost ratio 0.333; Newspaper 4000 exposure 9000 cost ratio 2.25? Actually cost 4000, exposure 9000 ratio 2.25. So still Newspaper best. So optimum same? But cost constraint reversed: 20000*t + 6000*r + 4000*n <= 100000. Wait if cost reversed, we need to adjust. But we can't guess. We'll stick with given interpretation.

Thus final answer: Provide Python code.

Also ensure we only print objective value.

Thus final.

## THINK code
```python
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Decision variables: number of TV commercials, radio spots, and newspaper ads
    tv = model.NewIntVar(0, 4, 'tv')
    radio = model.NewIntVar(0, 10, 'radio')
    newspaper = model.NewIntVar(0, 7, 'newspaper')

    # Budget constraint: 15000*tv + 6000*radio + 4000*newspaper <= 100000
    model.Add(15000 * tv + 6000 * radio + 4000 * newspaper <= 100000)

    # Total number of commercials/ads <= 15
    model.Add(tv + radio + newspaper <= 15)

    # Objective: maximize exposure (people)
    model.Maximize(20000 * tv + 2000 * radio + 9000 * newspaper)

    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(int(solver.ObjectiveValue()))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```
