# Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `47/172` · **Язык:** `ru-RU`

## Предпосылки

- [Естественная система единиц от одной ступени действия A_0](18a-natural-units-ladder.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Постоянная тонкой структуры α_fs (сорт T)](../definitions/fine-structure-constant-t.md)
- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)

## Утверждение

При отождествлении шага решётки с планковской длиной $dh := \ell_P$ геометрический коэффициент вписанной и описанной сфер однотактового кубооктаэдра $\kappa = R_{\mathrm{in}}/R_{\mathrm{out}} = 1/\sqrt{2}$ однозначно связывает естественные масштабы дискретного сорта $\mathcal{M}$ с единицами системы СИ в $\mathcal{T}$:

$$
dt = \kappa\,t_P = \frac{t_P}{\sqrt{2}}, \qquad
E_0 = \kappa\,E_P = \frac{E_P}{\sqrt{2}}, \qquad
c = \kappa\,c_0 \implies c_0 = \sqrt{2}\,c.
$$

## Доказательство (`Text`): [Текстовое доказательство планковской сшивки с системой СИ](../proofs/18b-planck-si-bridge-text.md)

*Источник:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

На ГЦК-решётке $O_2(3)$ изотропный сферический фронт вписан в однотактовый кубооктаэдр с отношением радиусов $\kappa = 1/\sqrt{2}$ ([07b](../claims/07b-cuboctahedron-spheres-and-surface.md)), поэтому макроскопическая скорость света $c$ связана с тактовой скоростью переноса по ребру $c_0 = \ell_P / dt$ соотношением $c = \kappa\,c_0$.

При отождествлении $dh = \ell_P$ расчёт в задаче [размерной лестницы и планковской сшивки](../problems/planck-si-units-ladder.md) даёт точные переходные коэффициенты к единицам СИ:

$$
dt = \kappa\,t_P, \qquad E_0 = \kappa\,E_P, \qquad m_{\arg} = \kappa\,m_P.
$$

Постоянная тонкой структуры $\alpha_{\mathrm{fs}}$ при этом остаётся безразмерной ($[\alpha_{\mathrm{fs}}] = 1$), а элементарный заряд $e_0$ ([определение](../definitions/fine-structure-constant-t.md)) служит переводным множителем от целого числа намотки $n \in \mathbb{Z}$ к кулонам.

## Следствия

- [Сверка разрядности регистра ячейки с пределом Бекенштейна: девять бит укладываются, ⌊B_V⌋ = 9](04e-cell-register-bekenstein-check.md)
- [Отношение скоростей c_0 / c = sqrt(2) и запрет кинематического доступа к c_0 из T](18c-two-speeds-c0-and-c.md)
- [Гравитация как упругая деформация океана и дискретный тензор Эйнштейна](20a-gravity-elastic-regge-einstein.md)
- [Распределение Бозе–Эйнштейна, закон Стефана–Больцмана и снятие УФ-катастрофы](bose-einstein-and-stefan-boltzmann-no-uv.md)
- [Электрослабая полка Этажа 2 и лестница масс v, m_H, m_t](electroweak-scale-and-higgs-mass-ladder.md)
- [Безразмерная иерархия гравитации alpha_G через alpha_fs^20](gravitational-coupling-hierarchy-alpha-g.md)
- [Двухфотонное время жизни пара-позитрония и масштабный мост аннигиляции M -> T (серия CE-A)](para-positronium-two-photon-lifetime-and-dipole-bridge.md)
- [2026-12-20: Естественные единицы, две скорости c_0/c = sqrt(2) и секунда без цезия](../diary/2026-12-20-08-natural-units-two-speeds-and-second.md)
- [Согласование сверки с пределом Бекенштейна и условия гравитационного не-схлопывания](../next-steps/bekenstein-cell-energy-non-collapse-consistency.md)
- [Сокращение массы в длительности кадра восприятия наблюдателя и межвидовой закон слияния мельканий](../next-steps/observer-perception-frame-mass-cancellation.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
