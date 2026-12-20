# Целочисленные знаменатели слабых распадов без фактора pi^3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `draft` · **Порядок в DAG:** `44/138` · **Язык:** `ru-RU`

## Предпосылки

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [Структура электрона: 13-узловой лептонный ротор (1 + 1 + 4 + 7)](17b-electron-rotor-1-1-4-7.md)

## Утверждение

На $9$-битном фазовом кольце $\mathbb{Z}_{512}$ ([04a](04a-z512-phase-ring.md "")) знаменатели фазового объёма слабых и электромагнитных распадов вместо континуальных интегралов с $\pi^3$ задаются точными числами открытых каналов кластера $\mathcal{C}_{13}$:


1.  распад мюона: $N_{\mathrm{open}}(\mu) = z\,(N_{\mathrm{ring}} - N_\varphi) = 12 \times 499 = 5988$ ($\tau_\mu \approx 2{,}1957\ \text{мкс}$, PDG $2{,}1970\ \text{мкс}$);
2.  двухфотонный распад $\pi^0 \to 2\gamma$: $N_{\mathrm{open}}(\pi^0) = d_{\mathrm{in}}(\square)\,(N_{\mathrm{ring}} - 2|\triangle|) = 4 \times 496 = 1984$;
3.  $\beta$-распад нейтрона: $g_A = \frac{d_{\mathrm{out}}(E)}{d_{\mathrm{in}}(\square)} + \frac{1}{d\,N_\varphi} = \frac{5}{4} + \frac{1}{39} = \frac{199}{156} \approx 1{,}27564$ и $N_{\mathrm{open}}(n) = 63 \times \frac{11}{12} = 57{,}75$ ($\tau_n \approx 875{,}0\ \text{с}$).


*Открытый шаг:* требуется явный подсчёт фазового пространства распадов на 3D-автомате $g$ для вывода чисел $499$, $496$ и $g_A$.

## Доказательство (`Machine`): [Машинная проверка знаменателей распадов (ParticleSpectrum.lean)](../proofs/17e-weak-decay-channels-without-pi3-lean4.md)

*Lean 4:* [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean) · `weak_decay_open_channels_and_gA`

## Доказательство (`Text`): [Текстовый вывод целочисленных знаменателей слабых распадов](../proofs/17e-weak-decay-channels-without-pi3-text.md)

*Источник:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1.  **Распад мюона ($N_{\mathrm{open}}(\mu) = 5988$):** на фазовом кольце $\mathbb{Z}_{512}$ ([04a](../claims/04a-z512-phase-ring.md "")) из $N_{\mathrm{ring}} = 512$ позиций в каждом из $z = 12$ лучей звезды $O_2(3)$ заняты $N_\varphi = 13$ позиций центрального ядра ([17a](../claims/17a-c13-clique-atlas-k4-k5.md "")), оставляя:
   
       $$
       N_{\mathrm{open}}(\mu) = z\,(N_{\mathrm{ring}} - N_\varphi) = 12 \cdot (512 - 13) = 12 \cdot 499 = 5988.
       $$
2.  **Двухфотонный распад $\pi^0 \to 2\gamma$ ($N_{\mathrm{open}}(\pi^0) = 1984$):** по $d_{\mathrm{in}}(\square) = 4$ каналам квадратной грани из $N_{\mathrm{ring}} = 512$ позиций вычитаются $2|\triangle| = 16$ бит спинорного заголовка:
   
       $$
       N_{\mathrm{open}}(\pi^0) = d_{\mathrm{in}}(\square)\,(N_{\mathrm{ring}} - 2|\triangle|) = 4 \cdot (512 - 16) = 4 \cdot 496 = 1984.
       $$
3.  **Аксиальный заряд $g_A = 199/156$ и открытые слоты нейтрона ($57{,}75$):** отношение внешних рёберных связей $d_{\mathrm{out}}(E) = 5$ к внутреннему ветвлению квадрата $d_{\mathrm{in}}(\square) = 4$ с осевой поправкой кластера $(d\,N_\varphi)^{-1} = 1/39$ даёт:
   
       $$
       g_A = \frac{d_{\mathrm{out}}(E)}{d_{\mathrm{in}}(\square)} + \frac{1}{d\,N_\varphi} = \frac{5}{4} + \frac{1}{39} = \frac{195 + 4}{156} = \frac{199}{156} \approx 1{,}27564 \quad (\text{PDG: } 1{,}2754(13)),
       $$
   
       а число открытых слотов $6$-битного амплитудного регистра за вычетом нуля и одного занятого луча из $z = 12$ равно:
   
       $$
       N_{\mathrm{open}}(n) = (2^6 - 1)\,\frac{z - 1}{z} = 63 \cdot \frac{11}{12} = \frac{231}{4} = 57{,}75.
       $$

## Следствия

- [Первичный гелий BBN (Y_p = 51/208) и температура рекомбинации (3/160)](23d-bbn-helium-and-recombination.md)
- [2026-12-20: Масса без Хиггса, клики C_13 и Стандартная модель без пи^3](../diary/2026-12-20-07-zigzag-mass-and-c13-layers.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
