---
type: Operator
title: "Оператор расщепления фазового пространства Вейля–Швингера на Z_512 <-> Z_8 x Z_64"
description: "Биективное расслоение 9-битного фазового регистра ячейки phi = 64 R + r на 3-битный октантный индекс R in Z_8 и 6-битную мантиссу r in Z_64, задающее конечномерную пару Вейля–Швингера."
status: stable
tags: [operator, weyl-schwinger, phase-fibration, z512, quantization, quantum-dynamics, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Operator
signature: "Z_512 <-> Z_8 x Z_64"
depends_on:
  - claims/04d-cell-register-bitwidth.md
  - claims/04a-z512-phase-ring.md
file:
  - "lean/MtCarrier/ContinuumPhysics.lean"
  - "lean/MtCarrier/ParticleSpectrum.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-argon
  at: "2026-12-20T13:00:00Z"
---

# Оператор расщепления фазового пространства Вейля–Швингера

**Оператор расслоения фазового регистра** $\Pi_{\mathrm{WS}} : \mathbb{Z}/512\mathbb{Z} \xrightarrow{\sim} \mathbb{Z}_8 \times \mathbb{Z}_{64}$ (`internalPhaseFibration`) раскладывает $9$-битное слово локального фазового кольца ячейки ([04d](../claims/04d-cell-register-bitwidth.md), [04a](../claims/04a-z512-phase-ring.md)) на старший $3$-битный индекс уровня и младшую $6$-битную субквантовую мантиссу:

$$
\Pi_{\mathrm{WS}}(\varphi) := \bigl(\lfloor \varphi / 64 \rfloor,\; \varphi \bmod 64\bigr) = (R, r) \in \mathbb{Z}_8 \times \mathbb{Z}_{64}, \qquad
\Pi_{\mathrm{WS}}^{-1}(R, r) = 64\,R + r.
$$

## Алгебраическая структура регистров

1. **Точное разбиение битового бюджета $m = d + 2d = 3 + 6 = 9$:** старшие `int_bits = d = 3` бита нумеруют $|\triangle| = 2^3 = 8$ октантных секторов $R \in \mathbb{Z}_8$, а младшие `frac_bits = 2d = 6` бит нумеруют $K_P = 2^6 = 64$ внутренних состояний мантиссы $r \in \mathbb{Z}_{64}$ (включая водородный делитель $N_{\mathrm{HB}} = K_P - 1 = 63$).
2. **Конечномерные сдвиги и часы Вейля–Швингера:** циклический сдвиг $U_{\mathrm{shift}} \lvert \varphi \rangle = \lvert (\varphi + 1) \bmod 512 \rangle$ и диагональный фазовый характер на $\mathbb{Z}/512\mathbb{Z}$ порождают конечную некоммутативную алгебру Вейля–Швингера без неограниченных операторов в бесконечномерном пространстве.
