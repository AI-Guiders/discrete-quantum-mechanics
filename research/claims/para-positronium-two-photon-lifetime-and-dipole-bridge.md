---
type: Claim
title: "Двухфотонное время жизни пара-позитрония и масштабный мост аннигиляции M -> T (серия CE-A)"
description: "Аннигиляция пары pm_nn на кипящем вакууме оставляет в сорте T двухфронтовый дипольный след коллинеарности mod pi, а пересчёт от планковского тактового времени столкновения tau_M к распаду связанного состояния пара-позитрония радиуса 2 a_0 по строгой лестнице масс даёт tau(1S0) = 2 hbar / (m_e c^2 alpha_fs^5) в согласии с PDG (E_n^(up) = 2.04)."
status: stable
tags: [claim, theorem, quantum-dynamics, positronium, annihilation, dipole-bridge, ce-a, qed, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
wikidata: "Q624990"
formula_id: "g10-009"
depends_on:
  - claims/15b-fine-structure-alpha-q-sqrt2.md
  - claims/18b-planck-si-bridge.md
  - claims/proton-and-electron-mass-ladder.md
  - operators/measurement-operator-bn.md
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:44:00Z"
---

1. **Двухфронтовый дипольный мост $\mathcal{M} \to \mathcal{T}$:** локальная аннигиляция противоположных топологических зарядов $Q = (+1, -1) \to (0, 0)$ на решётке ГЦК после биномиального огрубления $\mathcal{B}_N$ ([прибор $\mathcal{B}_N$](../operators/measurement-operator-bn.md)) формирует в сорте $\mathcal{T}$ двухпиковый встречный фронт $\Delta|\Phi|$ с коллинеарностью оси по модулю $\pi$ (отсутствующий в одноимённом контроле `pp_nn`).
2. **Время жизни синглетного пара-позитрония $^1S_0$ и разделение часов $\tau_M \leftrightarrow \tau_{^1S_0}$:** прямое тактовое столкновение ядер на шаге $\ell_P$ занимает $\tau_M = n_{\mathrm{ticks}}\Delta t$, тогда как в связанном атомном состоянии радиуса $2a_0 = 2N_{a0}\ell_P$ волновое размытие $|\psi(0)|^2 \propto (2a_0)^{-3}$ и фактор $\alpha_{\mathrm{fs}}^5$ ([15b](15b-fine-structure-alpha-q-sqrt2.md)) растягивают время жизни на $33$ порядка до формулы по строгой лестнице масс ([лестница масс](proton-and-electron-mass-ladder.md)):

$$
\tau_{^1S_0} = \frac{2\hbar}{m_e c^2\,\alpha_{\mathrm{fs}}^5} \approx 125\text{ пс} \qquad \left(\frac{\tau_M}{\tau_{^1S_0}} \approx 4{,}88 \times 10^{-33}\right).
$$
