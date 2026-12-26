# Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Operator` (`Operator`) · **Домен:** `electrodynamics` · **Сорт:** `M|T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Сигнатура:** `C^k -> C^{k+1} (k = 0, 1, 2)`
    - **Файлы:** [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean) · [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Wikidata / Справочники:** [`Q78322695`](https://www.wikidata.org/wiki/Q78322695)

## Предпосылки

- [Отсутствие внешнего наблюдателя (замкнутость природы по взаимодействиям)](../claims/01-no-external-observer.md)
- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](../definitions/two-sorted-maltsev-model.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)

**Кограничные операторы $d_k : C^k(\Lambda_{\mathrm{FCC}}) \to C^{k+1}(\Lambda_{\mathrm{FCC}})$** — линейные целочисленные разностные операторы на коцепном комплексе решётки $\Lambda_{\mathrm{FCC}}$, образующие дискретный комплекс де Рама.

## Определение по размерностям

1.  **$d_0 : C^0 \to C^1$ (дискретный градиент на рёбрах):** для скалярного поля фазы $\varphi$ на вершинах и ориентированного ребра $e = (x \to y)$ с $y - x \in O_2(3)$:
    
    $$
    (d_0 \varphi)_{xy} = \varphi(y) - \varphi(x).
    $$

2.  **$d_1 : C^1 \to C^2$ (дискретный ротор на гранях-плакетах):** для $1$-коцепи $A_e$ на рёбрах и ориентированного плакета $f$ с границей $\partial f$:
    
    $$
    (d_1 A)_f = \sum_{e \in \partial f} A_e.
    $$

3.  **$d_2 : C^2 \to C^3$ (дискретная дивергенция $\operatorname{div}_{\mathrm{cube}}$ на ячейках):** сумма потоков по границе элементарного объёма, удовлетворяющая тождествам нильпотентности:
    
    $$
    d_1 \circ d_0 = 0, \qquad d_2 \circ d_1 = 0.
    $$

В сорте макроприбора $\mathcal{T}$ при проекции $\pi_{\mathcal{M}\to\mathcal{T}}$ ([определение](../definitions/two-sorted-maltsev-model.md)) тройка $(d_0, d_1, d_2)$ переходит в $(\nabla, \nabla\times, \nabla\cdot)$.

## Следствия

- [Дискретный закон Фарадея на гранях решётки](../claims/12e-discrete-faraday-law.md)
- [Вторая пара Максвелла как тождество скачков ветви k_e и n_f](../claims/12f-discrete-ampere-gauss-electric.md)
- [Тождественное сохранение вихревого заряда без внешних источников](../claims/12g-discrete-charge-conservation.md)
- [Точная коммутативность оператора измерения B_N при конечном N >= 1](../claims/14-measurement-commutativity-bn.md)
- [Матричный комплекс когомологий де Рама и обращение нильпотентных матриц](../claims/26g-de-rham-cohomology-and-nilpotent-inversion.md)
- [Калибровочная связность (сорт M)](../definitions/gauge-connection-m.md)
- [Голономия (сорт M)](../definitions/holonomy-m.md)
- [Число намотки (сорт M)](../definitions/winding-number-m.md)
- [Конструктивная теория меры Жордана — Лебега как 2D-потенциал Стокса на произведении деревьев Штерна — Броко](../next-steps/constructive-jordan-lebesgue-stokes-measure.md)
- [Сопряжённые кограничные операторы d_0^dagger, d_1^dagger (кодифференциалы)](codifferential-operators.md)
- [Оператор евклидова расщепления голономии (ветвь k_e и остаток A_e)](holonomy-branch-split-operator.md)
- [Оператор Лапласа (Delta_{O_2} / nabla^2)](laplace-operator.md)

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
