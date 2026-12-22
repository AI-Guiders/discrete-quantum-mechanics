# Три слоя плотности и минимальный радиус одевания ореола R_dress = dx

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Proposition`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `39/187` · **Язык:** `ru-RU`

## Предпосылки

- [Два внутренних регистра занятой ячейки (b = 1) и лестница энергии n_E = floor(|Phi| / 41)](16a-floor0-energy-ladder-ne.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Теорема A1: каузальность одношаговой эволюции на O_2(3)](08a-a1-causality.md)

## Утверждение

Вокруг занятой ячейки ($b = 1$) различаются три поля — фон среды $|z|^2$, жёсткий бинарный скелет $b(x) \in \{0, 1\}$ и фазовое облако $\rho_\Theta(x) = \mathbf{1}\bigl[|\Delta\varphi_N(x)| \ge \Delta\varphi_{\min}\bigr]$ — причём у легчайшего заряженного состояния $Q = \pm 1$ минимальный радиус одевающего ореола $\rho_\Theta$ равен одному шагу решётки и покрывает всю $12$-соседнюю звезду $O_2(3)$:

$$
R_{\mathrm{dress}} = R_{\min} = \Delta x, \qquad N_{\mathrm{star}} = 12.
$$

## Доказательство (`Text`): [Текстовое доказательство минимального радиуса одевания R_dress = dx](../proofs/16b-floor1-dressing-radius-and-cloud-text.md)

*Источник:* [`book/sources/chapters/11-floor1.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/11-floor1.tex)

1.  Полный оборот $2\pi$ вокруг ядра распределяется по $z = 12$ связям кубооктаэдра $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md)), что даёт угловой шаг на соседа $\Delta\varphi_{\mathrm{ring}} = 2\pi / 12 = \pi/6 \approx 0{,}5236$ рад.

2.  По порогу дискретности [16a](../claims/16a-floor0-energy-ladder-ne.md) минимальный ненулевой шаг фазы равен $\Delta\varphi_{\min} = 1/2 = 0{,}5$ рад. Поскольку
    
    $$
    \frac{2\pi}{12} > \frac{1}{2},
    $$
    
    вся первая координационная сфера соседей лежит строго выше гейзенберговского порога и входит в пороговое облако $\rho_\Theta(x) = 1$: «голый» точечный заряд без $12$-узлового одевающего ореола невозможен.

3.  По локальности $A_1$ ([08a](../claims/08a-a1-causality.md)) возмущение за один такт не выходит за первую звезду $O_2(3)$, что фиксирует минимальный радиус одевания $R_{\mathrm{dress}} = \Delta x$ и формирует вокруг центрального ядра $13$-узловой одетый кластер $\mathcal{C}_{13}$.

## Следствия

- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [Электрослабая полка Этажа 2 и лестница масс v, m_H, m_t](electroweak-scale-and-higgs-mass-ladder.md)
- [Сводная шкала длин от планковской ячейки до макромира](scale-ladder-planck-to-macro.md)
- [Снятие вихревой сингулярности на решётке O_2(3)](vortex-singularity-regularization.md)
- [2026-12-20: Масса без Хиггса, клики C_13 и Стандартная модель без пи^3](../diary/2026-12-20-07-zigzag-mass-and-c13-layers.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
