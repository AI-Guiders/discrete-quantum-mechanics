---
type: Claim
title: "Двухбитный регистр основания и октеты Румера на Z_4 / Z_16"
description: "Кодирование оснований b = 2*b_ring + b_keto в Z_4 и разбиение 16 стеблей инволюцией Румера R(s) = s xor 15 на вырожденный и расщепляемый октеты."
status: draft
tags: [claim, genetics, rumer, z4, dqm]
domain: genetics
osn_kind: Definition
lean_ref: "lean/MtCarrier/OntogenyMutagenesis.lean"
code_ref: "python-physics/mt_ca/si_sm_rows.py"
formula_id: "g06-012"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T12:00:00Z"
---

# Двухбитный регистр основания и октеты Румера

1. Основание ДНК/РНК задаётся парой битов в $\mathbb{Z}_4$:

    $$
    b = 2 b_{\mathrm{ring}} + b_{\mathrm{keto}} \in \mathbb{Z}_4, \qquad \mathrm{comp}(b) = b \oplus 2 \pmod 4.
    $$

2. При $U=0\,(00),\ C=1\,(01),\ G=2\,(10),\ A=3\,(11)$ 16 динуклеотидных стеблей $s = (b_1 \ll 2) \mid b_2 \in \mathbb{Z}_{16}$ делятся инволюцией Румера $\mathcal{R}(s) = s \oplus 15 = 15 - s$ на два октета по 8 стеблей:
    - **Октет I (4-кратно вырожденный):** `AC*`, `UC*`, `CU*`, `GG*`, `GU*`, `GC*`, `CC*`, `CG*`;
    - **Октет II (расщепляемый по 3-й позиции $b_{\mathrm{keto}}$):** `UG*` ($s=2 \leftrightarrow 13$ `AC*`), `AG*` ($s=14 \leftrightarrow 1$ `UC*`), `GA*` ($s=11 \leftrightarrow 4$ `CU*`), `AU*` ($s=12 \leftrightarrow 3$ `UA*`), `UU*`, `CA*`, `AA*`, `UA*`.
3. В каноническом коде (NCBI-1) синонимичность транзиции 3-й позиции $b_3 \mapsto b_3 \oplus 1$ равна $14/16$ стеблей ($60/64$ кодонов, исключения — `AU*` и `UG*`), а в общем случае Октет II открывает до $+8$ дополнительных смысловых слотов при различении 3-й позиции декодером тРНК.
