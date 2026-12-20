---
type: Claim
title: "07b. Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)"
description: "Для кубооктаэдра O_2(3) с вершинами на радиусе R_out = sqrt(2) вписанная по квадратным граням сфера имеет R_in = 1, kappa = R_in/R_out = 1/sqrt(2) и отношение площадей eta_surf = pi / (3 + sqrt(3))."
status: stable
tags: [claim, lemma, cuboctahedron, geometry, kappa, surface-factor, dqm]
domain: foundations
sort: M
osn_kind: Lemma
depends_on:
  - definitions/cuboctahedron-o2-3.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T08:25:00Z"
---

# 07b. Лемма: сферические инварианты и фактор поверхности $O_2(3)$

## Утверждение

Для стандартного кубооктаэдра $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md)) с $12$ вершинами $\{(\pm 1, \pm 1, 0), (\pm 1, 0, \pm 1), (0, \pm 1, \pm 1)\}$:

1. радиус описанной сферы равен $R_{\mathrm{out}} = \sqrt{2}$, длина ребра равна $a = \sqrt{2}$, а радиус вписанной сферы (касающейся $6$ квадратных граней) равен $R_{\mathrm{in}} = 1$, откуда геометрическое отношение сфер равно

    $$
    \kappa := \frac{R_{\mathrm{in}}}{R_{\mathrm{out}}} = \frac{1}{\sqrt{2}};
    $$

2. отношение площади вписанной сферы $4\pi R_{\mathrm{in}}^2$ к полной площади $14$ граней ($6\square \cup 8\triangle$) кубооктаэдра равно

    $$
    \eta_{\mathrm{surf}} := \frac{4\pi R_{\mathrm{in}}^2}{A_{\mathrm{cuboct}}} = \frac{\pi}{d + \sqrt{d}} = \frac{\pi}{3 + \sqrt{3}} = \frac{(3 - \sqrt{3})\pi}{6}.
    $$
