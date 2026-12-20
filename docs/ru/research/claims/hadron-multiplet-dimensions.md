# Размерности адронных мультиплетов (8, 10, 9) из инвариантов O_2(3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `111/189` · **Язык:** `ru-RU`

## Предпосылки

- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [Следствие: разрядность локального регистра ячейки m = 9 бит](04d-cell-register-bitwidth.md)

Размерности основных адронных мультиплетов в сорте $\mathcal{M}$ совпадают с числом треугольных граней $|\triangle|$, ёмкостью $d$-подоболочки $S_1(3) - 2$ и разрядностью регистра $m$:


$$
\dim \mathcal{B}_{1/2} = |\triangle(3)| = 8, \qquad
\dim \mathcal{B}_{3/2} = |O_2(3)| - 2 = 10, \qquad
\dim \mathcal{M}_{\mathrm{nonet}} = m = 9,
$$


причём $\dim \mathcal{B}_{1/2} + \dim \mathcal{B}_{3/2} = 18 = Z(\mathrm{Ar})$ и $\dim \mathcal{B}_{1/2} + \dim \mathcal{M}_{\mathrm{nonet}} = 17 = N_\varphi + d_{\mathrm{in}}(\square)$.

## Доказательство (`Machine`): [Формальная верификация размерностей адронных мультиплетов в Lean 4](../proofs/hadron-multiplet-dimensions-lean4.md)

*Lean 4:* [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean) · `complete_particle_spectrum_quarks_bosons_hadrons_and_cosmology_operator`

## Доказательство (`Text`): [Вывод размерностей адронных мультиплетов (8, 10, 9)](../proofs/hadron-multiplet-dimensions-text.md)

*Lean 4:* [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean)

В носителе $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md ""), [04d](../claims/04d-cell-register-bitwidth.md "")) число треугольных граней равно $|\triangle(3)| = 8$ (барионный октет $\mathcal{B}_{1/2}$), разность $|O_2(3)| - 2 = 10$ (барионный декуплет $\mathcal{B}_{3/2}$), а разрядность регистра $m = 9$ (мезонный нонет $\mathcal{M}_{\mathrm{nonet}}$), откуда $8 + 10 = 18 = Z(\mathrm{Ar})$ и $8 + 9 = 17 = 13 + 4$.

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
