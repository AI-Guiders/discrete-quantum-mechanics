---
type: Proof
title: "Вывод закона сохранения энергии из шага Верле и квантовой лестницы"
description: "Точный квадратичный инвариант Верле I(q_t, q_{t-1}), квантование энергии на лестнице n_E E_0 и уравнение непрерывности d_t E + div S = 0 после B_N."
status: stable
tags: [proof, conservation-law, energy, verlet, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/21a-conservation-of-energy.md"
file: "book/sources/chapters/05-matter.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T11:05:00Z"
---

По [10](../claims/10-symplectic-verlet-a13.md) локальная эволюция без внешней памяти имеет вид двухшаговой схемы Верле на $\mathbb{Z}_{512}$ с постоянным тактом $\Delta t$ ([18a](../claims/18a-natural-units-ladder.md)). Для линейной колебательной моды с упругой возвращающей силой $\Phi_t = -\omega^2 q_t$ закон шага $q_{t+1} - 2q_t + q_{t-1} = -\omega^2 q_t$ обладает точным дискретным инвариантом (модифицированным гамильтонианом):

$$
I(q_t, q_{t-1}) := \frac{1}{2}\,(q_t - q_{t-1})^2 + \frac{1}{2}\,\omega^2 q_t q_{t-1}.
$$

Вычисляя разность за один шаг, получаем тождественный нуль:

$$
I(q_{t+1}, q_t) - I(q_t, q_{t-1}) = \frac{1}{2}\,(q_{t+1} - q_{t-1})\bigl(q_{t+1} - 2q_t + q_{t-1} + \omega^2 q_t\bigr) = 0.
$$

На нелинейном затворе дискретности энергия каждого возбуждения квантуется целым числом пороговых ступеней $n_E(x) \in \mathbb{Z}_{\ge 0}$ с шагом $E_0$ ([16a](../claims/16a-floor0-energy-ladder-ne.md)), а однородность такта $\Delta t$ (отсутствие явной зависимости правила $g$ от $t$) сохраняет суммарную энергию $E = \sum_x n_E(x)\,E_0$ в замкнутой системе.

При переходе к сорту $\mathcal{T}$ оператором осреднения $\mathcal{B}_N$ ([14](../claims/14-measurement-commutativity-bn.md)) в длинноволновом пределе $\chi \ll 1$ разность на ячейке переходит в производную по времени, а перенос по $12$ рёбрам звезды $O_2(3)$ — в дивергенцию вектора потока энергии $\mathbf{S}$, что даёт локальное уравнение непрерывности:

$$
\partial_t \mathcal{E} + \nabla \cdot \mathbf{S} = 0.
$$
