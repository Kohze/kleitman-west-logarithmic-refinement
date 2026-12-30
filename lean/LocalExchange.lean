import Mathlib.Basic.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Sum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LocalExchange

-- Conditional counting lemma. The paper constructs one direct or
-- one middle record per incidence, recovering both endpoints.
theorem records {E D W : Type} [Fintype E] [Fintype D]
    (r l j b H : ℕ) (ends : E → W × W) (distinct : Function.Injective ends)
    (direct : D → Fin r → Fin l → Fin (2*H+1) → W × W)
    (middle : D → Fin j → Fin b → Fin (2*H+1) → W × W)
    (recover : ∀ i, (∃ d a p t, direct d a p t = ends i) ∨
                     (∃ d a p t, middle d a p t = ends i)) :
    Fintype.card E ≤ (r*l+j*b)*(2*H+1)*Fintype.card D := by
  let T := (D × Fin r × Fin l × Fin (2*H+1)) ⊕ (D × Fin j × Fin b × Fin (2*H+1))
  let dec : T → W × W := Sum.elim
    (fun x => direct x.1 x.2.1 x.2.2.1 x.2.2.2)
    (fun x => middle x.1 x.2.1 x.2.2.1 x.2.2.2)
  have ex : ∀ i, ∃ t : T, dec t = ends i := by
    intro i
    rcases recover i with ⟨d,a,p,t,h⟩ | ⟨d,a,p,t,h⟩
    · exact ⟨.inl (d,a,p,t), h⟩
    · exact ⟨.inr (d,a,p,t), h⟩
  let enc := fun i => Classical.choose (ex i)
  have hinj : Function.Injective enc := by
    intro i i' h
    apply distinct
    exact (Classical.choose_spec (ex i)).symm.trans
      ((congrArg dec h).trans (Classical.choose_spec (ex i')))
  calc
    Fintype.card E ≤ Fintype.card T := Fintype.card_le_of_injective enc hinj
    _ = _ := by simp only [T, Fintype.card_sum, Fintype.card_prod, Fintype.card_fin]; ring

theorem dualContribution (d c w : ℝ) :
    2*(d-w)-(2*d-c)=c-2*w := by ring

theorem cellMean (m j u v du dv x : ℝ) :
    2*(m+x+j*(u+du))+j*((v+dv)-(u+du))-(2*m+j*(u+v))=
      2*x+j*(du+dv) := by ring

theorem price (ds du dv j E : ℝ)
    (h : 2*ds+j*(du+dv) ≤ j*|dv-du|+2*E) :
    ds+j*min du dv ≤ E := by
  rcases le_total du dv with a | a
  · rw [min_eq_left a]
    rw [abs_of_nonneg (sub_nonneg.mpr a)] at h
    linarith
  · rw [min_eq_right a]
    rw [abs_of_nonpos (sub_nonpos.mpr a)] at h
    linarith

theorem axis (K S u v j : ℝ) (hu : u ≤ K) (hv : 0 ≤ v) :
    K-S+j*min (K-u) (0-v)=K-S-j*v := by
  rw [min_eq_right (by linarith : 0-v ≤ K-u)]
  ring

theorem smallLines (j w h : ℝ) (hw : 1 ≤ w) (hj : 0 ≤ j)
    (hs : 4*(j+1)*w ≤ h) :
    2*j*(w*(w-1)) ≤ (w-1)*(h-w) := by
  have g : 0 ≤ h-w-2*j*w := by nlinarith
  nlinarith [mul_nonneg (sub_nonneg.mpr hw) g]

theorem nearLongest (W C s d t : ℕ) (h1 : C+s+d < W)
    (h2 : W ≤ t+s) : d < t-C := by omega

theorem capTransfer (a b t : ℝ) (ha : b ≤ a) (ht : 0 < t) :
    a^2+b^2 < (a+t)^2+(b-t)^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ha) ht.le]

theorem packingContradiction (S u v j : ℝ) (hj : 0 ≤ j)
    (hu : 0 ≤ u) (hv : 0 ≤ v) (hs : 0 < S) :
    0 < S+j*min u v := by
  exact add_pos_of_pos_of_nonneg hs (mul_nonneg hj (le_min hu hv))

theorem finalAbsorption (h d A : ℝ) (hh : 0 < h)
    (g : (h-d-1)*d ≤ A*h+h*d/4) (hd : 4*(d+1) ≤ h) (h0 : 0 ≤ d) :
    d ≤ 2*A := by
  apply le_of_mul_le_mul_left _ hh
  nlinarith [mul_le_mul_of_nonneg_right hd h0]

end LocalExchange

#print axioms LocalExchange.records
#print axioms LocalExchange.dualContribution
#print axioms LocalExchange.cellMean
#print axioms LocalExchange.price
#print axioms LocalExchange.axis
#print axioms LocalExchange.smallLines
#print axioms LocalExchange.nearLongest
#print axioms LocalExchange.capTransfer
#print axioms LocalExchange.packingContradiction
#print axioms LocalExchange.finalAbsorption