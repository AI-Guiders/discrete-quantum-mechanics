---
type: Proof
title: "Текстовое доказательство механической лестницы от ступени действия A_0"
description: "Получение первичных квантов импульса, энергии, силы и инерции из A_0 = hbar / 2 на паре (dh, dt)."
status: stable
tags: [proof, text-proof, natural-units, action-quantum, dqm]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/18a-natural-units-ladder.md"
file: "book/sources/chapters/00-descent/sec-coords-dh-dt.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T04:30:00Z"
---

1. В ячейке за один элементарный такт $dt$ при шаге решётки $dh$ единственной динамической единицей является минимальный фазовый поворот $\Delta\phi_{\min} = 1/2$ рад ([11c](../claims/11c-a8-heisenberg-deadband-41.md)), несущий действие $\mathcal{A}_0 = \hbar\,\Delta\phi_{\min} = \hbar/2$.
2. Деление $\mathcal{A}_0$ на шаг $dh$ и на такт $dt$ фиксирует кванты переноса импульса $p_0 = \mathcal{A}_0/dh$, энергии $E_0 = \mathcal{A}_0/dt$ и силы $F_0 = p_0/dt = \mathcal{A}_0/(dh\cdot dt)$, а деление энергии $E_0$ на квадрат макроскопической скорости $c^2 = \frac{1}{2}(dh/dt)^2$ ($\kappa^2 = 1/2$) даёт $m_{\arg} = E_0/c^2 = 2\mathcal{A}_0\,dt/dh^2$.
3. В естественных безразмерных единицах автомата $dh = dt = \mathcal{A}_0 = 1$ все механические кванты переноса сводятся к единице, а три базовые размерности $(\mathrm{L}, \mathrm{T}, \mathrm{M})$ классической механики возникают лишь как проекции $(dh, dt, \mathcal{A}_0)$.
