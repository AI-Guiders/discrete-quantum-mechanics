---
type: Definition
title: "Световой конус (сорт M)"
description: "Множество узлов-событий ГЦК-решётки с расстоянием Кэли d_FCC(x_0, x) <= |t - t_0| (предельная скорость 1 ребро O_2(3) за такт)."
status: stable
tags: [definition, light-cone, causality, sort-m, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Definition
entity: "entities/light-cone.md"
depends_on:
  - definitions/cuboctahedron-o2-3.md
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T19:15:00Z"
---

# Световой конус (сорт $\mathcal{M}$)

**Световой конус в сорте $\mathcal{M}$** — множество событий дискретного пространства-времени $\Lambda_{\mathrm{FCC}} \times \mathbb{Z}$, причинно достижимых из $(x_0, t_0)$ при элементарном шаге в $1$ ребро координационной оболочки $O_2(3)$ ([определение](cuboctahedron-o2-3.md)) за такт:

$$
\mathcal{C}^\pm_{\mathcal{M}}(x_0, t_0) = \bigl\{\, (x, t) \in \Lambda_{\mathrm{FCC}} \times \mathbb{Z} \;\big|\; \pm(t - t_0) \ge 0,\;\; d_{\mathrm{FCC}}(x_0, x) \le |t - t_0| \,\bigr\},
$$

где $d_{\mathrm{FCC}}$ — метрика Кэли на ГЦК-решётке с порождающим множеством $O_2(3)$:

$$
d_{\mathrm{FCC}}(x_0, x) = \max\!\left(\|x - x_0\|_\infty,\; \frac{1}{2}\|x - x_0\|_1\right).
$$

Замкнутый шар радиуса $t$ в этой метрике — кубооктаэдр размера $t$, а граница $d_{\mathrm{FCC}}(x_0, x) = |t - t_0|$ задаёт фронт сигнала ($c_0 = 1\text{ ребро/такт}$).

Проекция в сорт макроприбора: [Световой конус (сорт $\mathcal{T}$)](light-cone-t.md).
