# Квантование электрического заряда кварков и барионов на клике K_3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `166/199` · **Язык:** `ru-RU`

## Предпосылки

- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md)

На $3$-вершинной барионной клике $K_3$ в $d = 3$ электрический заряд кварка квантуется в единицах $e/d = e/3$:

$$
q_{\mathrm{up}} = +\left(\frac{c_0}{c}\right)^2 \frac{e}{d} = +\frac{2}{3}\,e, \qquad
q_{\mathrm{down}} = -\mu_{\mathrm{vac}}\,\frac{e}{d} = -\frac{1}{3}\,e,
$$

откуда суммирование по триплету $(q_1, q_2, q_3) \in K_3$ даёт целые заряды адронов: $Q(uud) = +e$, $Q(udd) = 0$, $Q(uuu) = +2e$, $Q(ddd) = -e$.

## Доказательство (`Machine`): [Формальная верификация квантования заряда кварков и барионов в Lean 4](../proofs/quark-and-baryon-charge-quantization-lean4.md)

*Lean 4:* [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean) · `complete_quantization_of_phase_space_and_all_observables_operator`

## Доказательство (`Text`): [Вывод квантования заряда кварков и барионов на клике K_3](../proofs/quark-and-baryon-charge-quantization-text.md)

*Lean 4:* [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean)

В единицах $e/d = e/3$ верхний кварк несёт заряд $+(c_0/c)^2 = +2$, а нижний $-\mu_{\mathrm{vac}} = -1$. Суммирование по трём вершинам клики $K_3$ даёт $2+2-1 = 3$ ($+1e$ для протона $uud$), $2-1-1 = 0$ (нейтрон $udd$), $2+2+2 = 6$ ($+2e$ для $\Delta^{++}$) и $-1-1-1 = -3$ ($-1e$ для $\Delta^-$).

## Следствия

- [Нейтрон](../entities/neutron.md)
- [Протон](../entities/proton.md)
- [Кварк](../entities/quark.md)
- [Квантовая теория поля и Стандартная модель (КТП / QFT)](../theories/quantum-field-theory.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
