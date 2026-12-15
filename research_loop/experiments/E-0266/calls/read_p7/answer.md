I completed the classification of all 78 units. The workspace rejected the approval request to save `answer.md`, so I’m providing the report here.

# How Qwen THINK repairs silent wrong answers

**The most useful cheap intervention is to write one equation per requirement before generating solver calls.** Include variable domains, units, bounds, and objective terms. Preserve each equation as one solver constraint.

| Model | Task | Correct first formulation | Explicit self-correction | Decisive check | Median position |
|---|---|---:|---:|---:|---:|
| Qwen3-4B | MAMO | 17/20 | 2/20 | 1/20 | 0.085 |
| Qwen3-8B | MAMO | 17/20 | 0/20 | 2/20 | 0.085 |
| Qwen3-8B | OptiBench | 19/20 | 0/20 | 0/20 | 0.050 |

The evidence suggests that THINK often succeeds by explicitly formulating the mathematical problem before writing code. The strongest evidence for longer reasoning comes from the exceptions, where a contradiction, numerical bound, or new formulation changes what gets coded.

These are selected outcomes containing repeated problems and seeds. They cannot establish overall repair rates or prove that shortening reasoning preserves accuracy.

## 1. Qwen3-4B · MAMO

### What reasoning contributes

Seven fixes change the variable domain. For u009 and u018, the relaxed solution buys 8/3 hours of Y for 16. The cheapest whole schedule buys one X and two Y for 17. Rounding the relaxed objective cannot recover that answer.

The overtime examples show a different failure. CHEAP charges overtime in the objective but gives away all 50 extra hours in the capacity constraint. THINK makes extra capacity conditional on buying the hours.

Two traces explicitly propose CHEAP’s contradictory lower bounds before reconsidering them. A verifier could expose this contradiction by adding the inequalities together. Choosing the intended direction still requires interpreting the wording.

In u017, even an optimistic calculation rules out the literal 50-million threshold. THINK changes the scale, although the intended units remain uncertain.

### Five examples

**u000 — Fractional facility openings**

- CHEAP `x = [solver.NumVar(0, 1, f'x_{i}') for i in range(num_centers)]`
- THINK “a binary variable x_i that is 1 if the center is opened, 0 otherwise.”
- THINK code `x = [solver.IntVar(0, 1, f'x_{i}') for i in range(num_centers)]`

**u002 — Overtime capacity**

- CHEAP `solver.Add( (1/4)*x1 + (1/3)*x2 + o <= 90 + 50 )`
- THINK “But this must be <= 90 + y_overtime, where y_overtime is the overtime hours.”
- THINK code `solver.Add(O >= x * 0.25 + y * (1/3) - 90)`

**u004 — Objective sense**

- CHEAP `objective.SetMaximization()  # Need to set to max for SCIP, but we are minimizing`
- THINK “The problem is about minimizing the total fatigue score for two training groups, X and Y.”
- THINK code `objective.SetMinimization()`

**u005 — Price scale**

- CHEAP `cost_steak = 4.0 / 100  # cost per gram`
- THINK “And the cost is 4s +1e +9p +4c, which we need to minimize.”
- THINK code `objective.SetCoefficient(s, 4)`

**u007 — Whole resource allocations**

- CHEAP `x = solver.NumVar(0, 60, "x")`
- THINK “Additionally, all allocations must be whole numbers.”
- THINK code `x = solver.IntVar(0, 60, 'X')`

### Where reasoning fails

Four misses retain fractional diet amounts where gold apparently assumes discrete servings. The questions leave room for fractional quantities.

In u025, THINK explicitly identifies 545 surplus units, then implements equalities whose left sides sum to zero and right sides sum to 545.

In u020, both programs permit cost-free self-loops. Gold 50 equals two separate round trips costing \(2(11+14)\). The cheapest single tour costs 127.

## 2. Qwen3-8B · MAMO

### What reasoning contributes

Nine of the 20 successes involve the same facility-opening relationship.

\[
\sum_j q_{ij}\leq C_i x_i
\]

Setting the opening indicator to zero immediately reveals whether a closed center can still supply customers. This catches even u042, where CHEAP includes the indicator but places the residual between zero and capacity.

In u027, u030, u033, u039 and u045, creating a fresh constraint object for each coefficient splits a joint requirement into separate tests. In u027 this makes \(X\geq5\) and \(Y\geq10\) compulsory, costing 70. A shared constraint admits \((5,0)\) for 20.

The clearest late check is u041. THINK tries schedules, discovers that subtracting X3 is untenable, then reinterprets the sentence.

In u028, THINK’s surplus calculation is useful, but the implementation is fragile. Two coefficient assignments affect the same diagonal variable, first with +1 and then −1. The final assignment effectively provides free disposal of the excess 28 units. I found no explicit reasoning deliberately implementing disposal this way.

### Five examples

**u026 — Opening indicator disconnected**

- CHEAP `capacity_constraint = solver.Constraint(0, capacities[i])`
- THINK “sum_j (s_ij) <= capacity_i * x_i.”
- THINK code `constraint.SetCoefficient(x[i], -capacity[i])`

**u027 — Split constraints**

- CHEAP `solver.Constraint(10, solver.Infinity()).SetCoefficient(y, 1)`
- THINK “The environmental impact score is 2*X + Y ≥ 10.”
- THINK code `constraint2.SetCoefficient(y, 1)`

**u031 — Reversed nutrient requirements**

- CHEAP `protein = solver.Constraint(0, protein_goal)`
- THINK “sum(protein_i * quantity_i) >= 93 grams of protein”
- THINK code `protein = solver.Constraint(93, solver.infinity())`

**u041 — Reconsidering a coefficient sign**

- CHEAP `constraint3.SetCoefficient(x3, -1)`
- THINK “So (X1 + X3) - 2X2 ≥8.”
- THINK code `constraint3.SetCoefficient(x3, 1)`

**u042 — Incorrect bounds on linking constraint**

- CHEAP `constraint = solver.Constraint(0, capacities[i])`
- THINK “sum (y_ij for all j) <= capacity_i * x_i”
- THINK code `constraint = solver.Constraint(-solver.infinity(), 0)`

### Where reasoning fails

Four misses again retain fractional food servings.

In u049, the ordering constraints still cover every selected arc. A complete cycle would have to increase its order all the way back to its starting point.

In u050, achieving gold 120 with at least 12 training hours requires \((12,0)\), violating the absolute eight-hour gap. Both programs return 140, attainable at \((10,2)\).

The successful u040 is also ambiguous. Literal resource count favors 20, while weighted cost favors gold 40.

## 3. Qwen3-8B · OptiBench

### What reasoning contributes

The repeated work is translating ratios and percentages into signed inequalities.

For example, if vans are at most 30% of vehicles, the denominator includes the vans.

\[
V\leq0.3(V+C)\quad\Longleftrightarrow\quad7V\leq3C
\]

In u059 and u067, zero is an immediate warning that minimum production or labor requirements have become ceilings.

In u056, the missing objective term is a weekly machinery rental. Correctly representing it requires linking each rental decision to production.

**The main exception is u058.** Fixing a candidate production time makes the rate-times-time constraint linear in worker counts. Feasibility is monotone in time, so THINK can use binary search. This is a substantive reformulation discovered after exploring nonlinear alternatives.

I classify it as E because D requires a different method from the start. The eventual reformulation itself is clear.

### Five examples

**u054 — Reversed keg ratio**

- CHEAP `constraint3 = solver.Constraint(-solver.infinity(), 0, 'small_twice_large')`
- THINK “So, if there are L large kegs, then S ≥ 2L.”
- THINK code `model.Add(s >= 2 * l)`

**u056 — Fixed rental costs**

- CHEAP `profit = 6 * x1 + 4 * x2 + 7 * x3`
- THINK “Wait, the machinery rental is a fixed cost per week, not per unit.”
- THINK code `objective.SetCoefficient(y1, -200)`

**u058 — Feasibility search**

- CHEAP `constraint_A.SetCoefficient(T_A, -1)`
- THINK “Since T is the maximum of the three times, perhaps we can binary search on T.”
- THINK code `solver.Add(sumA * T >= 1000)`

**u059 — Minimum demand in scipy**

- CHEAP `b = [25, 15, 30]`
- THINK “we need to multiply both sides by -1.”
- THINK code `b_ub = [-25, -15, -30]`

**u068 — Percentage denominator**

- CHEAP `constraint_vans_percentage = solver.Constraint(-solver.infinity(), 0.3)`
- THINK “So x ≤ 0.3*(x + y).”
- THINK code `model.Add(7 * x <= 3 * y)`

### Where reasoning fails

In u073, the equal allocation is a poor stationary solution. Labor allocations \((30,30,30,10)\) and machinery allocations \((16,16,15,3)\) satisfy the bounds and score approximately 949.16, above 833.33. THINK mentions the global optimization risk and still initializes symmetrically.

In u074, Thursday alone requires 18 workers, ruling out gold 2.

In u076, a 50/50 split between basketball and soccer gives 65,000 at face rates and a 30% weighted loss probability. Weighting each payout again by win probability changes the objective. The wording is ambiguous.

Process runs and paint in u072 and u077 are also less obviously indivisible than the appliances in u075.

## 4. Comparison with GPT-OSS

I used the summary statistics from the [previous GPT-OSS reading](../read_p6/answer.md). Its sample sizes and mix of problem templates differ.

| Cell | Median FIXED position | Checklist | Solver rule | Verification | None |
|---|---:|---:|---:|---:|---:|
| GPT-OSS MAMO | 0.115 | 25/40 | 2/40 | 11/40 | 2/40 |
| Qwen3-4B MAMO | 0.085 | 15/20 | 1/20 | 4/20 | 0/20 |
| Qwen3-8B MAMO | 0.085 | 11/20 | 0/20 | 8/20 | 1/20 |
| GPT-OSS OptiBench | 0.120 | 25/40 | 4/40 | 0/40 | 11/40 |
| Qwen3-8B OptiBench | 0.050 | 17/20 | 0/20 | 2/20 | 1/20 |

- **Qwen3-4B MAMO** has earlier decisive formulations and a larger estimated checklist share. Explicit integer requirements account for much of this difference.
- **Qwen3-8B MAMO** has a smaller checklist share and a larger verification share. Repeated split-constraint implementation errors drive the distinction.
- **Qwen3-8B OptiBench** has particularly early decisive formulations. Repeated ratio and inequality errors make the checklist promising.

For NOT_FIXED, the issue was mentioned in 5/6 Qwen3-4B MAMO cases, 6/6 Qwen3-8B MAMO cases and 5/6 Qwen3-8B OptiBench cases. GPT-OSS had 18/20 and 19/20 for MAMO and OptiBench respectively.

The recurring failure is that recognizing a modeling issue does not guarantee that the final program resolves it.

## 5. What a cheaper pipeline could take over

### First, require a compact mathematical specification

Generate a short structured record containing:

- Each decision variable, unit, domain and bounds.
- Objective sense and every objective term.
- One signed equation or inequality per requirement.
- The denominator of each percentage.
- The activation condition for every fixed charge or conditional capacity.

Generate solver calls directly from these expressions. In particular, preserve each mathematical constraint as one solver row.

### Second, enforce solver and output rules

Reject nonfinite coefficients and incompatible variable domains before solving. Retain solver status, the unrounded objective and the decision vector.

This directly addresses failures such as u016. It also prevents a pipeline from masking a fractional solution through output rounding.

### Third, verify suspicious answers

For numeric solutions, recompute costs and check the decision vector against the original requirements. A scalar objective alone rarely identifies a violated ratio.

For apparent infeasibility, try a simple witness or sum the balance equations. Useful inexpensive checks include:

- Can a closed facility ship goods?
- Can zero production satisfy positive requirements?
- Do total inventory and required inventory differ?
- Do two lower bounds contradict one another?
- Does the supposed solution include a complete tour?

### Reserve longer reasoning for difficult cases

The strongest candidates are ambiguous units, competing interpretations, nonlinear reformulations and questionable reference answers.

The classifications below estimate which intervention would plausibly catch an error. They are not measured counterfactual repair rates.

## 6. Classification conventions and uncertainty

I used targeted matching over the problem statements, both programs and reasoning, following the reading constraint. Positions approximate fractions of matched reasoning text by character count. They generally correspond to the end of the relevant line. Long paragraphs, omitted lines and repeated proposals introduce uncertainty. I did not rerun the programs.

A negative mention classification means I found no explicit discussion in the extracted reasoning.

The flow answers in u001, u013 and u034 deserve particular caution. THINK removes the direct-edge objective but still uses gross endpoint flow. Reverse arcs make this unsafe in general.

**Error codes**

- O — objective
- K — missing or wrong constraint
- V — coefficient, data or unit scale
- I — integrality
- X — indexing or model structure
- S — solver, numeric or output
- G — doubtful gold

I classify the underlying cause of NBS where identifiable. No case required a standalone gave-up or other label.

**Reasoning codes**

- A — same error followed by correction
- B — first relevant formulation correct
- C — calculation or check exposed the issue
- D — different method from the outset
- E — unclear or outside those paths
- Y — failed trace mentioned the issue and retained it or its effect
- N — no explicit mention found

**Cheap intervention codes**

- r — requirements checklist
- s — solver or output rule
- v — verification, including an infeasibility challenge
- n — none reliably

Asterisks flag ambiguous, uncertain or instance-specific judgments. Medians exclude missing positions.

```result
PER-UNIT CLASSIFICATION

file | model | task | group | error | how | position | cheap_fix | note
u000_q4b_mamo.md | q4b | mamo | FIXED | I | B | 0.03 | r | Fractional openings prorate fixed charges. “a binary variable x_i that is 1 if the center is opened, 0 otherwise.”
u001_q4b_mamo.md | q4b | mamo | FIXED | O | B | 0.10 | r | Only arc 0→8 earns credit. “The source node has a net outflow equal to the maximum flow, and the sink has a net inflow equal to the maximum flow.” Code uses gross endpoints.*
u002_q4b_mamo.md | q4b | mamo | FIXED | K | B | 0.59 | r | Free 50 hours and overtime on wrong side. “But this must be <= 90 + y_overtime, where y_overtime is the overtime hours.”
u003_q4b_mamo.md | q4b | mamo | FIXED | K | B | 0.30 | r | Caps weighted costs at allocation limit. “minimize 50x + 60y + 70z” Direct objective removes caps.*
u004_q4b_mamo.md | q4b | mamo | FIXED | O | B | 0.01 | r | Last setter maximizes fatigue. “The problem is about minimizing the total fatigue score for two training groups, X and Y.”
u005_q4b_mamo.md | q4b | mamo | FIXED | V | B | 0.10 | r | Divides prices alone by 100. “And the cost is 4s +1e +9p +4c, which we need to minimize.”
u006_q4b_mamo.md | q4b | mamo | FIXED | K | A | 0.09 | v | Opposed lower bounds. “Again, split into two inequalities: X - Z ≥ 100 and Z - X ≥ 100.” → “So the correct approach is to have either X - Z ≥ 100 or Z - X ≥ 100.” Code keeps X higher.*
u007_q4b_mamo.md | q4b | mamo | FIXED | I | B | 0.08 | r | Divisible project units. “Additionally, all allocations must be whole numbers.”
u008_q4b_mamo.md | q4b | mamo | FIXED | I | B | 0.07 | r | Rejects fractional LP optimum after solving. “Hmm, so the problem is a linear programming problem with integer variables.”
u009_q4b_mamo.md | q4b | mamo | FIXED | I | B | 0.03 | r | Fractional task hours. “X and Y are integers.”
u010_q4b_mamo.md | q4b | mamo | FIXED | I | B | 0.04 | r | Fractional construction projects. “X and Y must be whole numbers (integers).”
u011_q4b_mamo.md | q4b | mamo | FIXED | K | B | 0.08 | r | Free assembly extension. “So, the total assembly labor time available is 90 + O”
u012_q4b_mamo.md | q4b | mamo | FIXED | K | B | 0.14 | v | Zero-cost self shipments satisfy independent totals. “the total inflow (sum of x_ji for all j) minus the total outflow (sum of x_ij for all j)” Net deficits follow.*
u013_q4b_mamo.md | q4b | mamo | FIXED | O | B | 0.16 | r | Only arc 0→6 rewarded. “Objective: maximize the sum of flows from 0 to all its neighbors.” Gross flow works here.*
u014_q4b_mamo.md | q4b | mamo | FIXED | K | A | 0.44 | v | Opposed gaps. “So, for |X - Y| ≥ 200, we can split into two constraints: X - Y ≥ 200 and Y - X ≥ 200.” → “So, let's assume that the problem requires that X - Y ≥ 200.”*
u015_q4b_mamo.md | q4b | mamo | FIXED | I | B | 0.04 | r | Fractional vehicles rounded. “Both x and y are integers, and they must be non-negative.”
u016_q4b_mamo.md | q4b | mamo | FIXED | S | B | 0.06 | s | Infinite coefficient in redundant link likely causes NBS. “For each center j: sum over all stores k of y_jk <= capacity_j * x_j.”*
u017_q4b_mamo.md | q4b | mamo | FIXED | V | C | 0.13 | v | Literal millions swamp unit counts. “0.5*200 = 100, which is way less than 50 million.” Reinterprets scale and loss sign.*
u018_q4b_mamo.md | q4b | mamo | FIXED | I | B | 0.03 | r | Same fractional hours as u009. “X and Y are integers (since allocations are in whole numbers).”
u019_q4b_mamo.md | q4b | mamo | FIXED | O | B | 0.25 | r | Subtracts deliveries and forces zero receipts. “So the objective function is to maximize f12 + f13 (or equivalently f24 + f34).”
u020_q4b_mamo.md | q4b | mamo | NOT_FIXED | G | N | — | n | Self-loops cost zero. No explicit diagonal exclusion found. Gold buys two separate cycles.*
u021_q4b_mamo.md | q4b | mamo | NOT_FIXED | I | Y | 0.27 | n | Chicken diet allows fractions. Whole portions unstated.*
u022_q4b_mamo.md | q4b | mamo | NOT_FIXED | I | Y | 0.07 | n | Four-food diet uses divisible quantities.*
u023_q4b_mamo.md | q4b | mamo | NOT_FIXED | I | Y | 0.07 | n | Any combination interpreted as fractional food.*
u024_q4b_mamo.md | q4b | mamo | NOT_FIXED | I | Y | 0.10 | n | Athlete can purchase arbitrary portions.*
u025_q4b_mamo.md | q4b | mamo | NOT_FIXED | K | Y | 0.07 | v | Exact balances retain no excess. Spots unequal totals but still forces 545 excess units into transfers.
u026_q8b_mamo.md | q8b | mamo | FIXED | K | B | 0.08 | r | Closed centers can ship. “sum_j (s_ij) <= capacity_i * x_i.”
u027_q8b_mamo.md | q8b | mamo | FIXED | K | B | 0.02 | v | Separate rows impose both impact minima. “The environmental impact score is 2*X + Y ≥ 10.”
u028_q8b_mamo.md | q8b | mamo | FIXED | K | C | 0.05 | v | Forces all stock into exact demand. “the total initial stock is 1184, and the total required is 1156.” Diagonal absorbs 28.*
u029_q8b_mamo.md | q8b | mamo | FIXED | K | B | 0.09 | r | No opening link. “For each center i: sum_j (y_ij) <= capacity_i * x_i.”
u030_q8b_mamo.md | q8b | mamo | FIXED | K | B | 0.05 | v | Splits joint hours and productivity. “the first constraint is 5x + 3y ≤ 20.”
u031_q8b_mamo.md | q8b | mamo | FIXED | K | B | 0.16 | r | Nutrient minima encoded as ceilings. “sum(protein_i * quantity_i) >= 93 grams of protein”
u032_q8b_mamo.md | q8b | mamo | FIXED | K | B | 0.03 | v | Requires each group to exceed the other. “Since endurance (X) should be more than skill (Y), maybe X - Y ≥ 20?”
u033_q8b_mamo.md | q8b | mamo | FIXED | K | B | 0.06 | v | Fifty hires per department. “X + Y + Z = 50”
u034_q8b_mamo.md | q8b | mamo | FIXED | O | B | 0.11 | r | Only direct arc earns credit. “The total flow is the sum of all outgoing flows from the source, which should equal the sum of all incoming flows to the sink.” Gross only.*
u035_q8b_mamo.md | q8b | mamo | FIXED | K | B | 0.10 | r | Opening payment disconnected. “So sum_j y_ij <= capacity_i * x_i.”
u036_q8b_mamo.md | q8b | mamo | FIXED | K | B | 0.07 | r | Capacity independent of opening. “So sum over all j of y_ij ≤ capacity_i * x_i.”
u037_q8b_mamo.md | q8b | mamo | FIXED | K | B | 0.11 | r | Ships without opening. “So sum_j y_ij ≤ capacity_i * x_i for each DC i.”
u038_q8b_mamo.md | q8b | mamo | FIXED | K | B | 0.08 | r | Closed centers still supply outlets. “sum (x_ij for all j) ≤ capacity_i * y_i.”
u039_q8b_mamo.md | q8b | mamo | FIXED | K | B | 0.05 | v | Each task separately needs ten hours. “X + Y >= 10”
u040_q8b_mamo.md | q8b | mamo | FIXED | G | E | 0.25 | n | Usage versus weighted cost. “So the hospital wants to minimize the cost (2X + 3Y)” Both readings plausible.*
u041_q8b_mamo.md | q8b | mamo | FIXED | K | C | 0.57 | v | Negative X3 makes schedule infeasible. “Constraint3: 5 -0 -x3 ≥8 → -x3 ≥3 → x3 ≤-3.” Then “So (X1 + X3) - 2X2 ≥8.”
u042_q8b_mamo.md | q8b | mamo | FIXED | K | B | 0.13 | r | Link residual bounded from below. “sum (y_ij for all j) <= capacity_i * x_i”
u043_q8b_mamo.md | q8b | mamo | FIXED | K | B | 0.09 | r | No opening condition. “For each center i: sum_j x_ij <= capacity_i * y_i.”
u044_q8b_mamo.md | q8b | mamo | FIXED | K | B | 0.11 | r | Capacity available for free. “So sum over j (y_ij) <= capacity_i * x_i.”
u045_q8b_mamo.md | q8b | mamo | FIXED | K | B | 0.04 | v | Separate rows and missing 100 offset. “X ≥ 2Y + 100” Unspecified bounds.*
u046_q8b_mamo.md | q8b | mamo | NOT_FIXED | I | Y | 0.07 | n | Fractional daily food quantities.*
u047_q8b_mamo.md | q8b | mamo | NOT_FIXED | I | Y | 0.07 | n | Allows fractions of five foods.*
u048_q8b_mamo.md | q8b | mamo | NOT_FIXED | I | Y | 0.09 | n | Athlete portions treated as divisible.*
u049_q8b_mamo.md | q8b | mamo | NOT_FIXED | K | Y | 0.10 | v | Both order every selected arc including return, with different signs.
u050_q8b_mamo.md | q8b | mamo | NOT_FIXED | G | Y | 0.03 | n | Both enforce absolute eight-hour gap. Gold violates it.*
u051_q8b_mamo.md | q8b | mamo | NOT_FIXED | I | Y | 0.07 | n | Allows arbitrary amounts of four foods.*
u052_q8b_optibench.md | q8b | optibench | FIXED | K | B | 0.11 | r | Unlimited top-rate ads. “since the tier is up to 6” Caps each marginal block.
u053_q8b_optibench.md | q8b | optibench | FIXED | K | B | 0.05 | r | Disc row loses console term and console floor has wrong sign. “So y ≤ 5x.”
u054_q8b_optibench.md | q8b | optibench | FIXED | K | B | 0.05 | r | Reversed keg ratio. “So, if there are L large kegs, then S ≥ 2L.”
u055_q8b_optibench.md | q8b | optibench | FIXED | K | B | 0.09 | v | Reversed caps and negative utility printed. “But then the variables are all 1.”
u056_q8b_optibench.md | q8b | optibench | FIXED | O | B | 0.06 | r | Omits machinery rents. “Wait, the machinery rental is a fixed cost per week, not per unit.”
u057_q8b_optibench.md | q8b | optibench | FIXED | I | B | 0.07 | r | Fractional meals. “Wait, the problem says "meals", so probably they need to be integers.”
u058_q8b_optibench.md | q8b | optibench | FIXED | X | E | 0.38 | n | Negative linear rows allow zero time. “Since T is the maximum of the three times, perhaps we can binary search on T.” Late reformulation.*
u059_q8b_optibench.md | q8b | optibench | FIXED | K | B | 0.10 | r | Demand floors used as upper bounds. “we need to multiply both sides by -1.”
u060_q8b_optibench.md | q8b | optibench | FIXED | K | B | 0.03 | r | Glass and plastic swapped. “So, if there are G glass jars, then P (plastic) must be ≥ 2G.”
u061_q8b_optibench.md | q8b | optibench | FIXED | K | B | 0.04 | r | Reverses high-volume share. “H ≤ 0.35*(H + L).”
u062_q8b_optibench.md | q8b | optibench | FIXED | K | B | 0.04 | v | Split package and food rows, camel forced to zero. “So the constraint is 50x + 60y ≥ 1000.”
u063_q8b_optibench.md | q8b | optibench | FIXED | K | B | 0.04 | r | Infinite ratio floor and swapped coefficients. “Also, economy tickets must be at least three times first-class: y ≥ 3x.”
u064_q8b_optibench.md | q8b | optibench | FIXED | K | B | 0.04 | r | Wrong crate gets factor three. “So S ≥ 3L.”
u065_q8b_optibench.md | q8b | optibench | FIXED | K | B | 0.04 | r | Zero nutrient floors and wrong preference. “Protein: 10x + 15y ≥ 130” Also needs integers.
u066_q8b_optibench.md | q8b | optibench | FIXED | K | B | 0.06 | r | Inverted concert share and relaxed counts. “3y ≤ 2x → 2x - 3y ≥ 0.”
u067_q8b_optibench.md | q8b | optibench | FIXED | K | B | 0.03 | r | Labor requirement becomes ceiling. “The total labor hours: 6x + 10y ≥ 300.”
u068_q8b_optibench.md | q8b | optibench | FIXED | K | B | 0.06 | r | Treats share as difference. “So x ≤ 0.3*(x + y).”
u069_q8b_optibench.md | q8b | optibench | FIXED | K | B | 0.04 | r | Reverses bouquet ratio and omits large floor. “At least twice as many small as large: S ≥ 2L.”
u070_q8b_optibench.md | q8b | optibench | FIXED | K | B | 0.09 | r | Missing bike share. “At most 30% of the vehicles can be bikes.”
u071_q8b_optibench.md | q8b | optibench | FIXED | K | B | 0.04 | r | Reversed bottle ratio. “At least twice as many small bottles as large: S ≥ 2L”
u072_q8b_optibench.md | q8b | optibench | NOT_FIXED | I | Y | 0.16 | n | Both allow fractional process runs. Batch size unspecified.*
u073_q8b_optibench.md | q8b | optibench | NOT_FIXED | S | Y | 0.25 | n | Both use symmetric SLSQP starts despite global optimum risk.*
u074_q8b_optibench.md | q8b | optibench | NOT_FIXED | G | Y | 0.01 | n | Both model five consecutive days. Gold two cannot cover Thursday.*
u075_q8b_optibench.md | q8b | optibench | NOT_FIXED | I | Y | 0.57 | r | Both allow fractional appliances despite recognizing counts.
u076_q8b_optibench.md | q8b | optibench | NOT_FIXED | O | Y | 0.47 | n | Both weight payouts by win probabilities. Gold uses face values.*
u077_q8b_optibench.md | q8b | optibench | NOT_FIXED | I | N | — | n | No explicit integrality discussion found. Paint can be divisible.*


QWEN3-4B MAMO

FIXED — ERROR × HOW

error                    A   B   C   D   E   total
objective                0   4   0   0   0      4
constraint               2   4   0   0   0      6
coefficient / scale      0   1   1   0   0      2
integrality              0   7   0   0   0      7
solver / output          0   1   0   0   0      1
total                    2  17   1   0   0     20

NOT_FIXED — ERROR × MENTIONED

error                  yes  no  total
constraint               1   0      1
integrality              4   0      4
gold doubtful            0   1      1
total                    5   1      6

CHEAP_FIX AND POSITIONS

group              r   s   v   n   total   median   placed
FIXED             15   1   4   0      20    0.085       20
NOT_FIXED          0   0   1   5       6    0.070        5


QWEN3-8B MAMO

FIXED — ERROR × HOW

error                    A   B   C   D   E   total
objective                0   1   0   0   0      1
constraint               0  16   2   0   0     18
gold doubtful            0   0   0   0   1      1
total                    0  17   2   0   1     20

NOT_FIXED — ERROR × MENTIONED

error                  yes  no  total
constraint               1   0      1
integrality              4   0      4
gold doubtful            1   0      1
total                    6   0      6

CHEAP_FIX AND POSITIONS

group              r   s   v   n   total   median   placed
FIXED             11   0   8   1      20    0.085       20
NOT_FIXED          0   0   1   5       6    0.070        6


QWEN3-8B OPTIBENCH

FIXED — ERROR × HOW

error                    A   B   C   D   E   total
objective                0   1   0   0   0      1
constraint               0  17   0   0   0     17
integrality              0   1   0   0   0      1
structure                0   0   0   0   1      1
total                    0  19   0   0   1     20

NOT_FIXED — ERROR × MENTIONED

error                  yes  no  total
objective                1   0      1
integrality              2   1      3
solver / numeric         1   0      1
gold doubtful            1   0      1
total                    5   1      6

CHEAP_FIX AND POSITIONS

group              r   s   v   n   total   median   placed
FIXED             17   0   2   1      20    0.050       20
NOT_FIXED          1   0   0   5       6    0.250        5
```