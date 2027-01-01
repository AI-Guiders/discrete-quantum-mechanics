---
type: Proof
title: "Вывод замка делимости Гейзенберга на d = 3"
description: "Пошаговая проверка делимости (2^{1+2^d} + 1 + 2d(d-1) + 2^d) mod (1 + 2d(d-1)) на всём диапазоне 2 <= d <= 7 (по lean/MtCarrier/Spec.lean:101,325) и выделение единственного корня d = 3 с частным 41."
status: stable
tags: [proof, text-proof, foundations, heisenberg-lock, d3, dqm]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/heisenberg-divisibility-lock-d3.md"
file: "lean/MtCarrier/Spec.lean"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2027-01-01T16:15:00Z"
---

1. **Точные определения из `lean/MtCarrier/Spec.lean` (строки 86–101, 325):**
   $$N_\varphi(d) = 1 + 2d(d - 1), \qquad |\triangle(d)| = 2^d, \qquad N_{\mathrm{ring}}(d) = 2^{1 + 2^d}.$$
   Условие замка: $\bigl(N_{\mathrm{ring}}(d) + N_\varphi(d) + |\triangle(d)|\bigr) \bmod N_\varphi(d) = 0$.
   *(Замечание: ранее в карточке было ошибочно указано $2^{d^2}$ вместо $2^{1+2^d}$, из-за чего при $d=2, 6$ возникали ложные остатки `0`; исправлено по `Spec.lean:101`.)*
2. **Прямая проверка для $d = 3$:**
   - $N_\varphi(3) = 1 + 2 \cdot 3 \cdot 2 = 13$, $|\triangle(3)| = 2^3 = 8$, $N_{\mathrm{ring}}(3) = 2^{1 + 8} = 2^9 = 512$;
   - $512 + 13 + 8 = 533 = 13 \cdot 41$, остаток **`0`**, точное частное $\Delta\varphi_{\mathrm{disc}}(3) = 41$.
3. **Прямая проверка остатков для $d \in \{2, 4, 5, 6, 7\}$:**
   - $d = 2$: $N_\varphi = 5$, $N_{\mathrm{ring}} = 2^5 = 32$, $(32 + 5 + 4) \bmod 5 = 41 \bmod 5 = 1 \ne 0$;
   - $d = 4$: $N_\varphi = 25$, $N_{\mathrm{ring}} = 2^{17}$, остаток $= 13 \ne 0$;
   - $d = 5$: $N_\varphi = 41$, $N_{\mathrm{ring}} = 2^{33}$, остаток $= 24 \ne 0$;
   - $d = 6$: $N_\varphi = 61$, $N_{\mathrm{ring}} = 2^{65}$, остаток $= 35 \ne 0$;
   - $d = 7$: $N_\varphi = 85$, $N_{\mathrm{ring}} = 2^{129}$, остаток $= 45 \ne 0$.
4. **Вывод:** на диапазоне $2 \le d \le 7$ замок делимости Гейзенберга выполняется тогда и только тогда, когда $d = 3$ ($\Delta\varphi_{\mathrm{disc}} = 41$). Машинная проверка: `heisenberg_divisibility_lock_unique_d3_up_to_8` в `lean/MtCarrier/Spec.lean`.
