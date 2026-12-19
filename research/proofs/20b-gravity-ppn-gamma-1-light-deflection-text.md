---
type: Proof
title: "Текстовое доказательство gamma_PPN = 1 и отклонения света"
description: "Тензорное тождество кубооктаэдра sum e_i e_j = 4 delta_ij и равенство |h_rr| = |h_00|."
status: stable
tags: [proof, text-proof, gravity, ppn, light-deflection, dqm]
domain: gravity
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/20b-gravity-ppn-gamma-1-light-deflection.md"
file: "book/sources/chapters/06-si-sm.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T05:10:00Z"
---

1. На единичных направлениях $\hat e$ $12$-вершинной оболочки кубооктаэдра $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md), [07](../claims/07-cuboctahedron-laplacian-isotropy.md)) выполняется точное изотропное тензорное тождество:

    $$
    \sum_{e \in O_2(3)} (\hat e)_i(\hat e)_j = \frac{|O_2(3)|}{d}\,\delta_{ij} = \frac{12}{3}\,\delta_{ij} = d_{\mathrm{in}}(\square)\,\delta_{ij} = 4\,\delta_{ij}.
    $$

2. Подстановка статического изотропного профиля $\varepsilon_e = \varepsilon(R)$ в усреднённый по звезде тензор деформации даёт:

    $$
    h_{ij}^{(\mathrm{static})}(R) = \frac{2d}{|O_2(3)|}\sum_{e \in O_2(3)} \varepsilon_e\,(\hat e)_i(\hat e)_j = \frac{6}{12}\cdot 4\,\varepsilon(R)\,\delta_{ij} = +2\varepsilon(R)\,\delta_{ij}.
    $$

3. Поскольку временно́е замедление такта равно $h_{00}(R) = -2\varepsilon(R)$, их отношение даёт $\gamma_{\mathrm{PPN}} = h_{rr}/|h_{00}| = 1$, а множитель $(1 + \gamma_{\mathrm{PPN}}) \cdot 2 = 4 = d_{\mathrm{in}}(\square)$ даёт точный эйнштейновский угол отклонения $4GM/(c^2 b)$.
