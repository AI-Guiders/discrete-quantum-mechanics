# Кубооктаэдр O_2(3) как координационная оболочка 12 соседей

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Definition` (`Definition`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Файлы:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean) · [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)
    - **Wikidata / Справочники:** [`Q847941`](https://www.wikidata.org/wiki/Q847941)

## Предпосылки

- [Физическое происхождение уравнения Каталана и единственность d = 3](../claims/03-catalan-equation.md)
- [Шаг эволюции строго по ближайшему двухосевому ребру](../claims/05-nearest-edge-step.md)

Для размерности $d = 3$ ([03](../claims/03-catalan-equation.md)) и шага эволюции строго по ближайшему двухосевому ребру ([05](../claims/05-nearest-edge-step.md)) координационная оболочка ячейки определяется множеством векторов:

$$
O_2(3) = \bigl\{\, \pm\mathbf{e}_i \pm \mathbf{e}_j \;\big|\; 1 \le i < j \le 3 \,\bigr\}.
$$

## Геометрические свойства

1.  По $4$ вершины квадрата лежат в каждой из трёх взаимно ортогональных координатных плоскостей ($xy$, $xz$, $yz$), что даёт координационное число:
    
    $$
    |O_2(3)| = \binom{3}{2} \cdot 2^2 = 12.
    $$

2.  Это серединные точки $12$ рёбер куба вокруг центра $(0,0,0)$ — архимедов многогранник **кубооктаэдр** ($6$ квадратных граней и $8$ равносторонних треугольных граней), порождающий ГЦК-решётку $\Lambda_{\mathrm{FCC}}$.

3.  Расстояние от центра до всех $12$ вершин и между любыми соседними вершинами оболочки одинаково и равно $\sqrt{2}$.

## Следствия

- [Совпадение числа плоскостей вращения O_2(3) с размерностью d = 3](../claims/06-cuboctahedron-so3-dimension.md)
- [Изотропия второго момента и сцепление четвёртого момента на O_2(3)](../claims/07-cuboctahedron-laplacian-isotropy.md)
- [Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](../claims/07b-cuboctahedron-spheres-and-surface.md)
- [Теорема A1: каузальность одношаговой эволюции на O_2(3)](../claims/08a-a1-causality.md)
- [Теорема A2: локальность и центральная симметрия O_2(3)](../claims/08b-a2-locality.md)
- [Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](../claims/09a-a5-vacuum-floor.md)
- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](../claims/11c-a8-heisenberg-deadband-41.md)
- [Теорема A9: дискретные условия Коши–Римана и пифагоров ротатор](../claims/12c-a9-discrete-cauchy-riemann.md)
- [Теорема M_hat = 97: полное число каналов кулоновской силы](../claims/15a-coulomb-force-channels-m97.md)
- [Три слоя плотности и минимальный радиус одевания ореола R_dress = dx](../claims/16b-floor1-dressing-radius-and-cloud.md)
- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](../claims/17a-c13-clique-atlas-k4-k5.md)
- [Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)](../claims/18b-planck-si-bridge.md)
- [Лемма: нулевой след безмассовой упругой волны Tr(h^wave) = 0](../claims/20-incompressible-traceless-wave-lemma.md)
- [Равенство gamma_PPN = 1 и отклонение света из тензорного тождества O_2(3)](../claims/20b-gravity-ppn-gamma-1-light-deflection.md)
- [Лемма: симметрия тензора деформации h_ij и 6 степеней свободы](../claims/20f-symmetric-strain-tensor-dof-lemma.md)
- [Ёмкости атомных подоболочек (s, p, d, f) из инвариантов O_2(3)](../claims/atomic-subshells-spdf.md)
- [Геометрическая фрустрация K₄ и масштабный закон 5:6:7 трёх типов жизни](../claims/bio-frustration-567-three-life-types.md)
- [Мембранные потенциалы, окна фотосинтеза и капсиды 10T+2 трёх миров](../claims/bio-membrane-photosynthesis-capsid-harmony.md)
- [Структурный фактор O_2(3) и устойчивый закон дисперсии в зоне Бриллюэна](../claims/brillouin-dispersion-o2-3-stability.md)
- [Двудольный перенос голономии между квадратными и треугольными гранями кубооктаэдра O_2(3) и точный потолок |Q_top| <= 6](../claims/cuboctahedron-bipartite-holonomy-transfer-and-ceiling-6.md)
- [Дискретная функция Грина и самосопряжённость графового оператора Дирака на ГЦК](../claims/fcc-dirac-green-function.md)
- [Преодоление предела Ландауэра и 12-лучевой демон Максвелла без памяти](../claims/landauer-bypass-and-maxwell-demon-o2-3.md)
- [Поузловое экранирование Z_eff и первые потенциалы ионизации первых двух периодов](../claims/node-screening-zeff-and-ionization.md)
- [Нагрузочная прямая, реактивная ортогональность, выпрямитель Гретца и диагонализация 12 катушек на Z/512Z](../claims/rotator-electrical-load-line-and-graetz-rectifier.md)
- [Ряд сферического сжатия Гаусса–Грина, межсферная ёмкость ГЦК и стенка отскока Паули](../claims/shell-compression-gauss-flux-and-pauli-rebound.md)
- [Гранецентрированная кубическая решётка Lambda_FCC](fcc-lattice.md)
- [Постоянная тонкой структуры α_fs (сорт M)](fine-structure-constant-m.md)
- [Голономия (сорт M)](holonomy-m.md)
- [Световой конус (сорт M)](light-cone-m.md)
- [Тактовая скорость звена c_0 (сорт M)](speed-of-light-m.md)
- [2026-12-19: Развилка ГЦК (кубооктаэдр) против ГПУ (антикубооктаэдр)](../diary/2026-12-19-03-fcc-vs-hcp-anticuboctahedron.md)
- [Зарядовые инварианты планетарных льдов](../next-steps/planetary-ices-shell-invariants.md)
- [Механизм переброса фазовой ветви на O_2(3) при касании барионных клик K_3 и сверка с бенчмарком КХД-инстантонов ATLAS](../next-steps/qcd-instanton-branch-flip.md)
- [Оболочечные зарядовые замыкания сверхпроводников и сплавов](../next-steps/superconductor-stoichiometric-shells.md)
- [Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)](../operators/coboundary-operators.md)
- [Сопряжённые кограничные операторы d_0^dagger, d_1^dagger (кодифференциалы)](../operators/codifferential-operators.md)
- [Оператор шага эволюции g : C -> C](../operators/evolution-law-g.md)
- [Графовый оператор Дирака H_Dirac^FCC(Z) на координационных сферах ГЦК](../operators/fcc-graph-dirac-operator.md)
- [Четырёхканальный нильпотентный каскадный оператор M_chan = I_4 + N_nil](../operators/four-channel-nilpotent-cascade-operator.md)
- [Оператор евклидова расщепления голономии (ветвь k_e и остаток A_e)](../operators/holonomy-branch-split-operator.md)
- [Оператор Лапласа (Delta_{O_2} / nabla^2)](../operators/laplace-operator.md)
- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)
- [Проективные операторы логарифма и рациональной степени на Z_4Q](../operators/projective-log2-exp2mant-z4q.md)
- [Оператор упругой деформации и дискретной кривизны Редже–Эйнштейна](../operators/regge-einstein-strain-operator.md)
- [Задача: число узлов k-й координационной сферы кубооктаэдра 10k^2 + 2](../problems/cuboctahedron-shell-capacity-10k2-2.md)
- [Задача: отбор объединений орбит Мура по делимости (1 + z) | 520](../problems/moore-orbits-isotropy-divisibility.md)

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
