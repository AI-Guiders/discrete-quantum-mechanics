# Запрет калибровочно-стерильных частиц тёмной материи (D_dark = 0)

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Theorem`) · **Domain:** `cosmology` · **Sort:** `M` · **Status:** `stable` · **DAG order:** `132/187` · **Language:** `ru-RU`

## Prerequisites

- [Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128](04c-square-face-l1-identity.md)
- [Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](09a-a5-vacuum-floor.md)

На дискретном носителе $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$ гравитационный знаменатель импеданса $D(x)$ полностью исчерпывается барионным вкладом и калибровочным дефицитом Бома на вакуумном полу $\mu_{\mathrm{vac}} = 1$ ([вакуумный пол](09a-a5-vacuum-floor.md)), поэтому остаток калибровочно-стерильных частиц тёмной материи тождественно равен нулю:

$$
D_{\mathrm{dark}}(x) \equiv 0.
$$

## Proof (`Benchmark`): [CE-C-02: нулевой прогноз для прямых детекторов тёмной материи](../proofs/no-sterile-dark-matter-particles-experimental.md)

*Source:* [`docs/ru/making-of/vol3-cosmology/ch06.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol3-cosmology/ch06.md)

*Falsification:* Прямое экспериментальное обнаружение калибровочно-стерильной частицы тёмной материи (mu > 1, delta K_xy = 0).

*Uncertainty / agreement:* null excess in direct detectors

Модель предсказывает строгое отсутствие калибровочно-стерильных частиц тёмной материи ($N_{\mathrm{DM\text{-}particles}} \equiv 0$) во всех прямых детекторах.

## Proof (`Machine`): [Формальная верификация запрета частиц тёмной материи в Lean 4](../proofs/no-sterile-dark-matter-particles-lean4.md)

*Lean 4:* [`lean/MtCarrier/CosmologyHalo.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/CosmologyHalo.lean) · `no_dark_matter_and_vacuum_holonomy_halo`

## Proof (`Text`): [Вывод запрета стерильных частиц тёмной материи (D_dark = 0)](../proofs/no-sterile-dark-matter-particles-text.md)

*Lean 4:* [`lean/MtCarrier/CosmologyHalo.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/CosmologyHalo.lean)

В 9-битном регистре $\mathbb{Z}/512\mathbb{Z}$ каждая ячейка имеет ненулевую амплитуду $\mu \ge \mu_{\mathrm{vac}} = 1$ ([09a](../claims/09a-a5-vacuum-floor.md)) и гравитационный знаменатель $D(x)$ раскладывается без остатка на барионный вклад и голономный дефицит Бома ([04c](../claims/04c-square-face-l1-identity.md)), откуда $D_{\mathrm{dark}}(x) \equiv 0$.

## Dependents

- [Четырёхканальная голономная томография сред и обращение 4D-нильпотентного томографа без деления](four-channel-nilpotent-holonomy-tomography.md)
- [2026-12-20: Гравитация Редже, две поляризации (+, x) и гало 16/3 без тёмной материи](../diary/2026-12-20-10-gravity-gw-polarizations-and-halo.md)
- [Голономное гало вакуума и отношение Omega_halo / Omega_b = 16/3](../next-steps/holonomic-halo-ratio-16-3.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Directed Acyclic Graph
*[DQM]: Discrete Quantum Mechanics
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
