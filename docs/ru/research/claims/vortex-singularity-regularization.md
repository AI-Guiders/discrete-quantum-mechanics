# Снятие вихревой сингулярности на решётке O_2(3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `175/183` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A1: каузальность одношаговой эволюции на O_2(3)](08a-a1-causality.md)
- [Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md)
- [Три слоя плотности и минимальный радиус одевания ореола R_dress = dx](16b-floor1-dressing-radius-and-cloud.md)
- [Вихрь (сорт M)](../definitions/vortex-m.md)

При сжатии трёхмерного вихревого шнура к шагу решётки ($\lambda_\perp \to \Delta x$, $\chi \to 1$) барьеры дискретного носителя $\mathcal{M}$ стабилизируют вихрь на минимальном радиусе $R_{\min} \ge \Delta x$ в виде квантованной вихревой нити с целым числом намотки $n \in \mathbb{Z}$ и ограниченной скоростью $|\mathbf{v}| < c_0$.

## Доказательство (`Text`): [Вывод снятия вихревой сингулярности на решётке O_2(3)](../proofs/vortex-singularity-regularization-text.md)

*Источник:* [`docs/ru/making-of/vol2-floors/ch01.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol2-floors/ch01.md)

При сжатии вихря к шагу решётки $\Delta x$ действуют четыре ограничения сорта $\mathcal{M}$:


1.  минимальный радиус одевания ядра $R_{\mathrm{dress}} = \Delta x$ ([16b](../claims/16b-floor1-dressing-radius-and-cloud.md ""));
2.  каузальный предел скорости $|\mathbf{v}| < c_0$ ([08a](../claims/08a-a1-causality.md ""));
3.  потолок плотности $\rho_q \le 4096$ ([11a](../claims/11a-a7-density-ceiling.md ""));
4.  дискретность вихревой трубки $n \in \mathbb{Z}$ ([определение](../definitions/vortex-m.md "")), что исключает сингулярность $|\mathbf{v}| \to \infty$.

## Следствия

- [2026-12-20: Макропредел, законы сохранения и границы применимости CQM](../diary/2026-12-20-09-macro-limit-bohm-and-cqm-boundaries.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)
- [Гидродинамика (уравнения Навье–Стокса и Эйлера)](../theories/hydrodynamics-navier-stokes.md)

*[CQM]: Непрерывная квантовая механика (Continuous Quantum Mechanics)
*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
