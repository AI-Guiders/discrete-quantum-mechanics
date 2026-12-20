# Естественная система единиц от одной ступени действия A_0

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `46/183` · **Язык:** `ru-RU`

## Предпосылки

- [Естественные координаты дискретного сорта M (dh, dt и регистр ячейки)](../definitions/natural-coordinates.md)
- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)

## Утверждение

Как только зафиксированы внешние координаты $dh, dt$ ([определение](../definitions/natural-coordinates.md "")) и единственный квант фазового действия $\mathcal{A}_0 = \hbar/2$ за один такт на ячейке (независимо от скорости света $c$ и гравитационной постоянной $G$), все первичные механические кванты — импульс, энергия, сила и масса — образуют единую лестницу от $\mathcal{A}_0$ без введения независимых размерных сущностей:


$$
p_0 = \frac{\mathcal{A}_0}{dh}, \qquad
E_0 = \frac{\mathcal{A}_0}{dt}, \qquad
F_0 = \frac{\mathcal{A}_0}{dh \cdot dt}, \qquad
m_{\arg} = \frac{2\,\mathcal{A}_0\,dt}{dh^2}.
$$

## Доказательство (`Text`): [Текстовое доказательство механической лестницы от ступени действия A_0](../proofs/18a-natural-units-ladder-text.md)

*Источник:* [`book/sources/chapters/00-descent/sec-coords-dh-dt.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/00-descent/sec-coords-dh-dt.tex)

В ячейке за один элементарный такт $dt$ при шаге решётки $dh$ единственной динамической единицей является минимальный фазовый поворот $\Delta\phi_{\min} = 1/2$ рад ([11c](../claims/11c-a8-heisenberg-deadband-41.md "")), несущий элементарный квант действия:


$$
\mathcal{A}_0 = \hbar\,\Delta\phi_{\min} = \frac{\hbar}{2}.
$$


Как показано в задаче [размерной лестницы квантов](../problems/planck-si-units-ladder.md ""), деление $\mathcal{A}_0$ на шаг $dh$, такт $dt$ и квадрат скорости $c^2 = \frac{1}{2}(dh/dt)^2$ однозначно порождает кванты импульса $p_0 = \mathcal{A}_0/dh$, энергии $E_0 = \mathcal{A}_0/dt$, силы $F_0 = \mathcal{A}_0/(dh\cdot dt)$ и массы $m_{\arg} = E_0/c^2$.


В естественных безразмерных единицах автомата ($dh = dt = \mathcal{A}_0 = 1$) все механические кванты переноса сводятся к единице, а три базовые размерности $(\mathrm{L}, \mathrm{T}, \mathrm{M})$ классической механики возникают лишь как внешние проекции пары $(dh, dt)$ и масштаба $\mathcal{A}_0$.

## Следствия

- [Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)](18b-planck-si-bridge.md)
- [Закон сохранения энергии](21a-conservation-of-energy.md)
- [Закон сохранения импульса](21b-conservation-of-momentum.md)
- [Энергия Ферми и давление вырождения в длинноволновом пределе сорта T](fermi-energy-and-degeneracy-pressure.md)
- [Атомный эталон времени через период Ридберга водорода без G и цезия-133](rydberg-clock-ticks-without-g.md)
- [Тождественное сокращение масштаба этажа K в геометрии O_2(3), кванте действия и операторе ворот](scale-invariance-action-and-cuboctahedron.md)
- [Первичный квант энергии E_0](../definitions/primary-energy-quantum-e0.md)
- [Первичный квант силы F_0](../definitions/primary-force-quantum-f0.md)
- [Первичный квант инерциальной массы m_arg](../definitions/primary-mass-quantum-marg.md)
- [Первичный квант импульса p_0](../definitions/primary-momentum-quantum-p0.md)
- [2026-12-20: Естественные единицы, две скорости c_0/c = sqrt(2) и секунда без цезия](../diary/2026-12-20-08-natural-units-two-speeds-and-second.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
