# 22c. Следствие: фиксация изотопа золота 197_79 Au_118 тождествами Безу на Z_512

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Corollary`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [04a. Следствие: мощность фазового кольца N_ring = 512 (Z_512)](04a-z512-phase-ring.md)
- [15a. Теорема M_hat = 97: полное число каналов кулоновской силы](15a-coulomb-force-channels-m97.md)
- [17a. Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)

## Утверждение

Параметры $(A, Z, N) = (197, 79, 118)$ единственного стабильного изотопа золота $^{197}_{79}\mathrm{Au}_{118}$ задаются тождествами Безу на фазовом кольце $\mathbb{Z}_{512}$ ([04a](04a-z512-phase-ring.md)) относительно $N_\varphi = 13$ и $\hat M = 97$:

$$
197 \cdot 13 - 5 \cdot 512 = 1, \qquad
417 \cdot 97 - 79 \cdot 512 = 1, \qquad
N = A - Z = 197 - 79 = 118 = Q_\square - Z(\mathrm{Ne}).
$$

## Доказательство (`Machine`): [Формальная верификация тождеств Безу для 197_79 Au_118 в Lean 4](../proofs/22c-gold-197-bezout-lock-lean4.md)

*Lean 4:* [`lean/MtCarrier/HardwarePhotovoltaics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HardwarePhotovoltaics.lean) · `laplace_demon_impossibility_and_geometric_maxwell_demon_operator`



## Доказательство (`Text`): [Проверка тождеств Безу для золота 197_79 Au_118 на Z_512](../proofs/22c-gold-197-bezout-lock-text.md)

*Источник:* [`book/sources/chapters/course/05-stage5-chemistry.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/course/05-stage5-chemistry.tex)

Поскольку $\gcd(13, 512) = 1$ и $\gcd(97, 512) = 1$ ($N_\varphi = 13$ из [17a](../claims/17a-c13-clique-atlas-k4-k5.md), $\hat M = 97$ из [15a](../claims/15a-coulomb-force-channels-m97.md), $N_{\mathrm{ring}} = 512$ из [04a](../claims/04a-z512-phase-ring.md)), линейные диофантовы уравнения Безу на кольце $\mathbb{Z}_{512}$ разрешимы однозначно по модулю $512$.

Прямая подстановка проверяет оба тождества:

$$
197 \cdot 13 - 5 \cdot 512 = 2561 - 2560 = 1, \qquad
417 \cdot 97 - 79 \cdot 512 = 40\,449 - 40\,448 = 1.
$$

Разность массового числа $A = 197$ и заряда $Z = 79$ даёт число нейтронов $N = 197 - 79 = 118 = 128 - 10 = Q_\square - Z(\mathrm{Ne})$.

## Следствия (где используется)

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [22b. Ядерные магические оболочки и остров стабильности N = 184](22b-nuclear-magic-shells-and-island-184.md) | [22d. Химическая связь, седло переходного состояния |A^‡| = 128 и закон Гесса](22d-chemical-bond-saddle-128-and-hess-law.md) →
