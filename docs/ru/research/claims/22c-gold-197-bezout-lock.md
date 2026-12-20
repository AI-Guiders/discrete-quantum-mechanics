# Следствие: фиксация изотопа золота 197_79 Au_118 тождествами Безу на Z_512

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Hypothesis`) · **Домен:** `chemistry` · **Сорт:** `M->T` · **Статус:** `draft` · **Порядок в DAG:** `62/183` · **Язык:** `ru-RU`

## Предпосылки

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Теорема M_hat = 97: полное число каналов кулоновской силы](15a-coulomb-force-channels-m97.md)
- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)

## Утверждение

Параметры $(A, Z, N) = (197, 79, 118)$ единственного стабильного изотопа золота $^{197}_{79}\mathrm{Au}_{118}$ задаются тождествами Безу на фазовом кольце $\mathbb{Z}_{512}$ ([04a](04a-z512-phase-ring.md "")) относительно $N_\varphi = 13$ и $\hat M = 97$:


$$
197 \cdot 13 - 5 \cdot 512 = 1, \qquad
417 \cdot 97 - 79 \cdot 512 = 1, \qquad
N = A - Z = 197 - 79 = 118 = Q_\square - Z(\mathrm{Ne}).
$$


*Открытый шаг:* проверена взаимная простота $(197, 512)$ и $(79, 512)$, но не выведено из динамики ядра, почему именно $(79, 197)$ является единственным стабильным изотопом.

## Доказательство (`Machine`): [Формальная верификация тождеств Безу для 197_79 Au_118 в Lean 4](../proofs/22c-gold-197-bezout-lock-lean4.md)

*Lean 4:* [`lean/MtCarrier/HardwarePhotovoltaics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HardwarePhotovoltaics.lean) · `laplace_demon_impossibility_and_geometric_maxwell_demon_operator`

## Доказательство (`Text`): [Проверка тождеств Безу для золота 197_79 Au_118 на Z_512](../proofs/22c-gold-197-bezout-lock-text.md)

*Источник:* [`book/sources/chapters/course/05-stage5-chemistry.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/course/05-stage5-chemistry.tex)

Поскольку $\gcd(13, 512) = 1$ и $\gcd(97, 512) = 1$ ($N_\varphi = 13$ из [17a](../claims/17a-c13-clique-atlas-k4-k5.md ""), $\hat M = 97$ из [15a](../claims/15a-coulomb-force-channels-m97.md ""), $N_{\mathrm{ring}} = 512$ из [04a](../claims/04a-z512-phase-ring.md "")), линейные диофантовы уравнения Безу на кольце $\mathbb{Z}_{512}$ разрешимы однозначно по модулю $512$.


Прямая подстановка проверяет оба тождества:


$$
197 \cdot 13 - 5 \cdot 512 = 2561 - 2560 = 1, \qquad
417 \cdot 97 - 79 \cdot 512 = 40\,449 - 40\,448 = 1.
$$


Разность массового числа $A = 197$ и заряда $Z = 79$ даёт число нейтронов $N = 197 - 79 = 118 = 128 - 10 = Q_\square - Z(\mathrm{Ne})$.

## Следствия

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
