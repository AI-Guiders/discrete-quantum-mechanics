---
type: Claim
title: "20a. Гравитация как упругая деформация океана и дискретный тензор Эйнштейна"
description: "Гравитация не является пятым полем в сорте M, а возникает как упругая деформация плотности кипящего океана eps_e = (rho_e - rho_vac)/rho_vac с угловым шаблоном Редже на гранях K_3."
status: stable
tags: [claim, theorem, gravity, regge-calculus, einstein-tensor, dqm]
domain: gravity
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/09a-a5-vacuum-floor.md
  - claims/17a-c13-clique-atlas-k4-k5.md
  - claims/18b-planck-si-bridge.md
  - operators/measurement-operator-bn.md
book_ref: "book/sources/chapters/06-si-sm.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T00:35:00Z"
---

# 20a. Гравитация как упругая деформация океана и шаблон Редже

## Утверждение

В сорте $\mathcal{M}$ гравитация не является самостоятельным пятым квантовым полем: она представляет собой макроскопическую упругую деформацию $\varepsilon_e = (\rho_e - \rho_{\mathrm{vac}})/\rho_{\mathrm{vac}}$ плотности кипящего океана ($A_5$, [09a](09a-a5-vacuum-floor.md)) вокруг массивных узлов с $G = \ell_P c^2 / m_P = \kappa\,dh\,c^2 / m_{\arg}$. На треугольных гранях $K_3$ малая деформация рёбер $\ell_a = \ell_P(1 + \varepsilon_a)$ задаёт угловой шаблон Редже:

$$
\theta_f^{(c)} = \frac{\pi}{d} + \frac{\kappa^2}{\kappa_{\mathrm{hex}}}\bigl(2\varepsilon_c - \varepsilon_a - \varepsilon_b\bigr) + O(\varepsilon^2),
$$

где дефицит угла $\delta_c = 2\pi - \sum_{f \ni c} \theta_f^{(c)}$ в сорте $\mathcal{T}$ порождает дискретный тензор Эйнштейна $G_{\mu\nu} = 8\pi\ell_P^2 T_{\mu\nu}$.

## Вывод (`TextProof`, по `06-si-sm.tex`)

1. В $d = 3$ невозмущённая равносторонняя грань $K_3$ кубооктаэдра $O_2(3)$ имеет внутренний угол $\pi/3 = \pi/d$.
2. Линейное варьирование длин рёбер $\ell_a = \ell_P(1 + \varepsilon_a)$ по закону косинусов даёт угловую поправку $\frac{\kappa^2}{\kappa_{\mathrm{hex}}}(2\varepsilon_c - \varepsilon_a - \varepsilon_b)$, где $\kappa^2/\kappa_{\mathrm{hex}} = \frac{1/2}{\sqrt{3}/2} = \frac{1}{\sqrt{3}}$.
3. Суммирование дефицитов угла $\delta_c = 2\pi - \sum_{f \ni c}\theta_f^{(c)}$ по всем граням, сходящимся на ребре $c$, воспроизводит дискретную кривизну Редже и уравнения Эйнштейна при макроосреднении $\mathcal{B}_N$ ([18b](18b-planck-si-bridge.md)).
