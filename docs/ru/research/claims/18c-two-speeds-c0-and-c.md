# Отношение скоростей c_0 / c = sqrt(2) и запрет кинематического доступа к c_0 из T

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Proposition`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `50/202` · **Язык:** `ru-RU`

## Предпосылки

- [Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](07b-cuboctahedron-spheres-and-surface.md)
- [Тактовая скорость звена c_0 (сорт M)](../definitions/speed-of-light-m.md)
- [Макроскопическая скорость света c (сорт T)](../definitions/speed-of-light-t.md)
- [Теорема A1: каузальность одношаговой эволюции на O_2(3)](08a-a1-causality.md)
- [Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)](18b-planck-si-bridge.md)

## Утверждение

В ГЦК-модели с отношением сфер кубооктаэдра $\kappa = R_{\mathrm{in}}/R_{\mathrm{out}} = 1/\sqrt{2}$:

1.  тактовая скорость звена $c_0$ в $\mathcal{M}$ ([определение](../definitions/speed-of-light-m.md)) и макроскопическая скорость света $c$ в $\mathcal{T}$ ([определение](../definitions/speed-of-light-t.md)) связаны жёстким геометрическим отношением
    
    $$
    \frac{c_0}{c} = \frac{1}{\kappa} = \sqrt{2},
    $$
    
    причём $\kappa$ определяется геометрией $O_2(3)$, а не является свободным параметром;

2.  неравенство $c_0 > c$ **не** порождает в $\mathcal{T}$ состояний со сверхсветовой групповой скоростью $v > c$, так как наблюдатель в $\mathcal{T}$ не имеет прямого кинематического доступа к отдельному тактовому звену в $\mathcal{M}$.

## Доказательство (`Computational`): [CE-M-00 / CE-M-01: две скорости (c_0 = sqrt(2) c) и макросветовой конус](../proofs/18c-two-speeds-c0-and-c-experimental.md)

*Источник:* [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

*Критерий фальсификации:* Обнаружение сверхсветовой групповой сигнализации v > c в макронаблюдаемых сорта T после осреднения B_N либо отклонение c_0 / c от sqrt(2) при сшивке с СИ.

*Параметры:* параметры `suites: Kappa_bottom_up, t_macro; B_N (N >= 1)`

1.  **CE-M-00 (`Kappa_bottom_up`):** независимая сшивка такта $dt = t_P / \sqrt{2}$ и шага $dh = \ell_P$ воспроизводит скорость света $c = \kappa\,c_0 = c_0 / \sqrt{2}$ без кругового ввода констант СИ.
2.  **CE-M-01 (suite `t_macro`):** прогон волновых пакетов в 3D-автомате после пространственного осреднения $\mathcal{B}_N$ ($N \ge 1$) подтверждает изотропный фронт со скоростью $c$ без превышения светового конуса.

## Доказательство (`Machine`): [Машинное доказательство операторного отношения c_0/c (UnifiedOperators.lean)](../proofs/18c-two-speeds-c0-and-c-lean4.md)

*Lean 4:* [`lean/MtCarrier/UnifiedOperators.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/UnifiedOperators.lean) · `quantum_entanglement_c0_causal_holonomy_and_tsirelson_bound`

## Доказательство (`Text`): [Текстовое доказательство отношения c_0 / c = sqrt(2) и запрета доступа к c_0](../proofs/18c-two-speeds-c0-and-c-text.md)

*Источник:* [`book/sources/chapters/01-carrier/sec-two-c.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/01-carrier/sec-two-c.tex)

1.  **Геометрическое отношение $c_0 / c = \sqrt{2}$:** за один такт $\Delta t$ локальное обновление состояния в сорте $\mathcal{M}$ переносится вдоль $12$ рёберных связей кубооктаэдра $O_2(3)$ с радиусом описанной сферы $R_{\mathrm{out}} = \sqrt{2}$ (в единицах полуцелочисленной ГЦК-сетки). Максимальный изотропный волновой фронт, вписанный в однотактовую оболочку $O_2(3)$, по лемме [07b](../claims/07b-cuboctahedron-spheres-and-surface.md) имеет радиус $R_{\mathrm{in}} = 1$, откуда $\kappa = R_{\mathrm{in}} / R_{\mathrm{out}} = 1/\sqrt{2}$. При сшивке с макроскопическим световым конусом ([18b](../claims/18b-planck-si-bridge.md)):
    
    $$
    c = \kappa\,c_0 \quad\Longrightarrow\quad \frac{c_0}{c} = \frac{1}{\kappa} = \sqrt{2}.
    $$

2.  **Запрет сверхсветового доступа к $c_0$ из $\mathcal{T}$:** любой макроскопический прибор в сорте $\mathcal{T}$ извлекает наблюдаемые через линейный оператор осреднения $\mathcal{B}_N$ ([14](../claims/14-measurement-commutativity-bn.md)) на пространственных масштабах $N \gg 1$. Поскольку $\mathcal{B}_N$ усредняет по всем $12$ направлениям на каждом шаге и в силу каузальности $A_1$ ([08a](../claims/08a-a1-causality.md)) ни одно изотропное возмущение не может выходить за вписанную сферу радиуса $c\,\Delta t$, групповая скорость переноса сигнала в $\mathcal{T}$ ограничена сверху величиной $c$: замена $c \mapsto c_0$ не входит в допустимые проекции $\pi_{\mathcal{M}\to\mathcal{T}}$.

## Следствия

- [Геометрическая лестница Белла–Цирельсона (sqrt(2), 2, 2 sqrt(2)) из kappa](25b-tsirelson-bound-2sqrt2-from-kappa.md)
- [Дискретное уравнение Клейна–Гордона–Фока на O_2(3): обратимость, энергия Верле, предел c_0 и коротковолновой потолок](discrete-klein-gordon.md)
- [Двухэпоховое прохождение затравки IV(3) = 263 через полупериодное горлышко Паули t = 256 (CE-C-04)](iv263-two-epoch-pauli-bottleneck.md)
- [Расщепление масс нуклонов: древесное m_n = m_p + 2 m_e и одетое (m_n - m_p)/m_e = 81/32](neutron-mass-splitting-81-32.md)
- [2026-12-20: Естественные единицы, две скорости c_0/c = sqrt(2) и секунда без цезия](../diary/2026-12-20-08-natural-units-two-speeds-and-second.md)
- [Сокращение массы в длительности кадра восприятия наблюдателя и межвидовой закон слияния мельканий](../next-steps/observer-perception-frame-mass-cancellation.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)
- [Специальная теория относительности (СТО)](../theories/special-relativity.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
