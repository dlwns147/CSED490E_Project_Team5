# goss optc optc-26 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 0.0 | CHEAP answer -3.0 | SPEC answer NBS (status ok) | THINK right: False

## Problem
Assign seven staff members (Person 0 to Person 6) to three projects (Project 0, Project 1, and Project 2) such that each staff member is assigned to exactly one project. Each project has specific skill requirements: Project 0 requires a skill level of 8 for Skill 0 and 8 for Skill 1, Project 1 requires a skill level of 7 for Skill 0 and 9 for Skill 1, and Project 2 requires a skill level of 9 for Skill 0 and 7 for Skill 1. Each staff member has specific skill levels: Person 0 has Skill 0 level 5 and Skill 1 level 7, Person 1 has Skill 0 level 6 and Skill 1 level 7, Person 2 has Skill 0 level 5 and Skill 1 level 7, Person 3 has Skill 0 level 6 and Skill 1 level 7, Person 4 has Skill 0 level 5 and Skill 1 level 6, Person 5 has Skill 0 level 5 and Skill 1 level 6, and Person 6 has Skill 0 level 5 and Skill 1 level 7. The attained skill level for each project is the sum of the skill levels of the assigned staff members. The skill shortage for each project is the difference between the required skill level and the attained skill level. The goal is to minimize the maximum skill shortage across all projects and skills. Constraints include ensuring that each staff member is assigned to exactly one project, and that the skill shortages for Project 0, Skill 0 must be less than or equal to -8, for Project 0, Skill 1 must be less than or equal to -8, for Project 1, Skill 0 must be less than or equal to -7, for Project 1, Skill 1 must be less than or equal to -9, for Project 2, Skill 0 must be less than or equal to -9, and for Project 2, Skill 1 must be less than or equal to -7.

## CHEAP code
```python
import sys
from ortools.sat.python import cp_model

def main():
    # Data
    num_people = 7
    num_projects = 3
    num_skills = 2

    # Required skill levels for each project (project, skill)
    required = [
        [8, 8],   # Project 0
        [7, 9],   # Project 1
        [9, 7],   # Project 2
    ]

    # Skill levels of each person (person, skill)
    skills = [
        [5, 7],  # Person 0
        [6, 7],  # Person 1
        [5, 7],  # Person 2
        [6, 7],  # Person 3
        [5, 6],  # Person 4
        [5, 6],  # Person 5
        [5, 7],  # Person 6
    ]

    model = cp_model.CpModel()

    # Decision variables: x[p][j] = 1 if person p is assigned to project j
    x = {}
    for p in range(num_people):
        for j in range(num_projects):
            x[p, j] = model.NewBoolVar(f'x_{p}_{j}')

    # Each person assigned to exactly one project
    for p in range(num_people):
        model.Add(sum(x[p, j] for j in range(num_projects)) == 1)

    # Attained skill levels for each project and skill
    attained = {}
    for j in range(num_projects):
        for s in range(num_skills):
            attained[j, s] = model.NewIntVar(0, 100, f'attained_{j}_{s}')
            model.Add(attained[j, s] == sum(skills[p][s] * x[p, j] for p in range(num_people)))

    # Skill shortages: required - attained
    shortage = {}
    for j in range(num_projects):
        for s in range(num_skills):
            shortage[j, s] = model.NewIntVar(-100, 100, f'shortage_{j}_{s}')
            model.Add(shortage[j, s] == required[j][s] - attained[j, s])

    # Objective: minimize the maximum shortage across all projects and skills
    max_shortage = model.NewIntVar(-100, 100, 'max_shortage')
    model.AddMaxEquality(max_shortage, [shortage[j, s] for j in range(num_projects) for s in range(num_skills)])
    model.Minimize(max_shortage)

    # Solve
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 30.0
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(solver.ObjectiveValue())
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  `x[i,p] ∈ {0,1}` – binary assignment of person *i* to project *p* (i = 0..6, p = 0..2).  
  `attained[p,s] = Σ_i skill[i,s] * x[i,p]` – attained skill *s* on project *p* (s = 0,1).  
  `shortage[p,s] = required[p,s] - attained[p,s]`.

- **Objective and direction**  
  Minimize `max_{p,s} shortage[p,s]` (i.e., minimize the largest skill shortage).

- **Constraints**  
  1. Each person assigned to exactly one project: `Σ_p x[i,p] = 1`.  
  2. Skill shortages bounded:  
     * Project 0, Skill 0: `shortage[0,0] ≤ -8`.  
     * Project 0, Skill 1: `shortage[0,1] ≤ -8`.  
     * Project 1, Skill 0: `shortage[1,0] ≤ -7`.  
     * Project 1, Skill 1: `shortage[1,1] ≤ -9`.  
     * Project 2, Skill 0: `shortage[2,0] ≤ -9`.  
     * Project 2, Skill 1: `shortage[2,1] ≤ -7`.

- **Reported value**  
  The optimal objective value (the minimal maximum shortage). If infeasible, output `No Best Solution`.



## SPEC code
```python
from ortools.sat.python import cp_model

def main():
    # Data
    persons = list(range(7))
    projects = list(range(3))
    skills = list(range(2))

    skill_levels = {
        0: [5, 7],
        1: [6, 7],
        2: [5, 7],
        3: [6, 7],
        4: [5, 6],
        5: [5, 6],
        6: [5, 7],
    }

    required = {
        0: [8, 8],
        1: [7, 9],
        2: [9, 7],
    }

    # Create model
    model = cp_model.CpModel()

    # Decision variables
    x = {}
    for i in persons:
        for p in projects:
            x[i, p] = model.NewBoolVar(f'x_{i}_{p}')

    # Attained skill variables
    attained = {}
    for p in projects:
        for s in skills:
            attained[p, s] = model.NewIntVar(0, 100, f'attained_{p}_{s}')

    # Shortage variables
    shortage = {}
    for p in projects:
        for s in skills:
            shortage[p, s] = model.NewIntVar(-100, 100, f'shortage_{p}_{s}')

    # Constraints
    # Each person assigned to exactly one project
    for i in persons:
        model.Add(sum(x[i, p] for p in projects) == 1)

    # Attained skill = sum of assigned persons' skills
    for p in projects:
        for s in skills:
            model.Add(attained[p, s] == sum(skill_levels[i][s] * x[i, p] for i in persons))

    # Shortage definition
    for p in projects:
        for s in skills:
            model.Add(shortage[p, s] == required[p][s] - attained[p, s])

    # Shortage bounds
    model.Add(shortage[0, 0] <= -8)
    model.Add(shortage[0, 1] <= -8)
    model.Add(shortage[1, 0] <= -7)
    model.Add(shortage[1, 1] <= -9)
    model.Add(shortage[2, 0] <= -9)
    model.Add(shortage[2, 1] <= -7)

    # Objective: minimize maximum shortage
    max_shortage = model.NewIntVar(-100, 100, 'max_shortage')
    for p in projects:
        for s in skills:
            model.Add(max_shortage >= shortage[p, s])
    model.Minimize(max_shortage)

    # Solve
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(solver.Value(max_shortage))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)
No Best Solution


