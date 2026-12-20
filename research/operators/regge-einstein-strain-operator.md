---
type: Operator
title: "Оператор упругой деформации и дискретной кривизны Редже–Эйнштейна"
description: "Оператор звёздного тензора упругой деформации h_ij на O_2(3) и углового дефицита Редже delta_c на треугольных гранях K_3, порождающий в пределе B_N тензор Эйнштейна G_mu_nu."
status: stable
tags: [operator, regge-calculus, strain-tensor, einstein-tensor, gravity, o2-3, dqm]
domain: gravity
sort: M|T
osn_kind: Operator
signature: "C^1(Lambda_FCC) -> Sym^2(R^3) x C^2(K_3)"
depends_on:
  - definitions/two-sorted-maltsev-model.md
  - definitions/cuboctahedron-o2-3.md
  - claims/09a-a5-vacuum-floor.md
  - claims/17a-c13-clique-atlas-k4-k5.md
file:
  - "lean/MtCarrier/MechanicsElasticity.lean"
  - "book/sources/chapters/06-si-sm.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-argon
  at: "2026-12-20T13:00:00Z"
---

# Оператор упругой деформации и кривизны Редже–Эйнштейна

**Оператор упругой деформации и дискретной кривизны Редже–Эйнштейна** переводит поле относительной рёберной деформации плотности океана $\varepsilon_e = (\rho_e - \rho_{\mathrm{vac}})/\rho_{\mathrm{vac}}$ ([09a](../claims/09a-a5-vacuum-floor.md)) на звезде $O_2(3)$ и треугольных кликах $K_3$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md)) в симметричный тензор деформации и угловой дефицит кривизны.

## Двухступенчатое действие в сорте $\mathcal{M}$ и предел $\mathcal{T}$

1. **Звёздный тензор упругой деформации $h_{ij}$ на $O_2(3)$:** по $12$ направлениям $\mathbf{e} \in O_2(3)$ формирует симметричный $3 \times 3$ тензор ($h_{ij} = h_{ji}$, $6 = |\square|$ компонент):

    $$
    h_{ij}(x) := \frac{1}{4} \sum_{\mathbf{e} \in O_2(3)} \varepsilon_{x,\,x+\mathbf{e}}\, e_i e_j.
    $$

2. **Оператор углового дефицита Редже на кликах $K_3$:** линейная вариация внутренних углов треугольной грани $f = (a, b, c) \in K_3$ с длинами рёбер $\ell_e = \ell_P(1 + \varepsilon_e)$ задаёт дефицит угла $\delta_c$ вокруг ребра $c$:

    $$
    \Delta\theta_f^{(c)}(\varepsilon) = \frac{\kappa^2}{\kappa_{\mathrm{hex}}}\bigl(2\varepsilon_c - \varepsilon_a - \varepsilon_b\bigr), \qquad
    \delta_c(\varepsilon) = 2\pi - \sum_{f \ni c} \left(\frac{\pi}{3} + \Delta\theta_f^{(c)}(\varepsilon)\right).
    $$

3. **Проекция в сорт $\mathcal{T}$:** под действием макроосреднения вариация суммы $\sum_c \ell_c \delta_c$ по деформациям рёбер переходит в дифференциальный оператор Эйнштейна $G_{\mu\nu} = R_{\mu\nu} - \frac{1}{2} R g_{\mu\nu}$.
