import Mathlib.Data.Finset.Card

/-!
# Finite bipartite matching and vertex cover

The two endpoint types are distinct parts of a bipartite graph. An edge is a pair.
Only the edge set must be finite; isolated vertices do not affect the theorem.
This module contains definitions, not proofs of the experiment's target lemmas.
-/

namespace MatchingProofs

variable {L R : Type*} [DecidableEq L] [DecidableEq R]

/-- A matching uses graph edges and repeats neither left nor right endpoints. -/
def IsMatching (E M : Finset (L × R)) : Prop :=
  M ⊆ E ∧ Set.InjOn Prod.fst (↑M : Set (L × R)) ∧
    Set.InjOn Prod.snd (↑M : Set (L × R))

/-- Every edge has an endpoint in the selected left or right vertex set. -/
def IsCover (E : Finset (L × R)) (CL : Finset L) (CR : Finset R) : Prop :=
  ∀ e ∈ E, e.1 ∈ CL ∨ e.2 ∈ CR

/-- Maximum means largest cardinality, not merely inclusion-maximal. -/
def IsMaximum (E M : Finset (L × R)) : Prop :=
  IsMatching E M ∧ ∀ N, IsMatching E N → N.card ≤ M.card

/-- A cover is minimum when no valid cover has smaller total cardinality. -/
def IsMinimumCover (E : Finset (L × R)) (CL : Finset L) (CR : Finset R) : Prop :=
  IsCover E CL CR ∧
    ∀ DL DR, IsCover E DL DR → CL.card + CR.card ≤ DL.card + DR.card

/--
Kőnig's theorem, expressed as an equal-size matching/cover witness.
Weak duality turns such a witness into a maximum matching and a minimum cover.
This is a proposition definition, not an asserted or completed theorem.
-/
def KonigGoal (E : Finset (L × R)) : Prop :=
  ∃ (M : Finset (L × R)) (CL : Finset L) (CR : Finset R),
    IsMatching E M ∧ IsCover E CL CR ∧ M.card = CL.card + CR.card

end MatchingProofs
