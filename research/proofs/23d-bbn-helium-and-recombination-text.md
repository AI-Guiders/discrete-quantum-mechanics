---
type: Proof
title: Вывод первичного гелия Y_p = 51/208 и рекомбинации 3/160
description: "Подстановка инвариантов d_in(square) = 4, N_phi = 13, d_out(E) = 5, |triangle| = 8 в замкнутые рациональные операторы BBN и рекомбинации."
tags:
  - proof
  - text-proof
  - cosmology
  - bbn
  - helium
  - recombination
  - dqm
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T17:05:00Z"
status: draft
domain: cosmology
sort: "M->T"
osn_kind: Proof
kind: Text
proves: next-steps/23d-bbn-helium-and-recombination.md
file: lean/MtCarrier/ContinuumPhysics.lean
language: ru-RU
---

На однотактовом кластере $\mathcal{C}_{13}$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md)) с $d = 3$, $d_{\mathrm{in}}(\square) = 4$, $d_{\mathrm{out}}(E) = 5$, $|\triangle| = 8$ и $N_\varphi = 13$ нулевое приближение массовой доли гелия-4 ($2n / (2n + 14p)$ при отношении $n/p \to 1/7$) равно $Y_p^{(0)} = 1 / d_{\mathrm{in}}(\square) = 1/4 = 52/208$.

Учёт поправки на одно состояние в полном квадратно-кластерном объёме $d_{\mathrm{in}}(\square)^2 N_\varphi = 16 \cdot 13 = 208$ даёт несократимую дробь:

$$
Y_p = \frac{4 \cdot 13 - 1}{16 \cdot 13} = \frac{51}{208} \approx 0{,}24519 \quad (\text{PDG/Planck: } 0{,}245 \pm 0{,}003).
$$

Отношение температуры рекомбинации $\Theta_{\mathrm{rec}}$ к энергии Ридберга $E_{\mathrm{Ry}}$ выражается как $d$ к числу каналов $d_{\mathrm{in}}(\square)\,d_{\mathrm{out}}(E)\,|\triangle| = 4 \cdot 5 \cdot 8 = 160$:

$$
\frac{\Theta_{\mathrm{rec}}}{E_{\mathrm{Ry}}} = \frac{3}{160} = 0{,}01875.
$$
