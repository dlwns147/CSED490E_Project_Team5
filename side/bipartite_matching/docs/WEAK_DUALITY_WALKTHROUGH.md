# Understanding and Experimenting with Weak Duality

This walkthrough explains the mathematical task before any model-generated
result is assessed. The proof excerpts below come from the existing checked
reference proof. They are teaching material, **not a model success**, and are not
included in the model prompt for the unassisted experiment.

## 1. The statement

Let $E$ be the finite edge set of a bipartite graph with left vertices of type
`L` and right vertices of type `R`.

A **matching** $M$ selects graph edges so that no two selected edges share a
left endpoint or a right endpoint. A **vertex cover** consists of selected
vertices $C_L$ on the left and $C_R$ on the right, with at least one selected
endpoint on every graph edge.

Weak duality states:

$$
|M| \le |C_L| + |C_R|.
$$

The matching need not be maximum, and the cover need not be minimum. The claim
holds for every pair satisfying these two definitions.

In the project's formalization, the graph is `E : Finset (L × R)`.
The edge set is finite; the endpoint types themselves need not be finite.
Left and right are separate roles even if both types use the same underlying
labels. Their cover cardinalities are therefore added.

The exact declaration in [the task manifest](../proofs/tasks.json), before its
proof body, is:

```lean
theorem candidate
    {L R : Type*} [DecidableEq L] [DecidableEq R]
    {E M : Finset (L × R)}
    {CL : Finset L} {CR : Finset R}
    (hM : MatchingProofs.IsMatching E M)
    (hC : MatchingProofs.IsCover E CL CR) :
    M.card ≤ CL.card + CR.card
```

`hM` and `hC` are hypotheses. The final inequality is the goal, not an
assumption. The quantifiers range over arbitrary objects of the displayed types.

## 2. A small example

Take left vertices $a,b$, right vertices $x,y$, and the edges

$$
E = \{(a,x),(a,y),(b,y)\}.
$$

Choose $M=\{(a,x),(b,y)\}$, $C_L=\{a\}$, and $C_R=\{y\}$.

| Graph edge | A selected endpoint covering it | In the matching? |
| --- | --- | --- |
| $(a,x)$ | Left vertex $a$ | Yes |
| $(a,y)$ | Both $a$ and $y$ | No |
| $(b,y)$ | Right vertex $y$ | Yes |

The matching has two edges and the cover has two vertices, so $2 \le 1+1$.
A larger cover, such as $C_L=\{a,b\}$, $C_R=\{y\}$, still satisfies the
theorem: $2 \le 3$. A smaller matching also satisfies it.

An example helps interpret the definitions. Checking this example alone would
not prove the universally quantified statement.

## 3. The proof idea: charge each edge once

For each matching edge, charge its left endpoint if that endpoint lies in
$C_L$; otherwise charge its right endpoint. In the second case, the cover
property guarantees that the right endpoint belongs to $C_R$.

Different matching edges cannot charge the same selected vertex: that would
mean that they share an endpoint. Thus every matching edge needs its own cover
vertex, and the cover has at least as many vertices as the matching has edges.

The preference for the left endpoint matters only to make the assignment
unambiguous when both endpoints are selected.

## 4. The finite-set proof used by the reference

The Lean proof expresses this charging argument by partitioning the matching:

$$
M_L=\{e\in M:e.1\in C_L\},\qquad
M_R=\{e\in M:e.1\notin C_L\}.
$$

These sets are disjoint and together contain every edge of $M$. Consequently,

$$
|M|=|M_L|+|M_R|.
$$

For $M_L$, projection to the left endpoint is injective, because $M$ is a
matching. Its image is contained in $C_L$. Therefore,

$$
|M_L|=|\{e.1:e\in M_L\}|\le |C_L|.
$$

For an edge in $M_R$, the left endpoint is not in $C_L$. The edge belongs to
the graph because $M\subseteq E$, so the cover hypothesis forces its right
endpoint to lie in $C_R$. Projection to the right endpoint is also injective.
Therefore,

$$
|M_R|=|\{e.2:e\in M_R\}|\le |C_R|.
$$

Adding the inequalities gives the required result:

$$
|M|=|M_L|+|M_R|\le |C_L|+|C_R|.
$$

No maximality or minimality premise was used.

## 5. How the Lean code follows that argument

The definitions are in [Basic.lean](../lean/MatchingProofs/Basic.lean).
Expanding `IsMatching` gives three facts:

| Lean expression | Meaning |
| --- | --- |
| `hM.1` | Every matching edge belongs to the graph. |
| `hM.2.1` | Left-endpoint projection is injective on the matching. |
| `hM.2.2` | Right-endpoint projection is injective on the matching. |
| `hC e he` | For a graph edge `e`, its left or right endpoint is selected. |

The following excerpts correspond to the steps above. They are excerpts from a
complete proof, not standalone replacement proof bodies. The complete checked
body is [weak_duality.leanproof](../proofs/references/weak_duality.leanproof);
the named theorem is in [Reference.lean](../lean/MatchingProofs/Reference.lean).

First, define the two edge groups:

```lean
let ML := M.filter (fun e => e.1 ∈ CL)
let MR := M.filter (fun e => e.1 ∉ CL)
```

Next, restrict endpoint injectivity from `M` to each group. For example:

```lean
have hLI : Set.InjOn Prod.fst (↑ML : Set (L × R)) := by
  intro e he f hf h
  -- Filter membership gives membership in M.
  exact hM.2.1 (Finset.mem_filter.mp he).1
    (Finset.mem_filter.mp hf).1 h
```

The crucial use of the cover hypothesis occurs for the right group:

```lean
have heM := (Finset.mem_filter.mp he).1
have heL := (Finset.mem_filter.mp he).2
-- hM.1 converts matching membership into graph membership.
rcases hC e (hM.1 heM) with hl | hr
· exact False.elim (heL hl) -- Left membership contradicts the filter.
· exact hr                -- Right membership is the required conclusion.
```

The reference establishes `hLI` and `hRI` for injectivity, and `hLS` and
`hRS` for the two image inclusions. It then converts those facts to counts:

```lean
have hLC : ML.card ≤ CL.card := by
  rw [← Finset.card_image_of_injOn hLI]
  exact Finset.card_le_card hLS
have hRC : MR.card ≤ CR.card := by
  rw [← Finset.card_image_of_injOn hRI]
  exact Finset.card_le_card hRS
calc
  M.card = ML.card + MR.card :=
    (Finset.filter_card_add_filter_neg_card_eq_card
      (s := M) (fun e : L × R => e.1 ∈ CL)).symm
  _ ≤ CL.card + CR.card := Nat.add_le_add hLC hRC
```

It would be a type error to treat a set of edges as a subset of a set of vertices.
The image operations and injectivity proofs justify moving between those two
kinds of objects.

## 6. What the model experiment measures

The experimental stages have distinct purposes:

1. **Fix the target.** Read the declaration and confirm that it expresses the
   intended mathematical statement.
2. **Provide the allowed context.** Give the local model the contents of Basic
   and the exact declaration. The unassisted prompt does not contain this
   walkthrough or the reference proof.
3. **Generate a candidate.** Ask for a Lean proof body beginning with `by`.
   Save the full request, response, model identity, seed, and generation cost.
4. **Parse and elaborate.** Require one complete proof term, attach it to the
   fixed declaration, and ask Lean to resolve every term and discharge every goal.
5. **Audit independently.** In a separate process, replay the compiled
   declarations through the kernel, compare the exact statement, and reject
   additional axioms or unfinished-proof dependencies.
6. **Interpret the result.** Distinguish a mathematical idea from working Lean
   code. Record every failed attempt as well as successful ones.

A generated argument can have a sensible mathematical structure but fail because
it invents a library name, applies a lemma with the wrong arguments, or confuses
edges with vertices. These are useful diagnostic categories; they do not make an
unchecked proof acceptable.

Giving this partition argument to the model later would be a **proof-hint-assisted**
condition. Supplying the reference Lean proof would be a stronger condition
again. Those settings must be recorded separately from the initial unassisted
attempts.

## 7. Relation to Kőnig's theorem

Weak duality provides an upper bound on every matching from every cover. If a
particular valid matching and cover have equal size $k$, then:

- Every matching has size at most $k$, so the matching is maximum.
- Every cover has size at least $k$, so the cover is minimum.

Kőnig's theorem supplies the missing **existence** claim: every finite bipartite
graph has such an equal-size pair. Weak duality alone does not construct or prove
the existence of that pair.

The present lemma is therefore a useful foundation for Kőnig's theorem and for
checking optimality certificates. It is already a general theorem about all
admissible inputs, rather than a test of one graph instance.

## Boundary cases

- Empty matchings satisfy the bound because their cardinality is zero.
- If the graph has no edges, the empty matching and empty cover are valid.
- Isolated vertices do not affect the argument. Including unnecessary vertices
  in a cover only makes its upper bound less tight.
- An edge with both endpoints selected is counted in `ML` only, preventing
  double counting.
- The finite edge and cover sets suffice; the proof does not require finite
  endpoint types.
