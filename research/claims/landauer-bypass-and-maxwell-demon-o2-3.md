---
type: Claim
title: "Преодоление предела Ландауэра и 12-лучевой демон Максвелла без памяти"
description: "В подпороговом коридоре (|Phi| < 41) биективный шаг Верле не излучает тепловых квантов, а 12-лучевая воронка O_2(3) расщепляет максимальный удар 256 на подпороговые шаги 21 < 41 при токе 252."
status: stable
tags: [claim, theorem, quantum-dynamics, landauer-limit, maxwell-demon, cuboctahedron, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/11c-a8-heisenberg-deadband-41.md
  - claims/10-symplectic-verlet-a13.md
  - definitions/cuboctahedron-o2-3.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T06:20:00Z"
---

На носителе $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$:

1. биективная эволюция Верле внутри подпорогового коридора $|\Phi| < \Delta\varphi_{\mathrm{disc}} = 41$ не порождает диссипативных энергетических квантов ($\hat{n}_E = 0$, преодоление теплового предела Ландауэра в обратимом вычислении без стирания);
2. двенадцатилучевая воронка кубооктаэдра $O_2(3)$ без записи в память расщепляет даже максимальный шестиквантовый удар $\Phi_{\mathrm{Pauli}} = 256$ на подпороговый шаг по каждому лучу:

$$
\Delta\varphi_{\mathrm{seam}} = \left\lfloor \frac{256}{12} \right\rfloor = 21 < 41, \qquad
J_{\mathrm{ballistic}} = 12 \cdot 21 = 252,
$$

обращая диссипативное излучение фононов в нуль при ненулевом баллистическом токе.
