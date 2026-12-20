---
type: Claim
title: "Полное квантование фазового пространства и всех наблюдаемых в сорте M"
description: "Конфигурация узла занимает B_1 = 36 бит, двухтактовое фазовое пространство B_2 = 72 бита, фазовый регистр распадается в биекцию Вейля–Швингера Z_512 <-> Z_8 x Z_64, а все физические наблюдаемые имеют строго дискретный спектр."
status: stable
tags: [claim, theorem, quantum-dynamics, quantization, bit-budget, weyl-schwinger, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/04d-cell-register-bitwidth.md
  - claims/energy-operator-spectrum-0-to-6-squares.md
  - claims/12a-a10-flux-quantization.md
  - claims/nonsingular-pauli-black-hole-core.md
  - operators/weyl-schwinger-phase-space-operator.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T05:00:00Z"
---

На носителе $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$ в сорте $\mathcal{M}$ все наблюдаемые квантованы по конечному или дискретному целочисленному спектру:

1. однотактовый спинорный бюджет ячейки равен $B_1 = |\square|^2 = 36$ бит, двухтактовый бюджет фазового пространства равен $B_2 = |\triangle|\cdot m = 72$ бита;
2. $9$-битный фазовый регистр допускает точную биекцию Вейля–Швингера $\mathbb{Z}/512\mathbb{Z} \leftrightarrow \mathbb{Z}_{|\triangle|} \times \mathbb{Z}_{K_P}$ ($512 = 8 \times 64$);
3. рёберные скачки ветви ограничены $k_e \in \{-1, 0, +1\}$, энергетические кванты — $n_E \in \{0, \dots, 6\}$, поток плакета — $B_f \in 512\mathbb{Z}$, а знаменатель импеданса отделён от нуля полом $D \ge \varepsilon(3) = 8192 > 0$.
