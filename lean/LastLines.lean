import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LastLines

theorem shiftWeight (m B S u v : ℝ) :
    (m+S+u)+(m+B-1+S+v)-(2*m+B-1)=2*S+u+v := by ring

theorem axisSum (e h : ℝ) :
    h*(h-1)/2+e*h = ((e+h)*(e+h-1)-e*(e-1))/2 := by ring

theorem change (K S u v : ℝ) :
    3*K-2*S-u-v-(K+v-u)=2*(K-S-v) := by ring

theorem displacement (K u v : ℕ) (hu : u ≤ K) :
    u ≤ K+v := by omega

theorem offsetBound (d h s : ℝ) (hd : 0 ≤ d)
    (ht : (d+1)*(d+2)/2 ≤ h+s*(d+1)) (hs : 4*s ≤ d) :
    d^2 ≤ 4*h := by
  nlinarith [mul_le_mul_of_nonneg_right hs (show 0 ≤ d+1 by linarith)]

theorem pairGap (W h R P : ℝ) (hw : 1 ≤ W)
    (hh : 3*W ≤ h) (hr : (W-1)*(h-W) ≤ R) (hp : 2*P ≤ h*(W-1)) :
    4*P ≤ 3*R := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hw) (sub_nonneg.mpr hh)]

theorem project (h L a s : ℝ) (hs : 0 ≤ s) (hh : 72*(s+1) < h)
    (hl : h ≤ 3*L) (ha : min a (L/2)+1 ≤ s+6) : h/4 ≤ L-a := by
  rcases le_total a (L/2) with g | g
  · rw [min_eq_left g] at ha
    linarith
  · rw [min_eq_right g] at ha
    linarith

theorem projectionCount (h W : ℝ) (hw : 0 < W) (hL : h ≤ 3*W) :
    2*h/W ≤ 6 := by
  apply (div_le_iff₀ hw).mpr
  linarith

theorem decrement (L h : ℝ) (hL : h/4 ≤ L) : h-L ≤ (3/4)*h := by linarith

theorem geometric (u : ℕ → ℝ) (h : ∀ i, u (i+1) ≤ (3/4)*u i) (n : ℕ) :
    u n ≤ (3/4)^n*u 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ]
    have g := mul_le_mul_of_nonneg_left ih (show (0:ℝ) ≤ 3/4 by norm_num)
    linarith [h n]

theorem parallel (L D s : ℕ) (hl : D+s+1<L) :
    D < L-1-s := by omega

theorem localSlope (w B c H : ℝ) (hw : 0 ≤ w) (hc : -H ≤ c) :
    -B-2*H ≤ -B+2*w+2*c := by linarith

theorem residual (B w v c : ℝ) :
    (-B*w+w^2+2*c*w)-(-B*v+v^2+2*c*v)=(w-v)*(-B+w+v+2*c) := by ring

theorem factor (a b k : ℝ) :
    (1-a)*k+(1-b)*k=(2-a-b)*k := by ring

end LastLines

#print axioms LastLines.shiftWeight
#print axioms LastLines.axisSum
#print axioms LastLines.change
#print axioms LastLines.displacement
#print axioms LastLines.offsetBound
#print axioms LastLines.pairGap
#print axioms LastLines.project
#print axioms LastLines.projectionCount
#print axioms LastLines.decrement
#print axioms LastLines.geometric
#print axioms LastLines.parallel
#print axioms LastLines.localSlope
#print axioms LastLines.residual
#print axioms LastLines.factor
