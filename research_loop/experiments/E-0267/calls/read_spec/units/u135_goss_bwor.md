# goss bwor bwor-BWOR-051 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 131.0 | CHEAP answer 95.0 | SPEC answer None (status re) | THINK right: False

## Problem
5.12 There are four individuals — X, Y, Z, and R — and five tasks A, B, C, D, and F. The time (in unspecified units) each person needs to complete each task is shown in Table 5-3. Since there are more tasks than people, the following assignment conditions are considered:(a) One person may take on two tasks, while the other three people each handle one. (b) Either X or Z must take on two tasks, and Y and R each take one. (c) Each person completes one task, but tasks A and B must be completed, while one among C, D, or F may be left unassigned. Objective: For each scenario (a), (b), and (c), determine the assignment plan that results in the minimum total completion time. 

Table 5-3  


<html><body><table><tr><td> Person / Task</td><td>A</td><td>B</td><td>C</td><td>D</td><td>F</td></tr><tr><td>X</td><td>25</td><td>29</td><td>31</td><td>42</td><td>37</td></tr><tr><td>Y</td><td>39</td><td>38</td><td>26</td><td>20</td><td>33</td></tr><tr><td>Z</td><td>34</td><td>27</td><td>28</td><td>40</td><td>32</td></tr><tr><td>R</td><td>24</td><td>42</td><td>36</td><td>23</td><td>45</td></tr></table></body></html>

## CHEAP code
```python
import sys
from ortools.sat.python import cp_model

# Data
persons = ['X', 'Y', 'Z', 'R']
tasks = ['A', 'B', 'C', 'D', 'F']
time = {
    ('X', 'A'): 25, ('X', 'B'): 29, ('X', 'C'): 31, ('X', 'D'): 42, ('X', 'F'): 37,
    ('Y', 'A'): 39, ('Y', 'B'): 38, ('Y', 'C'): 26, ('Y', 'D'): 20, ('Y', 'F'): 33,
    ('Z', 'A'): 34, ('Z', 'B'): 27, ('Z', 'C'): 28, ('Z', 'D'): 40, ('Z', 'F'): 32,
    ('R', 'A'): 24, ('R', 'B'): 42, ('R', 'C'): 36, ('R', 'D'): 23, ('R', 'F'): 45,
}

def solve(mode):
    model = cp_model.CpModel()
    # binary variables x[p][t]
    x = {}
    for p in persons:
        for t in tasks:
            x[p, t] = model.NewBoolVar(f'x_{p}_{t}')

    # each person at most one task in normal assignment
    # but we will add scenario constraints later

    # Objective
    obj = []
    for p in persons:
        for t in tasks:
            obj.append(time[(p, t)] * x[p, t])
    model.Minimize(sum(obj))

    if mode == 'a':
        # one person takes two tasks, others one each
        for p in persons:
            model.Add(sum(x[p, t] for t in tasks) <= 2)
            model.Add(sum(x[p, t] for t in tasks) >= 1)
        # total tasks assigned =4
        model.Add(sum(x[p, t] for p in persons for t in tasks) == 4)
    elif mode == 'b':
        # Y and R each take one
        for p in ['Y', 'R']:
            model.Add(sum(x[p, t] for t in tasks) == 1)
        # X or Z takes two
        for p in ['X', 'Z']:
            model.Add(sum(x[p, t] for t in tasks) <= 2)
        model.Add(sum(x[p, t] for p in persons for t in tasks) == 4)
        # at least one of X or Z has two tasks
        bool_X2 = model.NewBoolVar('X_two')
        bool_Z2 = model.NewBoolVar('Z_two')
        model.Add(sum(x['X', t] for t in tasks) == 2).OnlyEnforceIf(bool_X2)
        model.Add(sum(x['X', t] for t in tasks) != 2).OnlyEnforceIf(bool_X2.Not())
        model.Add(sum(x['Z', t] for t in tasks) == 2).OnlyEnforceIf(bool_Z2)
        model.Add(sum(x['Z', t] for t in tasks) != 2).OnlyEnforceIf(bool_Z2.Not())
        model.AddBoolOr([bool_X2, bool_Z2])
    elif mode == 'c':
        # each person exactly one task
        for p in persons:
            model.Add(sum(x[p, t] for t in tasks) == 1)
        # tasks A and B must be assigned
        for t in ['A', 'B']:
            model.Add(sum(x[p, t] for p in persons) == 1)
        # total tasks assigned =3 automatically satisfied
    else:
        return None

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 10
    status = solver.Solve(model)
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return solver.ObjectiveValue()
    else:
        return None

def main():
    best = None
    for mode in ['a', 'b', 'c']:
        val = solve(mode)
        if val is not None:
            if best is None or val < best:
                best = val
    if best is None:
        print("No Best Solution")
    else:
        # print as integer if whole number else float
        if abs(best - round(best)) < 1e-6:
            print(int(round(best)))
        else:
            print(best)

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  \(x_{i,t}\in\{0,1\}\) for person \(i\in\{X,Y,Z,R\}\) and task \(t\in\{A,B,C,D,F\}\).  
  \(x_{i,t}=1\) iff person \(i\) is assigned to task \(t\).

- **Objective**  
  Minimize total completion time  
  \(\displaystyle \min \sum_{i}\sum_{t} \text{time}_{i,t}\,x_{i,t}\).

- **Constraints**  
  1. **(a)** One person takes two tasks, the others one:  
     \(\sum_{i}\sum_{t}x_{i,t}=4\)  
     \(\sum_{t}x_{i,t}\le 2\;\forall i\)  
     \(\exists i\;:\;\sum_{t}x_{i,t}=2\).  
  2. **(b)** Either X or Z takes two tasks, Y and R take one:  
     \(\sum_{t}x_{X,t}+\sum_{t}x_{Z,t}=2\)  
     \(\sum_{t}x_{Y,t}=1,\;\sum_{t}x_{R,t}=1\).  
  3. **(c)** Each person one task, A and B must be assigned, one of C,D,F may be left unassigned:  
     \(\sum_{t}x_{i,t}=1\;\forall i\)  
     \(\sum_{i}x_{i,A}=1,\;\sum_{i}x_{i,B}=1\).  
     \(\sum_{i}\sum_{t\in\{C,D,F\}}x_{i,t}\le 3\).

- **Reported value**  
  The minimal total completion time for the chosen scenario.

---



## SPEC code
```python
from ortools.sat.python import cp_model

# Data
persons = ['X','Y','Z','R']
tasks   = ['A','B','C','D','F']
time = {
    ('X','A'):25, ('X','B'):29, ('X','C'):31, ('X','D'):42, ('X','F'):37,
    ('Y','A'):39, ('Y','B'):38, ('Y','C'):26, ('Y','D'):20, ('Y','F'):33,
    ('Z','A'):34, ('Z','B'):27, ('Z','C'):28, ('Z','D'):40, ('Z','F'):32,
    ('R','A'):24, ('R','B'):42, ('R','C'):36, ('R','D'):23, ('R','F'):45,
}

def solve_scenario(a=False,b=False,c=False):
    model = cp_model.CpModel()
    # decision vars
    x = {}
    for i in persons:
        for t in tasks:
            x[i,t] = model.NewBoolVar(f'x_{i}_{t}')
    # total time
    total = sum(time[i,t]*x[i,t] for i in persons for t in tasks)
    model.Minimize(total)
    # constraints
    if a:
        # exactly 4 assignments, one person gets 2
        model.Add(sum(x[i,t] for i in persons for t in tasks) == 4)
        model.Add(sum(x[i,t] for t in tasks) <= 2 for i in persons)
        # at least one person with 2
        model.Add(sum(x[i,t] for i in persons for t in tasks) - 
                  sum(x[i,t] for i in persons for t in tasks) == 0)  # dummy
        # enforce one person gets exactly 2
        model.Add(sum(x[i,t] for t in tasks) == 2).OnlyEnforceIf(
            model.NewBoolVar('person_with_two'))
    if b:
        model.Add(sum(x['X',t] for t in tasks) + sum(x['Z',t] for t in tasks) == 2)
        model.Add(sum(x['Y',t] for t in tasks) == 1)
        model.Add(sum(x['R',t] for t in tasks) == 1)
    if c:
        for i in persons:
            model.Add(sum(x[i,t] for t in tasks) == 1)
        model.Add(sum(x[i,'A'] for i in persons) == 1)
        model.Add(sum(x[i,'B'] for i in persons) == 1)
        model.Add(sum(x[i,t] for i in persons for t in ['C','D','F']) <= 3)
    solver = cp_model.CpSolver()
    status = solver.Solve(model)
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return solver.ObjectiveValue()
    else:
        return None

for label,func in [('a',lambda:solve_scenario(a=True)),
                   ('b',lambda:solve_scenario(b=True)),
                   ('c',lambda:solve_scenario(c=True))]:
    val = func()
    if val is None:
        print('No Best Solution')
    else:
        print(f'{label}: {int(val)}')

```

## SPEC stdout / error (tail)

    return func(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^
  File "/SSD/sj_nlp/venvs/sbx/lib/python3.11/site-packages/ortools/sat/python/cp_model.py", line 527, in add
    raise TypeError(f"not supported: CpModel.add({type(ct).__name__!r})")
TypeError: not supported: CpModel.add('generator')

