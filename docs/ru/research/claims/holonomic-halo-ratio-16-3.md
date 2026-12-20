# Голономное гало вакуума и отношение Omega_halo / Omega_b = 16/3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `cosmology` · **Сорт:** `M->T` · **Статус:** `draft` · **Порядок в DAG:** `109/136` · **Язык:** `ru-RU`

## Предпосылки

- [Запрет калибровочно-стерильных частиц тёмной материи (D_dark = 0)](no-sterile-dark-matter-particles.md)
- [Гравитация как упругая деформация океана и дискретный тензор Эйнштейна](20a-gravity-elastic-regge-einstein.md)
- [Когерентное схлопывание барьера реакции на угле A_coh = 139](22e-coherent-barrier-collapse-139.md)

При $A_{\mathrm{coh}} = 139$ ([схлопывание барьера](22e-coherent-barrier-collapse-139.md "")) чистая вакуумная ячейка испытывает ускорение за счёт снижения импеданса, а отношение канальной ёмкости кубооктаэдрального ореола голономии $W_{\mathrm{halo}} = 2|\triangle|\,Q_\square = 2048$ к ёмкости $3\mathrm{D}$-ядра $W_{\mathrm{core}} = d\,Q_\square = 384$ равно:


$$
\frac{\Omega_{\mathrm{halo}}}{\Omega_b} = \frac{W_{\mathrm{halo}}}{W_{\mathrm{core}}} = \frac{2|\triangle|}{d} = \frac{16}{3} \approx 5{,}333.
$$


*Открытый шаг:* ускорение вакуумной ячейки при $A_{\mathrm{coh}} = 139$ и геометрическое отношение объёмов / канальных ёмкостей $16/3$ доказаны, но космологическое отождествление $\Omega_{\mathrm{halo}}/\Omega_b = W_{\mathrm{halo}}/W_{\mathrm{core}}$ ещё не выведено из стационарного решения 3D-автомата $g$.

## Доказательство (`Benchmark`): [CE-C-03: сверка отношения гало 16/3 с данными Planck 2018](../proofs/holonomic-halo-ratio-16-3-experimental.md)

*Источник:* [`docs/ru/making-of/vol3-cosmology/ch06.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol3-cosmology/ch06.md)

*Критерий фальсификации:* Выход космологических данных за пределы Omega_halo / Omega_b = 16/3.

*Погрешность / мера согласия:* 0.52 sigma

Модель воспроизводит отношение гало к барионам $\Omega_{\mathrm{halo}}/\Omega_b = 16/3 \approx 5{,}333$ против наблюдаемого по данным Planck 2018 значения $5{,}364 \pm 0{,}06$ (отклонение $0{,}52\,\sigma$).

## Доказательство (`Machine`): [Формальная верификация отношения гало 16/3 в Lean 4](../proofs/holonomic-halo-ratio-16-3-lean4.md)

*Lean 4:* [`lean/MtCarrier/CosmologyHalo.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/CosmologyHalo.lean) · `catalan_equivalence_halo_16_3_and_automaton_vacuum_acceleration`

## Доказательство (`Text`): [Вывод отношения голономного гало Omega_halo / Omega_b = 16/3](../proofs/holonomic-halo-ratio-16-3-text.md)

*Lean 4:* [`lean/MtCarrier/CosmologyHalo.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/CosmologyHalo.lean)

На кубооктаэдре $O_2(3)$ ($|\triangle| = 8$, $d = 3$) при когерентном сдвиге $A_{\mathrm{coh}} = 139$ ([22e](../claims/22e-coherent-barrier-collapse-139.md "")) канальная ёмкость ореола голономии равна $W_{\mathrm{halo}} = 2|\triangle|\,Q_\square = 2048$, а ёмкость $3\mathrm{D}$-ядра равна $W_{\mathrm{core}} = d\,Q_\square = 384$, откуда $\Omega_{\mathrm{halo}} / \Omega_b = 2|\triangle| / d = 16/3 \approx 5{,}333$.

## Следствия

- [2026-12-20: Гравитация Редже, две поляризации (+, x) и гало 16/3 без тёмной материи](../diary/2026-12-20-10-gravity-gw-polarizations-and-halo.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
