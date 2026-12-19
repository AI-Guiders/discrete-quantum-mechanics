# 17b. Структура электрона: 13-узловой лептонный ротор (1 + 1 + 4 + 7)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [17a. Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [Вихрь (сорт M)](../definitions/vortex-m.md)
- [Спинор (сорт M)](../definitions/spinor-m.md)

## Утверждение

Элементарный заряженный лептон (электрон в основном состоянии) в дискретном сорте $\mathcal{M}$ представляет собой спинорный вихрь с единичным числом намотки $|n| = 1$ без замкнутой барионной клики $K_3$ ($B = 0$, класс $K_1$), распределённый по $13$-узловому кластеру $\mathcal{C}_{13}$ в каноническом слоевом разбиении относительно опорной вершины $v_0 \in O_2(3)$:

$$
N_\varphi = 1_{\mathrm{core}} + d_{\mathrm{in}}(V) + d_{\mathrm{same}}(V) + d_{\mathrm{out}}(V) = 1 + 1 + 4 + 7 = 13.
$$

## Доказательство (`Machine`): [Машинное доказательство разбиения 1 + 1 + 4 + 7 = 13 (ParticleSpectrum.lean)](../proofs/17b-electron-rotor-1-1-4-7-lean4.md)

*Lean 4:* [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean) · `elementary_particles_electron_rotor_clique_complex_and_nucleon_moments_operator`

Формальная проверка тождества `muVac d + electronRotorSelfLayerOp d + electronRotorSameLayerOp d + electronRotorOutLayerOp d = nPhi d` (`1 + 1 + 4 + 7 = 13`).

## Доказательство (`Text`): [Текстовое доказательство слоевого разбиения C_13 (1 + 1 + 4 + 7 = 13)](../proofs/17b-electron-rotor-1-1-4-7-text.md)

*Lean 4:* [`book/sources/chapters/12-floor2.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/12-floor2.tex)

1. Вершины $O_2(3)$ образованы $12$ векторами с двумя координатами $\pm 1$ и одним нулём, поэтому $\|u\|_2^2 = 2$ для всех $u \in O_2(3)$. В силу транзитивности группы симметрии $O_h$ выберем без ограничения общности опорную вершину $v_0 = (0, 1, 1)$. Тогда квадрат расстояния равен $\|u - v_0\|_2^2 = \|u\|_2^2 + \|v_0\|_2^2 - 2\langle u, v_0 \rangle = 4 - 2\langle u, v_0 \rangle$, что разбивает $12$ вершин оболочки ровно на три слоя:
    - $d_{\mathrm{in}}(V) = 1$ ($\langle u, v_0 \rangle = 2$, $\|u - v_0\|_2^2 = 0$): сама вершина $v_0 = (0, 1, 1)$;
    - $d_{\mathrm{same}}(V) = 4$ ($\langle u, v_0 \rangle = 1$, $\|u - v_0\|_2^2 = 2$): четыре соседа $(1, 1, 0), (-1, 1, 0), (1, 0, 1), (-1, 0, 1)$;
    - $d_{\mathrm{out}}(V) = 7$ ($\langle u, v_0 \rangle \le 0$, $\|u - v_0\|_2^2 \ge 4$): оставшиеся $12 - 1 - 4 = 7$ несмежных внешних вершин.
2. С добавлением центрального узла $1_{\mathrm{core}}$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md)) полная мощность кластера равна $N_\varphi = 1 + 1 + 4 + 7 = 13$.

## Следствия (где используется)

- [17e. Целочисленные знаменатели слабых распадов без фактора pi^3](17e-weak-decay-channels-without-pi3.md)
- [17f. Углы смешивания PMNS и инвариант Коидэ из слоёв C_13](17f-pmns-and-koide-from-c13.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [17a. Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md) | [17c. Барионная клика K_3, моменты нуклонов и матрица CKM из M_hat = 4^2 + 9^2](17c-baryon-clique-k3-and-ckm.md) →
