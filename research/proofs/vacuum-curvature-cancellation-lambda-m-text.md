---
type: Proof
title: "Вывод нулевой вакуумной кривизны Lambda_M = 0"
description: "Пошаговый вывод зануления относительной деформации рёбер, плоского угла граней и дефицита угла Редже в однородном вакууме на полу A_5."
status: stable
tags: [proof, text-proof, gravity, cosmological-constant, dqm]
domain: gravity
sort: M
osn_kind: Proof
kind: Text
proves: "claims/vacuum-curvature-cancellation-lambda-m.md"
file: "docs/ru/making-of/vol2-floors/ch02.md"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2027-01-01T11:30:00Z"
---

1. **Однородный фон (пола $A_5$):** в отсутствие возбуждений и градиентов плотности все рёбра решётки $O_2(3)$ несут одну и ту же вакуумную плотность $\rho_e \equiv \rho_{\mathrm{vac}} > 0$.
2. **Зануление относительной деформации:** эффективная относительная деформация каждого ребра определяется отклонением от вакуумного фона:
   $$\varepsilon_e = \frac{\rho_e - \rho_{\mathrm{vac}}}{\rho_{\mathrm{vac}}} = \frac{\rho_{\mathrm{vac}} - \rho_{\mathrm{vac}}}{\rho_{\mathrm{vac}}} = 0.$$
3. **Зануление дефицита угла Редже:** при $\varepsilon_e \equiv 0$ все эффективные длины рёбер равны базовому шагу $a$, поэтому локальная симметрия плоского замощения не нарушена: сумма двугранных углов вокруг каждого ребра/вершины (шарнира $c$) в точности равна полному углу $2\pi$, т. е.
   $$\delta_c = 2\pi - \sum_{f \ni c} \theta_{c, f} = 0.$$
4. **Следствие:** поскольку дискретный вклад космологической постоянной $\Lambda_{\mathcal{M}}$ пропорционален плотности дефицита угла $\delta_c$, ненулевой однородный вакуумный пол $\rho_{\mathrm{vac}}$ не порождает кривизны и даёт $\Lambda_{\mathcal{M}} \equiv 0$ (гравитируют только *отклонения* от фона $\rho_e - \rho_{\mathrm{vac}}$).
