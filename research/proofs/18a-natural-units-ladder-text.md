---
type: Proof
title: "Текстовое доказательство механической лестницы от ступени действия A_0"
description: "Происхождение A_0 = hbar / 2 из минимального фазового сдвига 1/2 рад и ссылка на задачу расчёта лестницы (p_0, E_0, F_0, m_arg)."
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
  at: "2026-12-20T13:20:00Z"
---

В ячейке за один элементарный такт $dt$ при шаге решётки $dh$ единственной динамической единицей является минимальный фазовый поворот $\Delta\phi_{\min} = 1/2$ рад ([11c](../claims/11c-a8-heisenberg-deadband-41.md)), несущий элементарный квант действия:

$$
\mathcal{A}_0 = \hbar\,\Delta\phi_{\min} = \frac{\hbar}{2}.
$$

Как показано в задаче [размерной лестницы квантов](../problems/planck-si-units-ladder.md), деление $\mathcal{A}_0$ на шаг $dh$, такт $dt$ и квадрат скорости $c^2 = \frac{1}{2}(dh/dt)^2$ однозначно порождает кванты импульса $p_0 = \mathcal{A}_0/dh$, энергии $E_0 = \mathcal{A}_0/dt$, силы $F_0 = \mathcal{A}_0/(dh\cdot dt)$ и массы $m_{\arg} = E_0/c^2$.

В естественных безразмерных единицах автомата ($dh = dt = \mathcal{A}_0 = 1$) все механические кванты переноса сводятся к единице, а три базовые размерности $(\mathrm{L}, \mathrm{T}, \mathrm{M})$ классической механики возникают лишь как внешние проекции пары $(dh, dt)$ и масштаба $\mathcal{A}_0$.
