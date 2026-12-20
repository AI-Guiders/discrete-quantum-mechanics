---
type: Proof
title: "Вывод диофантова отбора полимерных хребтов Z_1 + Z_2 = 13"
description: "Проверка целочисленности отношения (r_cov(Z_1) + r_cov(Z_2)) / r_cov(H) в канале □_6."
status: stable
tags: [proof, text-proof, chemistry, diophantine, peptide-backbone, dqm]
domain: chemistry
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/peptide-backbone-diophantine-13.md"
file: "docs/ru/making-of/vol5-chemistry/ch04.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T22:05:00Z"
---

Подставляя формулу ординарного радиуса из [теоремы о ковалентных радиусах](../claims/covalent-radii-periods-1-to-3.md) для пары элементов $2$-го периода ($Z_1, Z_2 \in \{5,\dots,8\}$), получаем:

$$
\frac{r_{\mathrm{cov}}^{(1)}(Z_1) + r_{\mathrm{cov}}^{(1)}(Z_2)}{r_{\mathrm{cov}}(\mathrm{H})} = \frac{39 - 2Z_1}{13} + \frac{39 - 2Z_2}{13} = 6 - \frac{2(Z_1 + Z_2)}{13}.
$$

Так как $\gcd(2, 13) = 1$ и $10 \le Z_1 + Z_2 \le 16$, дробь $\frac{2(Z_1+Z_2)}{13}$ целая тогда и только тогда, когда $Z_1 + Z_2 = 13$, что выделяет пары $\mathrm{C\text{--}N}$ ($6+7=13$) и $\mathrm{B\text{--}O}$ ($5+8=13$).
