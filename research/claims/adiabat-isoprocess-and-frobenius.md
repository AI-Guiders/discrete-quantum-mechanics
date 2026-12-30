---
type: Claim
title: "Безлогарифмовый вывод адиабаты P^f V^(f+2) = const и условие Фробениуса в 3D"
description: "Из сохранения микросостояний V^2 U^f = C_0 и вириала 2U = fPV без логарифмов и R следует f^f P^f V^(f+2) = 2^f C_0 (f=3,5,6 -> gamma=5/3,7/5,4/3); полиномиальный интегрирующий множитель P^(q-1) V^(p-1) и условие Фробениуса w ^ dw = 0 в 3D."
status: stable
tags: [claim, theorem, thermodynamics, adiabat, frobenius, ideals, constructive]
domain: foundations
sort: M
osn_kind: Theorem
file: "lean/Constructive/AdiabatIsoProcess.lean"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2026-12-30T18:30:00Z"
---

Без обращения к логарифмам, вещественным степеням и $\mathbb{R}$:

1. **Адиабата как главный идеал:** для любого $f \in \mathbb{N}$ из сохранения микросостояний $V^2 U^f = C_0$ и вириала $2U = f P V$ следует
   $$f^f \bigl(P^f V^{f+2}\bigr) = 2^f C_0.$$
   В частности:
   - $f = 3$ ($\gamma = 5/3$): $27 P^3 V^5 = 8 C_0$;
   - $f = 5$ ($\gamma = 7/5$): $3125 P^5 V^7 = 32 C_0$;
   - $f = 6$ ($\gamma = 4/3$): $46656 P^6 V^8 = 64 C_0$.
2. **Полиномиальный интегрирующий множитель:** для любых $p, q \ge 1$ множитель $P^{q-1} V^{p-1}$ переводит пфаффову форму $q V\,dP + p P\,dV$ в полный полиномиальный дифференциал $d(P^q V^p)$.
3. **Интегрируемость Фробениуса в 3D:** для любой перемасштабированной формы $\omega = T \nabla f$ ($\operatorname{curl} \omega = \nabla T \times \nabla f$) выполняется $\omega \cdot \operatorname{curl}\omega = 0$ тождественно; для контактной формы $(1, 0, y)$ с $\operatorname{curl} = (1, 0, 0)$ имеем $\omega \cdot \operatorname{curl}\omega = 1 \ne 0$.
