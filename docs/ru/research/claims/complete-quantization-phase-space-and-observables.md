# Полное квантование фазового пространства и всех наблюдаемых в сорте M

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `131/175` · **Язык:** `ru-RU`

## Предпосылки

- [Следствие: разрядность локального регистра ячейки m = 9 бит](04d-cell-register-bitwidth.md)
- [Ограниченный спектр оператора энергии в 6 квадратах](energy-operator-spectrum-0-to-6-squares.md)
- [Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md)
- [Несингулярное паулиевское ядро чёрной дыры и фактор сжатия 833](nonsingular-pauli-black-hole-core.md)
- [Оператор расщепления фазового пространства Вейля–Швингера на Z_512 <-> Z_8 x Z_64](../operators/weyl-schwinger-phase-space-operator.md)

На носителе $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$ в сорте $\mathcal{M}$ все наблюдаемые квантованы по конечному или дискретному целочисленному спектру:


1.  однотактовый спинорный бюджет ячейки равен $B_1 = |\square|^2 = 36$ бит, двухтактовый бюджет фазового пространства равен $B_2 = |\triangle|\cdot m = 72$ бита;
2.  $9$-битный фазовый регистр допускает точную биекцию Вейля–Швингера $\mathbb{Z}/512\mathbb{Z} \leftrightarrow \mathbb{Z}_{|\triangle|} \times \mathbb{Z}_{K_P}$ ($512 = 8 \times 64$);
3.  рёберные скачки ветви ограничены $k_e \in \{-1, 0, +1\}$, энергетические кванты — $n_E \in \{0, \dots, 6\}$, поток плакета — $B_f \in 512\mathbb{Z}$, а знаменатель импеданса отделён от нуля полом $D \ge \varepsilon(3) = 8192 > 0$.

## Доказательство (`Machine`): [Формальная верификация полного квантования наблюдаемых в Lean 4](../proofs/complete-quantization-phase-space-and-observables-lean4.md)

*Lean 4:* [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean) · `complete_quantization_of_phase_space_and_all_observables_operator`

## Доказательство (`Text`): [Вывод полного квантования фазового пространства и наблюдаемых](../proofs/complete-quantization-phase-space-and-observables-text.md)

*Lean 4:* [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean)

1.  Спинорное состояние ячейки состоит из $d_{\mathrm{in}}(\square) = 4$ регистров по $m = 9$ бит, что даёт $B_1 = 4 \cdot 9 = 36 = |\square|^2$ бит, а двухтактовое состояние $(\Psi_t, \Psi_{t-1})$ занимает $B_2 = 2 B_1 = 72 = |\triangle|\cdot m$ бит.
2.  Деление с остатком $\varphi = 64\,q + r$ ($q \in [0, 8)$, $r \in [0, 64)$) задаёт биекцию $\mathbb{Z}/512\mathbb{Z} \leftrightarrow \mathbb{Z}_8 \times \mathbb{Z}_{64}$.
3.  Ограниченность $n_E \in \{0,\dots,6\}$ следует из [спектра энергии](../claims/energy-operator-spectrum-0-to-6-squares.md ""), $B_f \in 512\mathbb{Z}$ — из [A10](../claims/12a-a10-flux-quantization.md ""), $D \ge 8192$ — из [теоремы о поле знаменателя](../claims/nonsingular-pauli-black-hole-core.md ""), а $k_e \in \{-1, 0, +1\}$ — из сдвинутого деления на $512$.

## Следствия

- [Линейная динамика ФМТ в классе P и необратимость макропроекции](fmt-linear-dynamics-and-projection-irreversibility.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ФМТ]: Физическая машина Тьюринга
