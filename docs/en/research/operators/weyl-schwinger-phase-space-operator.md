# Оператор расщепления фазового пространства Вейля–Швингера на Z_512 <-> Z_8 x Z_64

!!! info "OKF / OSN Passport"
    - **Type:** `Operator` (`Operator`) · **Domain:** `quantum-dynamics` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Signature:** `Z_512 <-> Z_8 x Z_64`
    - **Files:** [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean) · [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean)

## Prerequisites

- [Следствие: разрядность локального регистра ячейки m = 9 бит](../claims/04d-cell-register-bitwidth.md)
- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](../claims/04a-z512-phase-ring.md)

**Оператор расслоения фазового регистра** $\Pi_{\mathrm{WS}} : \mathbb{Z}/512\mathbb{Z} \xrightarrow{\sim} \mathbb{Z}_8 \times \mathbb{Z}_{64}$ (`internalPhaseFibration`) раскладывает $9$-битное слово локального фазового кольца ячейки ([04d](../claims/04d-cell-register-bitwidth.md ""), [04a](../claims/04a-z512-phase-ring.md "")) на старший $3$-битный индекс уровня и младшую $6$-битную субквантовую мантиссу:


$$
\Pi_{\mathrm{WS}}(\varphi) := \bigl(\lfloor \varphi / 64 \rfloor,\; \varphi \bmod 64\bigr) = (R, r) \in \mathbb{Z}_8 \times \mathbb{Z}_{64}, \qquad
\Pi_{\mathrm{WS}}^{-1}(R, r) = 64\,R + r.
$$


## Алгебраическая структура регистров

1.  **Точное разбиение битового бюджета $m = d + 2d = 3 + 6 = 9$:** старшие `int_bits = d = 3` бита нумеруют $|\triangle| = 2^3 = 8$ октантных секторов $R \in \mathbb{Z}_8$, а младшие `frac_bits = 2d = 6` бит нумеруют $K_P = 2^6 = 64$ внутренних состояний мантиссы $r \in \mathbb{Z}_{64}$ (включая водородный делитель $N_{\mathrm{HB}} = K_P - 1 = 63$).
2.  **Конечномерные сдвиги и часы Вейля–Швингера:** циклический сдвиг $U_{\mathrm{shift}} \lvert \varphi \rangle = \lvert (\varphi + 1) \bmod 512 \rangle$ и диагональный фазовый характер на $\mathbb{Z}/512\mathbb{Z}$ порождают конечную некоммутативную алгебру Вейля–Швингера без неограниченных операторов в бесконечномерном пространстве.

## Dependents

- [Полное квантование фазового пространства и всех наблюдаемых в сорте M](../claims/complete-quantization-phase-space-and-observables.md)

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
