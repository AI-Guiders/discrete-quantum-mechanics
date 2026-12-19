---
type: Definition
title: "Световой конус"
description: "Гиперповерхность и область причинного влияния события в пространстве-времени (будущее/прошлое при |v| <= c_0), представленная в сортах M и T модели DQM."
status: stable
tags: [definition, light-cone, causality, maltsev-model, dqm]
domain: quantum-dynamics
sort: M|T
osn_kind: Definition
wikidata: "Q1137903"
depends_on:
  - definitions/two-sorted-maltsev-model.md
  - definitions/cuboctahedron-o2-3.md
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T17:05:00Z"
---

# Световой конус

**Световой конус** события $e_0 = (x_0, t_0)$ — множество событий пространства-времени (и ограничивающая его гиперповерхность), причинно связанных с $e_0$ посредством сигналов, скорость распространения которых не превышает предельную скорость $c_0$:

- **световой конус будущего** ($t \ge t_0$) — все события, на которые способно повлиять событие $e_0$;
- **световой конус прошлого** ($t \le t_0$) — все события, способные повлиять на событие $e_0$;
- события вне конуса разделены пространственноподобным интервалом и причинно независимы от $e_0$.

В двусортной математической модели $\mathfrak{A} = \langle \mathcal{M}, \mathcal{T}; \pi_{\mathcal{M}\to\mathcal{T}}, \iota_{\mathcal{T}\to\mathcal{M}} \rangle$ ([определение](two-sorted-maltsev-model.md)) это понятие формализуется в обоих сортах:

## 1. В дискретном сорте $\mathcal{M}$

На ГЦК-решётке $\Lambda_{\mathrm{FCC}}$ с координационной оболочкой $O_2(3)$ ([определение](cuboctahedron-o2-3.md)) и элементарным шагом в $1$ ребро за такт:

$$
\mathcal{C}^\pm_{\mathcal{M}}(x_0, t_0) = \bigl\{\, (x, t) \in \Lambda_{\mathrm{FCC}} \times \mathbb{Z} \;\big|\; \pm(t - t_0) \ge 0,\;\; d_{\mathrm{FCC}}(x_0, x) \le |t - t_0| \,\bigr\},
$$

где $d_{\mathrm{FCC}}$ — метрика Кэли на ГЦК-решётке $\Lambda_{\mathrm{FCC}}$ с порождающим множеством $O_2(3)$:

$$
d_{\mathrm{FCC}}(x_0, x) = \max\!\left(\|x - x_0\|_\infty,\; \frac{1}{2}\|x - x_0\|_1\right).
$$

Замкнутый шар радиуса $t$ в этой метрике — кубооктаэдр размера $t$, а граница $d_{\mathrm{FCC}}(x_0, x) = |t - t_0|$ соответствует фронту сигнала ($c_0 = 1\text{ ребро/такт}$).

## 2. В сорте макроприбора $\mathcal{T}$

При рациональной проекции $\pi_{\mathcal{M}\to\mathcal{T}}$ на шкалу макроприбора с макроскоростью света $c_0 = \Delta x / \Delta t$:

$$
\mathcal{C}^\pm_{\mathcal{T}}(\mathbf{x}_0, t_0) = \bigl\{\, (\mathbf{x}, t) \in \mathcal{T} \;\big|\; \pm(t - t_0) \ge 0,\;\; \|\mathbf{x} - \mathbf{x}_0\|_2 \le c_0\,|t - t_0| \,\bigr\},
$$

с квадратом интервала $\mathrm{d}s^2 = c_0^2\,\mathrm{d}t^2 - \|\mathrm{d}\mathbf{x}\|^2$: светоподобная граница ($\mathrm{d}s^2 = 0$), внутренность конуса ($\mathrm{d}s^2 > 0$) и внешняя область ($\mathrm{d}s^2 < 0$).
