# 17e. Целочисленные знаменатели слабых распадов без фактора pi^3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [04a. Девятибитный регистр Z_512 и три его разложения](04a-z512-phase-ring.md)
- [17a. Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [17b. Структура электрона: 13-узловой лептонный ротор (1 + 1 + 4 + 7)](17b-electron-rotor-1-1-4-7.md)

## Утверждение

На $9$-битном фазовом кольце $\mathbb{Z}_{512}$ ([04a](04a-z512-phase-ring.md)) знаменатели фазового объёма слабых и электромагнитных распадов вместо континуальных интегралов с $\pi^3$ задаются точными числами открытых каналов кластера $\mathcal{C}_{13}$:

1. распад мюона: $N_{\mathrm{open}}(\mu) = z\,(N_{\mathrm{ring}} - N_\varphi) = 12 \times 499 = 5988$ ($\tau_\mu \approx 2{,}1957\ \text{мкс}$, PDG $2{,}1970\ \text{мкс}$);
2. двухфотонный распад $\pi^0 \to 2\gamma$: $N_{\mathrm{open}}(\pi^0) = d_{\mathrm{in}}(\square)\,(N_{\mathrm{ring}} - 2|\triangle|) = 4 \times 496 = 1984$;
3. $\beta$-распад нейтрона: $g_A = \frac{d_{\mathrm{out}}(E)}{d_{\mathrm{in}}(\square)} + \frac{1}{d\,N_\varphi} = \frac{5}{4} + \frac{1}{39} = \frac{199}{156} \approx 1{,}27564$ и $N_{\mathrm{open}}(n) = 63 \times \frac{11}{12} = 57{,}75$ ($\tau_n \approx 875{,}0\ \text{с}$).

## Доказательство (`Machine`): [Машинная проверка знаменателей распадов (ParticleSpectrum.lean)](../proofs/17e-weak-decay-channels-without-pi3-lean4.md)

*Lean 4:* [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean) · `elementary_particles_electron_rotor_clique_complex_and_nucleon_moments_operator`

Формальная проверка целых и рациональных знаменателей `muonOpenDecayChannelsOp` (`5988`) и `neutronAxialCouplingRatOp` (`199/156`).

## Доказательство (`Text`): [Текстовый вывод целочисленных знаменателей слабых распадов](../proofs/17e-weak-decay-channels-without-pi3-text.md)

*Lean 4:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1. Для мюона из $N_{\mathrm{ring}} = 512$ позиций кольца вычитаются $N_\varphi = 13$ секторов ядра по $z = 12$ лучам звезды, давая $12 \times 499 = 5988$; для $\pi^0 \to 2\gamma$ на $d_{\mathrm{in}}(\square) = 4$ каналах вычитаются $2|\triangle| = 16$ бит спинорного заголовка, давая $4 \times 496 = 1984$.
2. Для нейтрона отношение внешних рёберных связей $d_{\mathrm{out}}(E) = 5$ к вершинам квадрата $d_{\mathrm{in}}(\square) = 4$ с осевой поправкой $1/(d\,N_\varphi) = 1/39$ даёт $g_A = 199/156$ (PDG: $1{,}2754 \pm 0{,}0013$), а число открытых слотов амплитудного регистра равно $(2^6 - 1)(z - 1)/z = 63 \times 11/12 = 57{,}75$.

## Следствия (где используется)

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [17d. Калибровочный сектор: угол Вайнберга sin^2(theta_W) и сильная связь alpha_s](17d-electroweak-and-strong-couplings.md) | [17f. Углы смешивания PMNS и инвариант Коидэ из слоёв C_13](17f-pmns-and-koide-from-c13.md) →
