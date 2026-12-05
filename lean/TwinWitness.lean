import Mathlib

/-! twin_v1 release (QMEREO), finite-number steps of PAPER.md.
Sec. 3.4 Theorem 3(iii) witness (PROOF-MIRROR.md Thm ARROW proof (iii)): with rho_1 = diag(x, y), x = a^2, y = b^2,
x' = 2ab m, y' = -2ab m (m = Im <00..0|H|110..0>), dQ_1/ds = 2 x x' + 2 y y' = 4ab(a^2 - b^2) m, equal to 24 at
a = 2, b = 1, m = 1; |psi|^2 = a^2 + b^2 = 5 and the quartic scales by |psi|^4 = 25.
Sec. 5 Proposition: the final combination of multinomial coefficients d - d + 2 d(d-1) = 2d(d-1), values 4..60.
Sec. 3.5 counts: 2D + 1 = 19 and D + 1 = 10 for D = 9; 35 = C(7, 4). -/

theorem twin_rate_formula (a b m : ℝ) :
    2 * a ^ 2 * (2 * a * b * m) + 2 * b ^ 2 * (-(2 * a * b * m)) = 4 * a * b * (a ^ 2 - b ^ 2) * m := by
  ring

theorem twin_witness_value : (4 : ℝ) * 2 * 1 * ((2:ℝ) ^ 2 - 1 ^ 2) * 1 = 24 := by norm_num

theorem twin_witness_norm : ((2:ℝ) ^ 2 + 1 ^ 2) = 5 ∧ ((2:ℝ) ^ 2 + 1 ^ 2) ^ 2 = 25 := by norm_num

theorem stray_coeff_combination (d : ℤ) : d * 1 + (-1) * d + 2 * (d * (d - 1)) = 2 * d * (d - 1) := by ring

theorem stray_values :
    2 * 2 * (2 - 1) = 4 ∧ 2 * 3 * (3 - 1) = 12 ∧ 2 * 4 * (4 - 1) = 24 ∧ 2 * 5 * (5 - 1) = 40 ∧
    2 * 6 * (6 - 1) = 60 := by norm_num

theorem two_qubit_counts : 2 * 9 + 1 = 19 ∧ 9 + 1 = 10 ∧ Nat.choose 7 4 = 35 := by
  refine ⟨by norm_num, by norm_num, rfl⟩
