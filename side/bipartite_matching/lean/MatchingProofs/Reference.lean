import MatchingProofs.Basic

/-! Checked reference proofs. Candidate tasks must not import this module. -/

namespace MatchingProofs.Reference

theorem empty_matching {L R : Type*} [DecidableEq L] [DecidableEq R] (E : Finset (L × R)) : MatchingProofs.IsMatching E ∅ :=
by
  constructor
  · exact Finset.empty_subset E
  constructor
  · intro e he
    exact False.elim (Finset.not_mem_empty e he)
  · intro e he
    exact False.elim (Finset.not_mem_empty e he)


theorem matching_subset {L R : Type*} [DecidableEq L] [DecidableEq R] {E M N : Finset (L × R)} (hM : MatchingProofs.IsMatching E M) (hNM : N ⊆ M) : MatchingProofs.IsMatching E N :=
by
  refine ⟨fun e he => hM.1 (hNM he), ?_, ?_⟩
  · intro e he f hf h
    exact hM.2.1 (hNM he) (hNM hf) h
  · intro e he f hf h
    exact hM.2.2 (hNM he) (hNM hf) h


theorem matching_projections {L R : Type*} [DecidableEq L] [DecidableEq R] {E M : Finset (L × R)} (hM : MatchingProofs.IsMatching E M) : (M.image Prod.fst).card = M.card ∧ (M.image Prod.snd).card = M.card :=
by
  exact ⟨Finset.card_image_of_injOn hM.2.1, Finset.card_image_of_injOn hM.2.2⟩


theorem cover_monotone {L R : Type*} [DecidableEq L] [DecidableEq R] {E : Finset (L × R)} {CL DL : Finset L} {CR DR : Finset R} (hC : MatchingProofs.IsCover E CL CR) (hL : CL ⊆ DL) (hR : CR ⊆ DR) : MatchingProofs.IsCover E DL DR :=
by
  intro e he
  rcases hC e he with hl | hr
  · exact Or.inl (hL hl)
  · exact Or.inr (hR hr)


theorem weak_duality {L R : Type*} [DecidableEq L] [DecidableEq R] {E M : Finset (L × R)} {CL : Finset L} {CR : Finset R} (hM : MatchingProofs.IsMatching E M) (hC : MatchingProofs.IsCover E CL CR) : M.card ≤ CL.card + CR.card :=
by
  let ML := M.filter (fun e => e.1 ∈ CL)
  let MR := M.filter (fun e => e.1 ∉ CL)
  have hLI : Set.InjOn Prod.fst (↑ML : Set (L × R)) := by
    intro e he f hf h
    exact hM.2.1 (Finset.mem_filter.mp he).1 (Finset.mem_filter.mp hf).1 h
  have hRI : Set.InjOn Prod.snd (↑MR : Set (L × R)) := by
    intro e he f hf h
    exact hM.2.2 (Finset.mem_filter.mp he).1 (Finset.mem_filter.mp hf).1 h
  have hLS : ML.image Prod.fst ⊆ CL := by
    intro l hl
    rcases Finset.mem_image.mp hl with ⟨e, he, rfl⟩
    exact (Finset.mem_filter.mp he).2
  have hRS : MR.image Prod.snd ⊆ CR := by
    intro r hr
    rcases Finset.mem_image.mp hr with ⟨e, he, rfl⟩
    have heM := (Finset.mem_filter.mp he).1
    have heL := (Finset.mem_filter.mp he).2
    rcases hC e (hM.1 heM) with hl | hr
    · exact False.elim (heL hl)
    · exact hr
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


theorem equality_certificate {L R : Type*} [DecidableEq L] [DecidableEq R] {E M : Finset (L × R)} {CL : Finset L} {CR : Finset R} (hM : MatchingProofs.IsMatching E M) (hC : MatchingProofs.IsCover E CL CR) (heq : M.card = CL.card + CR.card) (hbound : ∀ (N : Finset (L × R)) (DL : Finset L) (DR : Finset R), MatchingProofs.IsMatching E N → MatchingProofs.IsCover E DL DR → N.card ≤ DL.card + DR.card) : MatchingProofs.IsMaximum E M ∧ MatchingProofs.IsMinimumCover E CL CR :=
by
  constructor
  · refine ⟨hM, ?_⟩
    intro N hN
    rw [heq]
    exact hbound N CL CR hN hC
  · refine ⟨hC, ?_⟩
    intro DL DR hD
    rw [← heq]
    exact hbound M DL DR hM hD


theorem disjoint_matching_union {L R : Type*} [DecidableEq L] [DecidableEq R] {E M N : Finset (L × R)} (hM : MatchingProofs.IsMatching E M) (hN : MatchingProofs.IsMatching E N) (hL : Disjoint (M.image Prod.fst) (N.image Prod.fst)) (hR : Disjoint (M.image Prod.snd) (N.image Prod.snd)) : MatchingProofs.IsMatching E (M ∪ N) :=
by
  refine ⟨?_, ?_, ?_⟩
  · intro e he
    rcases Finset.mem_union.mp he with hm | hn
    · exact hM.1 hm
    · exact hN.1 hn
  · intro e he f hf h
    rcases Finset.mem_union.mp he with he | he <;>
      rcases Finset.mem_union.mp hf with hf | hf
    · exact hM.2.1 he hf h
    · exact False.elim (Finset.disjoint_left.mp hL
        (Finset.mem_image.mpr ⟨e, he, rfl⟩)
        (Finset.mem_image.mpr ⟨f, hf, h.symm⟩))
    · exact False.elim (Finset.disjoint_left.mp hL
        (Finset.mem_image.mpr ⟨f, hf, rfl⟩)
        (Finset.mem_image.mpr ⟨e, he, h⟩))
    · exact hN.2.1 he hf h
  · intro e he f hf h
    rcases Finset.mem_union.mp he with he | he <;>
      rcases Finset.mem_union.mp hf with hf | hf
    · exact hM.2.2 he hf h
    · exact False.elim (Finset.disjoint_left.mp hR
        (Finset.mem_image.mpr ⟨e, he, rfl⟩)
        (Finset.mem_image.mpr ⟨f, hf, h.symm⟩))
    · exact False.elim (Finset.disjoint_left.mp hR
        (Finset.mem_image.mpr ⟨f, hf, rfl⟩)
        (Finset.mem_image.mpr ⟨e, he, h⟩))
    · exact hN.2.2 he hf h


theorem konig_single_edge {L R : Type*} [DecidableEq L] [DecidableEq R] (l : L) (r : R) : MatchingProofs.KonigGoal ({(l, r)} : Finset (L × R)) :=
by
  refine ⟨{(l, r)}, {l}, ∅, ?_, ?_, ?_⟩
  · refine ⟨Finset.Subset.refl _, ?_, ?_⟩
    · intro e he f hf _
      exact (Finset.mem_singleton.mp he).trans (Finset.mem_singleton.mp hf).symm
    · intro e he f hf _
      exact (Finset.mem_singleton.mp he).trans (Finset.mem_singleton.mp hf).symm
  · intro e he
    have h := Finset.mem_singleton.mp he
    subst e
    exact Or.inl (Finset.mem_singleton_self l)
  · simp


end MatchingProofs.Reference
