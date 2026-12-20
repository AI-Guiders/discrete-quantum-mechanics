# Геометрическая лестница Белла–Цирельсона (sqrt(2), 2, 2 sqrt(2)) из kappa

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `67/166` · **Язык:** `ru-RU`

## Предпосылки

- [Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](07b-cuboctahedron-spheres-and-surface.md)
- [Отношение скоростей c_0 / c = sqrt(2) и запрет кинематического доступа к c_0 из T](18c-two-speeds-c0-and-c.md)

## Утверждение

На кубооктаэдре $O_2(3)$ с отношением вписанной и описанной сфер $\kappa = 1/\sqrt{2}$ ([07b](07b-cuboctahedron-spheres-and-surface.md "")) проекция диагональных вершин на оси квадратных граней задаёт трёхступенчатую лестницу корреляций CHSH:


$$
S_{\mathrm{prod}} = \frac{1}{\kappa} = \sqrt{2}, \qquad
S_{\mathrm{LHV}} = d - 1 = 2, \qquad
S_{\mathrm{QM}} = \frac{d - 1}{\kappa} = \frac{c_0}{c}\,S_{\mathrm{LHV}} = 2\sqrt{2}.
$$

## Доказательство (`Computational`): [CE-M-05: проверка лестницы Белла–Цирельсона на сиде VACUUM_BOIL](../proofs/25b-tsirelson-bound-2sqrt2-from-kappa-experimental.md)

*Источник:* [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

*План эксперимента:* [План CE-M-05: проверка расхождений DQM и CQM на границах регистра](../plans/ce-m-05-cqm-boundaries-plan.md)

*Параметры:* сид `VACUUM_BOIL` · параметры `python verify_principles.py --suite qm`

В сьюте `qm` (`python verify_principles.py --suite qm`) на осях граней $\square_6$ и вершин $V_{12}$ кубооктаэдра $O_2(3)$ подтверждена трёхступенчатая лестница: $S_{\mathrm{prod}} = \sqrt{2} \to S_{\mathrm{LHV}} = 2 \to S_{\mathrm{QM}} = 4\kappa = 2\sqrt{2}$ (`PASS`).

## Доказательство (`Machine`): [Формальная верификация предела Цирельсона S_QM^2 = 2 * S_LHV^2 в Lean 4](../proofs/25b-tsirelson-bound-2sqrt2-from-kappa-lean4.md)

*Lean 4:* [`lean/MtCarrier/ReversibleComputing.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ReversibleComputing.lean) · `reversible_computing_zero_landauer_heat_and_paradox_resolutions_operator`

## Доказательство (`Text`): [Вывод лестницы Белла–Цирельсона (sqrt(2), 2, 2 sqrt(2)) из kappa = 1/sqrt(2)](../proofs/25b-tsirelson-bound-2sqrt2-from-kappa-text.md)

*Источник:* [`book/sources/chapters/04-macro.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/04-macro.tex)

По лемме [07b](../claims/07b-cuboctahedron-spheres-and-surface.md "") отношение вписанной и описанной сфер кубооктаэдра $O_2(3)$ равно $\kappa = 1/\sqrt{2}$, откуда $1/\kappa = c_0 / c = \sqrt{2}$ ([18c](../claims/18c-two-speeds-c0-and-c.md "")).


Для двух независимых (сепарабельных) состояний проекция диагонального вектора $O_2(3)$ на ось квадратной грани даёт предел $S_{\mathrm{prod}} = 1/\kappa = \sqrt{2}$. Классическая граница локальных скрытых переменных в $d = 3$ равна $S_{\mathrm{LHV}} = d - 1 = 2$.


Для противофазного двухчастичного синглета на $O_2(3)$ допустимый корреляционный радиус расширяется от вписанной сферы к описанной в $1/\kappa = \sqrt{2}$ раз, что даёт точный предел Цирельсона:


$$
S_{\mathrm{QM}} = \frac{S_{\mathrm{LHV}}}{\kappa} = 2\sqrt{2}, \qquad S_{\mathrm{QM}}^2 = \left(\frac{c_0}{c}\right)^2 S_{\mathrm{LHV}}^2 = 8.
$$

## Следствия

- [Continuous Quantum Mechanics (CQM): эффективная предельная теория](../theories/cqm.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[CQM]: Непрерывная квантовая механика (Continuous Quantum Mechanics)
*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
