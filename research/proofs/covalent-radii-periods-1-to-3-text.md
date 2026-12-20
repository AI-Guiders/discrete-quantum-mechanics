---
type: Proof
title: "Вывод ковалентных радиусов первых трёх периодов и кратных связей"
description: "Вывод линейной шкалы радиусов по ядру N_phi = 13 и фактора кратности kappa_hex = sqrt(3)/2."
status: stable
tags: [proof, text-proof, chemistry, covalent-radius, dqm]
domain: chemistry
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/covalent-radii-periods-1-to-3.md"
file: "docs/ru/making-of/vol5-chemistry/ch03.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T22:05:00Z"
---

1. Базовый шаг $1s$-оболочки на ГЦК-решётке равен проекции вписанной сферы $r_{\mathrm{cov}}(\mathrm{H}) = \kappa\,a_0$ ($\kappa = 1/\sqrt{2}$), откуда равновесная длина связи $\mathrm{H}_2$ равна $R_e(\mathrm{H}_2) = 2\kappa\,a_0 = a_0/\kappa = \sqrt{2}\,a_0$.
2. Во $2$-м периоде ($Z \in \{4,\dots,9\}$) линейное сжатие $d$-мерной оболочки $13$-узловым ядром $N_\varphi = 13$ даёт $r_{\mathrm{cov}}^{(1)}(Z) = \bigl(d - \frac{2Z}{N_\varphi}\bigr)\kappa\,a_0 = \frac{39 - 2Z}{13}\kappa\,a_0$; добавление оболочки $3$-го периода ($Z_3 \in \{14,15,16\}$) сдвигает радиус на $12$-вершинный шаг $\frac{12}{13}\kappa\,a_0$.
3. Кратная связь ($b > 1$) реализуется в гексагональном срезе $\{111\}$ кубооктаэдра с геометрическим фактором $\kappa_{\mathrm{hex}} = \sqrt{3}/2$, откуда $r_{\mathrm{cov}}^{(b)}(Z) = \kappa_{\mathrm{hex}}^{b-1}\,r_{\mathrm{cov}}^{(1)}(Z)$.
