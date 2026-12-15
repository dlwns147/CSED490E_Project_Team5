# goss mamo mamo_complex-32 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_RIGHT
gold 44.0 | CHEAP answer 42.77922077922078 | SPEC answer 44.0 (status ok) | THINK right: True

## Problem
Imagine you are planning your meals for the week, and you need to make sure you're receiving the right amount of nutrients without breaking the bank. You're considering six different food items, namely Pasta, Avocado, Chicken, Tofu, Spinach, and Cheese. Each of these foods offers a certain amount of protein, carbohydrates, and calories, and each comes with its own cost.

Here's what each food offers and its cost:

- Pasta: Gives you 15 grams of protein, 30 grams of carbohydrates, and 154 calories for $3.
- Avocado: Offers 20 grams of protein, 16 grams of carbohydrates, and 111 calories for $8.
- Chicken: Packs 15 grams of protein, 8 grams of carbohydrates, and 211 calories for $7.
- Tofu: Delivers 19 grams of protein, 5 grams of carbohydrates, and 87 calories for only $2.
- Spinach: Provides 19 grams of protein, 28 grams of carbohydrates, and 98 calories for $9.
- Cheese: Contributes 12 grams of protein, 17 grams of carbohydrates, and 231 calories for $10.

Your goal is to ensure that you get at least 73 grams of protein, 111 grams of carbohydrates, and 2196 calories from whatever combination of these foods you choose. The challenge is to figure out the most cost-effective way to hit all these nutritional targets with these six food options. What is the minimum cost to meet your nutritional needs?
Note: your response should be a single answer question, asking for only the optimal value. The scenario revolves around the selection of food.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Food data: [Protein, Carbs, Calories, Cost]
    foods = [
        (15, 30, 154, 3),   # Pasta
        (20, 16, 111, 8),   # Avocado
        (15, 8, 211, 7),    # Chicken
        (19, 5, 87, 2),     # Tofu
        (19, 28, 98, 9),    # Spinach
        (12, 17, 231, 10)   # Cheese
    ]

    # Decision variables: quantity of each food (continuous non‑negative)
    x = [solver.NumVar(0.0, solver.infinity(), f'x{i}') for i in range(len(foods))]

    # Nutritional constraints
    solver.Add(sum(x[i] * foods[i][0] for i in range(len(foods))) >= 73)   # Protein
    solver.Add(sum(x[i] * foods[i][1] for i in range(len(foods))) >= 111)  # Carbohydrates
    solver.Add(sum(x[i] * foods[i][2] for i in range(len(foods))) >= 2196) # Calories

    # Objective: minimize total cost
    solver.Minimize(sum(x[i] * foods[i][3] for i in range(len(foods))))

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(solver.Objective().Value())
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  \(x_1,\dots ,x_6 \in \mathbb{Z}_{\ge 0}\) – number of servings of Pasta, Avocado, Chicken, Tofu, Spinach, Cheese.

- **Objective and direction**  
  Minimize \(3x_1+8x_2+7x_3+2x_4+9x_5+10x_6\)  (total cost in dollars).

- **Constraints**  
  1. Protein: \(15x_1+20x_2+15x_3+19x_4+19x_5+12x_6 \ge 73\)  
  2. Carbohydrates: \(30x_1+16x_2+8x_3+5x_4+28x_5+17x_6 \ge 111\)  
  3. Calories: \(154x_1+111x_2+211x_3+87x_4+98x_5+231x_6 \ge 2196\)

- **Reported value**  
  Minimum total cost (or “No Best Solution” if infeasible or unbounded).



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Variables
    x = [solver.IntVar(0, solver.infinity(), f'x{i}') for i in range(6)]

    # Objective
    costs = [3, 8, 7, 2, 9, 10]
    solver.Minimize(solver.Sum(costs[i] * x[i] for i in range(6)))

    # Constraints
    proteins = [15, 20, 15, 19, 19, 12]
    carbs = [30, 16, 8, 5, 28, 17]
    calories = [154, 111, 211, 87, 98, 231]

    solver.Add(solver.Sum(proteins[i] * x[i] for i in range(6)) >= 73)
    solver.Add(solver.Sum(carbs[i] * x[i] for i in range(6)) >= 111)
    solver.Add(solver.Sum(calories[i] * x[i] for i in range(6)) >= 2196)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(solver.Objective().Value()))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)
44


