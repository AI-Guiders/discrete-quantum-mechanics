# Основное состояние занятой ячейки (n_E = 0 при b = 1 и |n| = 1)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `103/161` · **Язык:** `ru-RU`

## Предпосылки

- [Два внутренних регистра занятой ячейки (b = 1) и лестница энергии n_E = floor(|Phi| / 41)](16a-floor0-energy-ladder-ne.md)
- [Теорема A4: спинорная когерентность U(1) x SU(2)](09c-a4-spinor-coherence.md)
- [Теорема A11: топологическая устойчивость вихрей](12b-a11-vortex-stability.md)

После релаксации устойчивого элементарного вихря с топологическим зарядом $n = \pm 1$ на одном узле реализуется основное состояние занятой ячейки (нулевой уровень внутреннего энергетического регистра при ненулевом топологическом заряде):


$$
b = 1, \qquad
|\Delta\varphi|_{\mathrm{core}} < \Delta\varphi_{\mathrm{disc}} = 41, \qquad
n_E = \left\lfloor \frac{|\Phi|}{41} \right\rfloor = 0,
$$


с устойчивым вектором Блоха внутренней оси $SU(2)$ под повторным действием оператора $g$.

## Доказательство (`Text`): [Вывод основного состояния занятой ячейки (n_E = 0 при b = 1)](../proofs/floor0-occupied-cell-ground-state-text.md)

*Источник:* [`docs/ru/making-of/vol2-floors/ch02.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol2-floors/ch02.md)

Из устойчивости вихря $n = \pm 1$ ([12b](../claims/12b-a11-vortex-stability.md "")) следует наличие ненулевого топологического заряда на контуре и занятость центрального узла ($b = 1$). После релаксации надпороговых возбуждений ([16a](../claims/16a-floor0-energy-ladder-ne.md "")) оставшийся фазовый дефект на ядре лежит строго ниже порога $41$ ($|\Delta\varphi|_{\mathrm{core}} < 41$), откуда $n_E = \lfloor |\Phi|/41 \rfloor = 0$ при устойчивой спинорной оси $SU(2)$ ([09c](../claims/09c-a4-spinor-coherence.md "")).

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
