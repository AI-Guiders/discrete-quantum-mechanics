# 17f. Углы смешивания PMNS и инвариант Коидэ из слоёв C_13

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [17b. Структура электрона: 13-узловой лептонный ротор (1 + 1 + 4 + 7)](17b-electron-rotor-1-1-4-7.md)

## Утверждение

Слоевое разбиение $N_\varphi = 1_{\mathrm{core}} + d_{\mathrm{in}}(V) + d_{\mathrm{same}}(V) + d_{\mathrm{out}}(V) = 1 + 1 + 4 + 7 = 13$ ([17b](17b-electron-rotor-1-1-4-7.md)) и третья координационная сфера ГЦК-решётки ($N_{\mathrm{shell}}(3) = 92$) фиксируют три угла смешивания нейтрино PMNS и инвариант Коидэ заряженных лептонов:

$$
\sin^2\theta_{12}^{\mathrm{PMNS}} = \frac{4}{13} \approx 0{,}3077, \qquad
\sin^2\theta_{23}^{\mathrm{PMNS}} = \frac{7}{13} \approx 0{,}5385, \qquad
\sin^2\theta_{13}^{\mathrm{PMNS}} = \frac{1 + 1}{92} = \frac{1}{46} \approx 0{,}02174, \qquad
Q_{\mathrm{Koide}} = \frac{d - 1}{d} = \frac{2}{3}.
$$

## Доказательство (`Machine`): [Машинная проверка углов PMNS и инварианта Коидэ (ParticleSpectrum.lean)](../proofs/17f-pmns-and-koide-from-c13-lean4.md)

*Lean 4:* [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean) · `elementary_particles_electron_rotor_clique_complex_and_nucleon_moments_operator`

Формальная проверка рациональных дробей `pmnsSinSq12RatOp` (`4/13`), `pmnsSinSq23RatOp` (`7/13`), `pmnsSinSq13RatOp` (`1/46`) и `koideInvariantRatOp` (`2/3`).

## Доказательство (`Text`): [Текстовый вывод углов PMNS и инварианта Коидэ из C_13](../proofs/17f-pmns-and-koide-from-c13-text.md)

*Lean 4:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1. Отношения мощностей слоёв $d_{\mathrm{same}}(V) = 4$ и $d_{\mathrm{out}}(V) = 7$ из [17b](../claims/17b-electron-rotor-1-1-4-7.md) к полной ёмкости $N_\varphi = 13$ напрямую дают $\sin^2\theta_{12} = 4/13$ (PDG: $0{,}307 \pm 0{,}013$) и $\sin^2\theta_{23} = 7/13$ (PDG: $0{,}546 \pm 0{,}021$).
2. Реакторный угол смешивания $\sin^2\theta_{13}$ равен отношению центральной пары $(1_{\mathrm{core}} + d_{\mathrm{in}}(V) = 2)$ к полной ёмкости третьей координационной сферы $N_{\mathrm{shell}}(3) = 92$, что даёт $2/92 = 1/46 \approx 0{,}02174$ (PDG: $0{,}0220 \pm 0{,}0007$).
3. По $d = 3$ ортогональным осям ротора ($g \in \{0, 1, 2\}$) три поколения лептонов $(e, \mu, \tau)$ удовлетворяют соотношению Коидэ $Q_{\mathrm{Koide}} = (d - 1)/d = 2/3$.

## Следствия (где используется)

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [17e. Целочисленные знаменатели слабых распадов без фактора pi^3](17e-weak-decay-channels-without-pi3.md) | [18a. Естественная система единиц от одной ступени действия A_0](18a-natural-units-ladder.md) →
