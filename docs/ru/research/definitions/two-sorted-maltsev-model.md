# Двусортная алгебраическая система по А. И. Мальцеву (M -> T)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Definition` (`Definition`) · **Домен:** `model-theory` · **Сорт:** `M|T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Файл:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Wikidata / Справочники:** [`Q205464`](https://www.wikidata.org/wiki/Q205464)

## Предпосылки

- [Отсутствие внешнего наблюдателя (замкнутость природы по взаимодействиям)](../claims/01-no-external-observer.md)
- [Неделимость ячейки и конечность локального регистра Z_{2^m}](../claims/02b-finite-cell-register.md)

**Двусортная алгебраическая система (модель) $\mathfrak{A}$** в смысле А. И. Мальцева — алгебраическая структура с двумя носителями-сортами и парой структурно-согласованных отображений:

$$
\mathfrak{A} = \langle \mathcal{M},\ \mathcal{T};\ \pi_{\mathcal{M}\to\mathcal{T}},\ \iota_{\mathcal{T}\to\mathcal{M}} \rangle,
$$

где:

- $\mathcal{M}$ — **сорт дискретных конечных регистров** элементарных ячеек ([02b](../claims/02b-finite-cell-register.md));
- $\mathcal{T}$ — **сорт макропоказаний прибора**, усредняющего $N_{\mathrm{scale}}$ дискретных тактов и ячеек без выхода за пределы $\mathbb{Q}$;
- $\pi_{\mathcal{M}\to\mathcal{T}} : \mathcal{M} \to \mathcal{T}$ — рациональная параметризация Вейерштрасса с общим знаменателем (проекция микросостояний в гладкую шкалу);
- $\iota_{\mathcal{T}\to\mathcal{M}} : \mathcal{T} \to \mathcal{M}$ — линейная ретракция, удовлетворяющая тождеству:

$$
\iota_{\mathcal{T}\to\mathcal{M}} \circ \pi_{\mathcal{M}\to\mathcal{T}} = \mathrm{id}_{\mathcal{M}},
$$

полностью выражаемая в целочисленной арифметике регистров $\mathcal{M}$ без обращения к $\mathbb{R}$.

> **Замечание о границах модели:** на два сорта $\mathcal{M}$ и $\mathcal{T}$ делится исключительно математическое описание $\mathfrak{A}$, тогда как сама физическая природа $\mathfrak{U}$ едина ([01](../claims/01-no-external-observer.md)).

## Следствия

- [Постоянная тонкой структуры α_fs (сорт T)](fine-structure-constant-t.md)
- [Калибровочная связность (сорт T)](gauge-connection-t.md)
- [Голономия (сорт T)](holonomy-t.md)
- [Световой конус (сорт T)](light-cone-t.md)
- [Макроскопическая скорость света c (сорт T)](speed-of-light-t.md)
- [Спинор (сорт T)](spinor-t.md)
- [Абстрактная машина Тьюринга АМТ (сорт T)](turing-machine-t.md)
- [Вихрь (сорт T)](vortex-t.md)
- [Число намотки (сорт T)](winding-number-t.md)
- [Мировая линия (сорт T)](world-line-t.md)
- [2026-12-19: Разделение определений по сортам через Entity -> (M, T)](../diary/2026-12-19-entity-and-two-sorted-definitions.md)
- [Барион-фотонное отношение η_B](../entities/baryon-asymmetry.md)
- [Предел Бекенштейна](../entities/bekenstein-bound.md)
- [Гипотеза Каталана (теорема Михэйлеску)](../entities/catalan-conjecture.md)
- [Космологическая постоянная Λ](../entities/cosmological-constant.md)
- [Уравнение Дирака](../entities/dirac-equation.md)
- [Уравнения Эйнштейна](../entities/einstein-field-equations.md)
- [Тождество Эйлера e^{iπ} + 1 = 0](../entities/euler-identity.md)
- [Число Эйлера e](../entities/eulers-number-e.md)
- [Постоянная тонкой структуры α_fs](../entities/fine-structure-constant.md)
- [Калибровочная связность](../entities/gauge-connection.md)
- [Гравитационная постоянная Ньютона G](../entities/gravitational-constant.md)
- [Бозон Хиггса](../entities/higgs.md)
- [Голономия](../entities/holonomy.md)
- [Мнимая единица i](../entities/imaginary-unit-i.md)
- [Световой конус](../entities/light-cone.md)
- [Уравнения Максвелла](../entities/maxwell-equations.md)
- [Мюон](../entities/muon.md)
- [Уравнения Навье–Стокса](../entities/navier-stokes-equations.md)
- [Нейтрино](../entities/neutrino.md)
- [Фотон](../entities/photon.md)
- [Число π](../entities/pi-constant.md)
- [Пион π⁰](../entities/pion-zero.md)
- [Постоянная Планка h](../entities/planck-constant.md)
- [Постоянная Ридберга (энергия связи водорода BE_H)](../entities/rydberg-constant.md)
- [Уравнение Шрёдингера](../entities/schrodinger-equation.md)
- [Предельная скорость распространения сигнала (c_0 и c)](../entities/speed-of-light.md)
- [Спинор](../entities/spinor.md)
- [Константа сильного взаимодействия α_s](../entities/strong-coupling-alpha-s.md)
- [Машина Тьюринга](../entities/turing-machine.md)
- [Вихрь](../entities/vortex.md)
- [Корпускулярно-волновой дуализм](../entities/wave-particle-duality.md)
- [Угол Вайнберга sin²θ_W](../entities/weinberg-angle.md)
- [Число намотки](../entities/winding-number.md)
- [Мировая линия](../entities/world-line.md)
- [Природная механотрансдукция на одеяле Маркова и сопряжение континуальной биомеханики тела (T) с дискретным коннектомом (M)](../next-steps/mechanotransduction-markov-blanket-and-body-connectome-bridge.md)
- [Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)](../operators/coboundary-operators.md)
- [Сопряжённые кограничные операторы d_0^dagger, d_1^dagger (кодифференциалы)](../operators/codifferential-operators.md)
- [Графовый оператор Дирака H_Dirac^FCC(Z) на координационных сферах ГЦК](../operators/fcc-graph-dirac-operator.md)
- [Оператор Лапласа (Delta_{O_2} / nabla^2)](../operators/laplace-operator.md)
- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)
- [Проективные операторы логарифма и рациональной степени на Z_4Q](../operators/projective-log2-exp2mant-z4q.md)
- [Оператор упругой деформации и дискретной кривизны Редже–Эйнштейна](../operators/regge-einstein-strain-operator.md)
- [Симплектический шаг Верле и полевые операторы Лагранжа и Гамильтона (L_world, H_world)](../operators/verlet-lagrangian-hamiltonian-operators.md)

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[АМТ]: Абстрактная машина Тьюринга
*[ГЦК]: Гранецентрированная кубическая решётка
