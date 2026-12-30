---
type: Claim
title: "Спектральная необратимость B_N и пятичастная классификация обратного оператора"
description: "Оператор макроизмерения B_N = K^(2N) на O_2(3) является самосопряжённым неотрицательным сжатием с инвариантным ядром ker B_N = ker K (не зависящим от N >= 1) и полугруппой B_{N+M} = B_M o B_N; пять смыслов обращения разделяют несуществующий B_N^-1, сопряжённый B_N^* = B_N, псевдообратный B_N^+ (усиление шума 9^N), регуляризованный R_{lambda,N} (равномерная оценка AM-GM) и проектор потери Pi_{lambda,N}."
status: stable
tags: [claim, theorem, measurement, inverse, regularization, kernel, semigroup, dqm]
domain: model-theory
sort: M->T
osn_kind: Theorem
depends_on:
  - operators/measurement-operator-bn.md
  - claims/14-measurement-commutativity-bn.md
  - claims/13-bijection-and-poincare-recurrence.md
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2026-12-30T12:00:00Z"
---

# Спектральная необратимость $\mathcal{B}_N$ и пятичастная классификация обратного оператора

## Утверждение

Оператор макроизмерения $\mathcal{B}_N = \mathcal{K}^{2N}$ ([оператор $\mathcal{B}_N$](../operators/measurement-operator-bn.md)) на координационной оболочке $O_2(3)$ имеет в Фурье-представлении символ
$$
\hat{K}(k) = \frac{\cos k_x \cos k_y + \cos k_y \cos k_z + \cos k_z \cos k_x}{3} \in \left[-\tfrac{1}{3},\, 1\right], \qquad \widehat{W}_N(k) = \hat{K}(k)^{2N} \in [0, 1].
$$

При любом конечном разрешении $N \ge 1$ выполняются:

1. **Самосопряжённое сжатие и полугруппа:** $0 \le \widehat{W}_N(k) \le 1$, $\mathcal{B}_N^* = \mathcal{B}_N$ и $\mathcal{B}_{N+M} = \mathcal{B}_M \circ \mathcal{B}_N$.
2. **Инвариантность точного ядра:** $\ker \mathcal{B}_N = \ker \mathcal{K}$ не зависит от $N \ge 1$ и содержит всю нулевую линию $k = (\pi/2, \pi/2, k_z)$ (на кубической сетке $\mathbb{Z}^3$ мода $(\pi,\pi,\pi)$ также даёт $\hat{K} = +1$ из-за развязки чётной и нечётной подрешёток).
3. **Пять неэквивалентных смыслов «обратного к $\mathcal{B}_N$»:**
   - **Точный обратный $\mathcal{B}_N^{-1}$** не существует ни при каком $N \ge 1$ ($\ker \mathcal{K} \ne \{0\}$).
   - **Сопряжённый $\mathcal{B}_N^*$** совпадает с $\mathcal{B}_N$ (симметричное ядро), т. е. снова сглаживает.
   - **Псевдообратный Мура–Пенроуза $\mathcal{B}_N^+$** на точных данных даёт ортогональное расщепление энергии $\|P_{\mathrm{vis}} F\|^2 + \|P_{\ker} F\|^2 = \|F\|^2$, но на угловой моде $k = (\pi, 0, 0)$ ($\hat{K} = -1/3$) усиливает погрешность ровно в $9^N$ раз.
   - **Регуляризованный обратный (Тихонова / Винера)** $\mathcal{R}_{\lambda,N} = (\mathcal{B}_N^2 + \lambda I)^{-1}\mathcal{B}_N$ ($\lambda = \lambda_n / \lambda_d > 0$) равномерно устойчив по AM–GM ($4 A B \le (A + B)^2$ для $A = \lambda_d w^2, B = \lambda_n d^2$) без взрыва при любых $N$ и $w$.
   - **Проектор потери** $\Pi_{\lambda,N} = I - \mathcal{R}_{\lambda,N}\mathcal{B}_N$ образует точное разбиение единицы с разрешённой долей, равен $1$ на $\ker \mathcal{K}$ и монотонно растёт при ослаблении моды ($w_1 \le w_2 \implies \Pi(w_2) \le \Pi(w_1)$).
4. **Относительная деконволюция (лестница масштабов):** переход от $\mathcal{B}_{N+M}$ к $\mathcal{B}_N$ обращает только $\mathcal{B}_M$, и при $N \ge 1$ выполняется $9^M < 9^{N+M}$.

*(Область формализации в Lean 4: точные целочисленные числители/знаменатели символа $\hat{K}$ и $\widehat{W}_N$, дискретный куб $\{-1,0,1\}^3$, конечный спектр мод; переход к непрерывному $\mathbb{R}$-интегралу и $\Delta S_{\mathcal{T}} \ge 0$ остаётся на уровне текстового и численного обоснования.)*
