---
type: Definition
title: "Мировая линия (траектория)"
description: "Последовательность состояний/событий объекта во времени: дискретная орбита Psi^t = g^t(Psi^0) и мировая трубка вихря в сорте M против гладкой мировой линии в сорте T."
status: stable
tags: [definition, world-line, trajectory, maltsev-model, dqm]
domain: quantum-dynamics
sort: M|T
osn_kind: Definition
wikidata: "Q856292"
depends_on:
  - definitions/two-sorted-maltsev-model.md
  - definitions/light-cone.md
  - operators/evolution-law-g.md
lean_ref: "lean/MtCarrier/WorldTrajectory.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T18:10:00Z"
---

# Мировая линия (траектория)

**Мировая линия** — кривая или последовательность событий в пространстве-времени, описывающая историю положения и состояния физического объекта во времени; для всякой каузальной системы мировая линия в каждой точке лежит внутри [светового конуса](light-cone.md).

В двусортной модели $\langle \mathcal{M}, \mathcal{T} \rangle$ ([определение](two-sorted-maltsev-model.md)) это понятие представляется в обоих сортах:

## 1. В дискретном сорте $\mathcal{M}$

1. **Глобальная траектория (орбита):** последовательность конфигураций, порождённая оператором эволюции $g$ ([оператор $g$](../operators/evolution-law-g.md)):

    $$
    \mathcal{O}(\Psi^0) = \bigl\{\, \Psi^t = g^t(\Psi^0) \;\big|\; t \in \mathbb{Z} \,\bigr\}.
    $$

2. **Локализованная мировая трубка:** траектория носителя топологического заряда $n_f(x, t) \ne 0$ на плакетах решётки $\Lambda_{\mathrm{FCC}}$, шаг центра которой за такт не превосходит $1$ ребро $O_2(3)$ ($d_{\mathrm{FCC}}(x_{t+1}, x_t) \le 1$).

## 2. В сорте макроприбора $\mathcal{T}$

При применении оператора макроизмерения $\mathcal{B}_N$ ([оператор $\mathcal{B}_N$](../operators/measurement-operator-bn.md)) дискретная мировая трубка переходит в гладкую параметризованную кривую $\mathbf{x}(t)$ со скоростью $\|\dot{\mathbf{x}}(t)\|_2 \le c_0$ и интервалом $\mathrm{d}s^2 \ge 0$.
