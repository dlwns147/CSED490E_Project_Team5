# q8b mamo mamo_complex-18 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 14.0 | CHEAP answer 12.97 | SPEC answer 661.0 (status ok) | THINK right: False

## Problem
Imagine you're a student living on a tight budget, but you're committed to maintaining a healthy, balanced diet. You've got five potential food items to select from: Steak, Apples, Eggs, Chicken, and Tofu. Each of these offers specific amounts of protein, carbohydrates, and calories, and of course, they each come at a certain cost. 

Here's a brief overview of what each food offers and its cost:

- Steak: Provides you with 1 gram of protein, 3 grams of carbohydrates, and 210 calories for $6.
- Apples: They give you 7 grams of protein, 22 grams of carbohydrates, and 96 calories for just $1.
- Eggs: Deliver 6 grams of protein, 18 grams of carbohydrates, and 189 calories for only $1.
- Chicken: It's a protein powerhouse with 20 grams of protein, but only 6 grams of carbohydrates, and it provides you 132 calories for $3.
- Tofu: Brings in 8 grams of protein, 4 grams of carbohydrates, and 75 calories for $1.

Your dietary goals are to consume at least 87 grams of protein, 135 grams of carbohydrates, and 1926 calories in a day. Your task is to figure out what combination of these foods can meet all those nutritional requirements for the least amount of money. So, what is the least amount you would have to spend to meet your nutritional needs?

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the linear solver with SCIP
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("SCIP solver not available.")
        return

    # Define the food items
    foods = [
        ('Steak', 1, 3, 210, 6),
        ('Apples', 7, 22, 96, 1),
        ('Eggs', 6, 18, 189, 1),
        ('Chicken', 20, 6, 132, 3),
        ('Tofu', 8, 4, 75, 1)
    ]

    # Extract nutritional values and costs
    protein_per_food = [food[1] for food in foods]
    carbs_per_food = [food[2] for food in foods]
    calories_per_food = [food[3] for food in foods]
    cost_per_food = [food[4] for food in foods]
    food_names = [food[0] for food in foods]

    # Decision variables: how many units of each food to buy
    num_foods = len(foods)
    x = [solver.NumVar(0, solver.infinity(), f'x_{i}') for i in range(num_foods)]

    # Objective: minimize total cost
    objective = solver.Objective()
    for i in range(num_foods):
        objective.SetCoefficient(x[i], cost_per_food[i])
    objective.SetMinimization()

    # Constraints: minimum protein, carbs, and calories
    protein_constraint = solver.Constraint(87, solver.infinity())
    carbs_constraint = solver.Constraint(135, solver.infinity())
    calories_constraint = solver.Constraint(1926, solver.infinity())

    for i in range(num_foods):
        protein_constraint.SetCoefficient(x[i], protein_per_food[i])
        carbs_constraint.SetCoefficient(x[i], carbs_per_food[i])
        calories_constraint.SetCoefficient(x[i], calories_per_food[i])

    # Solve the problem
    result_status = solver.Solve()

    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    # Output the minimal cost
    print(f"{solver.Objective().Value():.2f}")

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote


## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Define variables
    x1 = solver.IntVar(0, solver.infinity(), 'Steak')
    x2 = solver.IntVar(0, solver.infinity(), 'Apples')
    x3 = solver.IntVar(0, solver.infinity(), 'Eggs')
    x4 = solver.IntVar(0, solver.infinity(), 'Chicken')
    x5 = solver.IntVar(0, solver.infinity(), 'Tofu')

    # Objective: minimize cost
    cost = 6*x1 + 1*x2 + 1*x3 + 3*x4 + 1*x5
    solver.Objective().SetCoefficient(x1, 6)
    solver.Objective().SetCoefficient(x2, 1)
    solver.Objective().SetCoefficient(x3, 1)
    solver.Objective().SetCoefficient(x4, 3)
    solver.Objective().SetCoefficient(x5, 1)
    solver.Minimize(cost)

    # Constraints
    # Protein: 1x1 + 7x2 + 6x3 + 20x4 + 8x5 ≥ 87
    solver.Constraint(87, solver.infinity()).SetCoefficient(x1, 1)
    solver.Constraint(87, solver.infinity()).SetCoefficient(x2, 7)
    solver.Constraint(87, solver.infinity()).SetCoefficient(x3, 6)
    solver.Constraint(87, solver.infinity()).SetCoefficient(x4, 20)
    solver.Constraint(87, solver.infinity()).SetCoefficient(x5, 8)

    # Carbohydrates: 3x1 + 22x2 + 18x3 + 6x4 + 4x5 ≥ 135
    solver.Constraint(135, solver.infinity()).SetCoefficient(x1, 3)
    solver.Constraint(135, solver.infinity()).SetCoefficient(x2, 22)
    solver.Constraint(135, solver.infinity()).SetCoefficient(x3, 18)
    solver.Constraint(135, solver.infinity()).SetCoefficient(x4, 6)
    solver.Constraint(135, solver.infinity()).SetCoefficient(x5, 4)

    # Calories: 210x1 + 96x2 + 189x3 + 132x4 + 75x5 ≥ 1926
    solver.Constraint(1926, solver.infinity()).SetCoefficient(x1, 210)
    solver.Constraint(1926, solver.infinity()).SetCoefficient(x2, 96)
    solver.Constraint(1926, solver.infinity()).SetCoefficient(x3, 189)
    solver.Constraint(1926, solver.infinity()).SetCoefficient(x4, 132)
    solver.Constraint(1926, solver.infinity()).SetCoefficient(x5, 75)

    # Solve
    result_status = solver.Solve()

    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    print(int(cost.solution_value()))

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)
661


