# Вакуумный квант сдвига mu_vac = 1

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `8/202` · **Язык:** `ru-RU`

## Предпосылки

- [Физическое происхождение уравнения Каталана и единственность d = 3](03-catalan-equation.md)
- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)

## Утверждение

Арифметическая единица $9$-битного фазового кольца $\mathbb{Z}_{512}$ — минимальный ненулевой квант сдвига — равна $\mu_{\mathrm{vac}} = 1$.

## Доказательство (`Machine`): [Формальное доказательство mu_vac = 1 в Lean 4 (Spec.lean)](../proofs/04b-vacuum-quantum-mu-vac-lean4.md)

*Lean 4:* [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean) · `canonical_d3_constants, star_boolean_density_lock_iff_d3`

## Доказательство (`Text`): [Текстовое доказательство вакуумного кванта mu_vac = 1](../proofs/04b-vacuum-quantum-mu-vac-text.md)

*Источник:* [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

1.  **Единственность $d = 3$:** по утверждению [03](../claims/03-catalan-equation.md) диофантово уравнение Каталана $1 + 2^d = d^2$ имеет единственное натуральное решение $d = 3$ ($1 + 8 = 9$).

2.  **Сравнение полного регистра и октантного блока:** при $d = 3$ полное слово ячейки содержит $m = d^2 = 9$ бит ([04a](../claims/04a-z512-phase-ring.md), [04d](../claims/04d-cell-register-bitwidth.md)), тогда как октантное подмножество знаковых направлений в $\mathbb{R}^3$ имеет мощность $2^d = 2^3 = 8$.

3.  **Вакуумный квант:** переписывая уравнение $1 + 2^d = d^2$ как разность, получаем минимальный неделимый целочисленный квант вакуума (пол $A_5$):
    $$\mu_{\mathrm{vac}} = d^2 - 2^d = 9 - 8 = 1.$$
    Поскольку при любом $d \ne 3$ разность $d^2 - 2^d$ либо отрицательна ($d = 1$: $-1$; $d \ge 4$: $2^d > d^2$), либо равна нулю ($d = 2$: $4 - 4 = 0$), единичный положительный пол $\mu_{\mathrm{vac}} = 1$ выделяется однозначно.

## Следствия

- [Теорема A15: единственность начального 9-битного вектора IV(3) = 263](08c-a15-iv263-seed.md)
- [Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](09a-a5-vacuum-floor.md)
- [Второе и третье начала термодинамики при обратимой микродинамике](21e-second-and-third-laws-of-thermodynamics.md)
- [Пять внутренних представлений фундаментальной единицы mu_vac = 1](five-identities-of-unit-mu-vac.md)
- [2026-12-19: Уравнение Каталана 1 + 2^d = d^2 и рождение Z_512](../diary/2026-12-19-02-catalan-equation-d3.md)
- [Делитель водородной связи N_HB = 63 и три планетарных окна жизни (7 : 2 : 1)](../next-steps/24a-hydrogen-bond-and-life-windows.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
