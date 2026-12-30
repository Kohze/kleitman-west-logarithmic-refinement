import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FinitePacking

noncomputable def pairs (w : ℝ) : ℝ := w*(w-1)/2

theorem transfer (a b t : ℝ) :
    pairs (a+t)+pairs (b-t)-pairs a-pairs b = t*(a-b)+t^2 := by
  unfold pairs
  ring

theorem gain (a b t : ℝ) (hab : b ≤ a) (ht : 0 ≤ t) :
    t^2 ≤ pairs (a+t)+pairs (b-t)-pairs a-pairs b := by
  rw [transfer]
  linarith [mul_nonneg ht (sub_nonneg.mpr hab)]

theorem packing (ds du dv j E g : ℝ) (hj : 0 ≤ j) (he : 0 ≤ E)
    (hs : g-E ≤ ds) (hu : -E ≤ du) (hv : 0 ≤ dv) :
    g-(1+j)*E ≤ ds+j*min du dv := by
  have h : -E ≤ min du dv := le_min hu (by linarith)
  linarith [mul_le_mul_of_nonneg_left h hj]

-- A growth step, with a = 1/(4K). The conclusion is cross-multiplied.
theorem growth (a h next c cap : ℝ)
    (ha : 0 ≤ a) (hh : 0 ≤ h) (hc : 0 ≤ c)
    (loss : next ≤ (1-2*a)*h) (ret : (1-a)*c ≤ cap) :
    (1+a)*c*next ≤ cap*h := by
  have h1 := mul_le_mul_of_nonneg_left loss
    (mul_nonneg (show 0 ≤ 1+a by linarith) hc)
  have h2 := mul_le_mul_of_nonneg_right ret hh
  linarith [mul_nonneg (sq_nonneg a) (mul_nonneg hc hh)]

theorem iterates (r : ℕ → ℝ) (a b : ℝ) (n : ℕ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (initial : b ≤ r 0)
    (step : ∀ i < n, (1+a)*r i ≤ r (i+1)) :
    (1+n*a)*b ≤ r n := by
  induction n with
  | zero => simpa using initial
  | succ n ih =>
    have prev := ih (fun i hi => step i (Nat.lt_succ_of_lt hi))
    have h := mul_le_mul_of_nonneg_left prev (show 0 ≤ 1+a by linarith)
    have hn : (0 : ℝ) ≤ n := Nat.cast_nonneg n
    rw [Nat.cast_succ]
    linarith [step n (Nat.lt_succ_self n),
      mul_nonneg hn (mul_nonneg (sq_nonneg a) hb)]

theorem stop (K a b r : ℝ) (h : 0 < K)
    (ha : 4*K*a=1) (hb : 2*K*b=1)
    (lower : (1+8*K^2*a)*b ≤ r) : 1 ≤ r := by
  have hp : 0 ≤ b := by
    by_contra bad
    linarith [mul_neg_of_pos_of_neg h (lt_of_not_ge bad)]
  linarith [congrArg (fun x : ℝ => x*(2*K*b)) ha]

#print axioms transfer
#print axioms gain
#print axioms packing
#print axioms growth
#print axioms iterates
#print axioms stop

end FinitePacking
