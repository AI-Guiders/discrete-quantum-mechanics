# Вывод полного квантования фазового пространства и наблюдаемых

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Полное квантование фазового пространства и всех наблюдаемых в сорте M](../claims/complete-quantization-phase-space-and-observables.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean)

1.  Спинорное состояние ячейки состоит из $d_{\mathrm{in}}(\square) = 4$ регистров по $m = 9$ бит, что даёт $B_1 = 4 \cdot 9 = 36 = |\square|^2$ бит, а двухтактовое состояние $(\Psi_t, \Psi_{t-1})$ занимает $B_2 = 2 B_1 = 72 = |\triangle|\cdot m$ бит.
2.  Деление с остатком $\varphi = 64\,q + r$ ($q \in [0, 8)$, $r \in [0, 64)$) задаёт биекцию $\mathbb{Z}/512\mathbb{Z} \leftrightarrow \mathbb{Z}_8 \times \mathbb{Z}_{64}$.
3.  Ограниченность $n_E \in \{0,\dots,6\}$ следует из [спектра энергии](../claims/energy-operator-spectrum-0-to-6-squares.md ""), $B_f \in 512\mathbb{Z}$ — из [A10](../claims/12a-a10-flux-quantization.md ""), $D \ge 8192$ — из [теоремы о поле знаменателя](../claims/nonsingular-pauli-black-hole-core.md ""), а $k_e \in \{-1, 0, +1\}$ — из сдвинутого деления на $512$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
