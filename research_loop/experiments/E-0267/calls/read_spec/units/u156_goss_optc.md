# goss optc optc-40 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 49.0 | CHEAP answer 49.0 | SPEC answer 25.0 (status ok) | THINK right: True

## Problem
Facility Location for Maximum Dispersion

You are tasked with selecting a set of facilities from a network of five potential locations (Node 0, Node 1, Node 2, Node 3, and Node 4) to maximize the overall dispersion between the selected facilities. Dispersion is measured by the weighted distances between pairs of facilities, where higher weights indicate greater desirability for separation. The goal is to ensure that the selected facilities are as spread out as possible, given the constraints.

#### Key Decisions:
1. **Facility Selection**: Decide which facilities to open. Each facility can either be selected (1) or not selected (0). Specifically, you must select exactly 2 facilities out of the 5 available.
2. **Pairwise Dispersion**: Determine whether a pair of facilities contributes to the dispersion score. A pair contributes only if both facilities in the pair are selected.

#### Objective:
Maximize the total dispersion score, which is the sum of the weighted distances between all pairs of selected facilities. The weights for each pair are as follows:
- Node 0 and Node 1: 22  
- Node 0 and Node 2: 19  
- Node 0 and Node 3: 24  
- Node 0 and Node 4: 22  
- Node 1 and Node 0: 19  
- Node 1 and Node 2: 23  
- Node 1 and Node 3: 16  
- Node 1 and Node 4: 25  
- Node 2 and Node 0: 19  
- Node 2 and Node 1: 16  
- Node 2 and Node 3: 19  
- Node 2 and Node 4: 21  
- Node 3 and Node 0: 25  
- Node 3 and Node 1: 19  
- Node 3 and Node 2: 21  
- Node 3 and Node 4: 17  
- Node 4 and Node 0: 19  
- Node 4 and Node 1: 22  
- Node 4 and Node 2: 19  
- Node 4 and Node 3: 21  

#### Constraints:
1. **Facility Selection Limit**: Exactly 2 facilities must be selected from the 5 available. This means the sum of the selection decisions for all facilities must equal 2.
2. **Pairwise Contribution Rules**:
   - A pair of facilities can only contribute to the dispersion score if both facilities in the pair are selected.
   - If either facility in a pair is not selected, the pair cannot contribute to the dispersion score.
   - If both facilities in a pair are selected, the pair must contribute to the dispersion score.

#### Numerical Parameters:
- The weights for each pair of facilities are explicitly provided in the objective section above.
- The total number of facilities to select is fixed at 2.

#### Summary:
Your task is to select 2 facilities out of 5 such that the total dispersion score, calculated as the sum of the weighted distances between all selected pairs, is maximized. The selection must adhere to the constraints that ensure only valid pairs contribute to the dispersion score and that exactly 2 facilities are chosen.

## CHEAP code
```python
# Since the problem is trivial (just choose the pair with the largest total weight),
# we can solve it analytically without a solver.

# Pair weights (both directions summed)
pair_weights = {
    frozenset((0, 1)): 22 + 19,
    frozenset((0, 2)): 19 + 19,
    frozenset((0, 3)): 24 + 25,
    frozenset((0, 4)): 22 + 19,
    frozenset((1, 2)): 23 + 16,
    frozenset((1, 3)): 16 + 19,
    frozenset((1, 4)): 25 + 22,
    frozenset((2, 3)): 19 + 21,
    frozenset((2, 4)): 21 + 19,
    frozenset((3, 4)): 17 + 21,
}

# Find the pair with the maximum weight
max_pair = max(pair_weights, key=pair_weights.get)
max_value = pair_weights[max_pair]

print(max_value)

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  \(x_i \in \{0,1\}\) for \(i = 0,\dots,4\) – whether facility \(i\) is selected.  
  \(y_{ij} \in \{0,1\}\) for all unordered pairs \((i,j), i<j\) – equals 1 iff both \(i\) and \(j\) are selected.

- **Objective and direction**  
  Maximize \(\displaystyle \sum_{i<j} w_{ij}\,y_{ij}\)  
  where \(w_{ij}\) are the given pairwise weights.

- **Constraints**  
  1. Exactly two facilities are selected: \(\displaystyle \sum_{i=0}^{4} x_i = 2\).  
  2. Linearization of the product:  
     \[
     y_{ij} \le x_i,\quad
     y_{ij} \le x_j,\quad
     y_{ij} \ge x_i + x_j - 1 \quad \forall\, i<j.
     \]

- **Reported value**  
  The optimal objective value (maximum dispersion score).



## SPEC code
```python
from ortools.sat.python import cp_model

def main():
    # Weights for unordered pairs (i < j)
    weights = {
        (0,1): 22, (0,2): 19, (0,3): 24, (0,4): 22,
        (1,2): 23, (1,3): 16, (1,4): 25,
        (2,3): 19, (2,4): 21,
        (3,4): 17
    }

    model = cp_model.CpModel()
    x = [model.NewBoolVar(f'x{i}') for i in range(5)]
    y = {}
    for i in range(5):
        for j in range(i+1, 5):
            y[(i,j)] = model.NewBoolVar(f'y{i}_{j}')

    # Exactly two facilities selected
    model.Add(sum(x) == 2)

    # Linearization constraints for y = x_i * x_j
    for (i,j), yvar in y.items():
        model.Add(yvar <= x[i])
        model.Add(yvar <= x[j])
        model.Add(yvar >= x[i] + x[j] - 1)

    # Objective: maximize total weight of selected pairs
    objective = sum(weights[(i,j)] * y[(i,j)] for (i,j) in y)
    model.Maximize(objective)

    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(int(solver.ObjectiveValue()))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)
25


