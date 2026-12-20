# Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `36/171` · **Язык:** `ru-RU`

## Предпосылки

- [Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](07b-cuboctahedron-spheres-and-surface.md)
- [Теорема M_hat = 97: полное число каналов кулоновской силы](15a-coulomb-force-channels-m97.md)
- [Постоянная тонкой структуры α_fs (сорт M)](../definitions/fine-structure-constant-m.md)

## Утверждение

По чисто геометрическим инвариантам однотактового кубооктаэдра $O_2(3)$ — отношению вписанной и описанной сфер $\kappa = R_{\mathrm{in}}/R_{\mathrm{out}}$, числу вершин $z = |O_2(3)|$, показателю мягкой грани $d_{\mathrm{soft}} = (1 - \kappa^6)/\kappa^6$ и числу каналов силы $\hat M = 1 + z/\kappa^6$ ([15a](15a-coulomb-force-channels-m97.md)) — постоянная тонкой структуры задаётся в поле $\mathbb{Q}(\kappa)$ без единой эмпирической константы или подгоночного числа:

$$
\alpha_{\mathrm{fs}}
= \frac{d_{\mathrm{soft}}\,\hat M^{2}\,\kappa\,\bigl(d_{\mathrm{soft}}\,\hat M + \kappa\bigr)}
{d_{\mathrm{soft}}^{2}\,\hat M^{4} - d_{\mathrm{soft}}\,\hat M\,\kappa^{3} - (d_{\mathrm{soft}} + 1)}.
$$

В $d = 3$ ($\kappa = 1/\sqrt{2}$, $z = 12 \implies d_{\mathrm{soft}} = 7$, $\hat M = 97$) это алгебраическое число поля $\mathbb{Q}(\sqrt{2})$ даёт $\alpha_{\mathrm{fs}}^{-1} = 137{,}03599918685\ldots$ (отклонение $+7{,}2\times 10^{-11}$ от CODATA-2022) и точную целую часть $\lfloor\alpha_{\mathrm{fs}}^{-1}\rfloor = 137$.

## Доказательство (`Benchmark`): [CE-M-02: безпараметрическая сверка alpha_fs^-1 с CODATA-2022](../proofs/15b-fine-structure-alpha-q-sqrt2-experimental.md)

*Источник:* [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

*Критерий фальсификации:* Экспериментальное расхождение alpha_fs^-1 с 137.03599918685..., необъяснимое в Q(sqrt(2)) без свободных параметров (отклонение относительно CODATA-2022 составляет +7.2e-11).

*Погрешность / мера согласия:* +7.2e-11 (0.47 sigma)

Сверка алгебраического значения $\alpha_{\mathrm{fs}}^{-1} = 137{,}03599918685\ldots$ из инвариантов $(\hat M, d_{\mathrm{soft}}, \kappa) = (97, 7, 1/\sqrt{2})$ с рекомендованным значением CODATA-2022 ($\alpha_{\mathrm{fs}}^{-1} = 137{,}035999177(21)$) даёт относительное расхождение $+7{,}2 \times 10^{-11}$ ($0{,}47\sigma$) без единого подгоночного параметра.

## Доказательство (`Machine`): [Машинное доказательство рационализации alpha_fs и целой части 137 (ContinuumPhysics.lean)](../proofs/15b-fine-structure-alpha-q-sqrt2-lean4.md)

*Lean 4:* [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean) · `alpha_fs_exact_z_sqrt2_canonical_form_and_floor_137`

## Доказательство (`Text`): [Вывод аргументов, сведение к задаче в Q(sqrt(2)) и статус анзаца alpha_fs](../proofs/15b-fine-structure-alpha-q-sqrt2-text.md)

*Источник:* [`book/sources/chapters/07-alpha.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/07-alpha.tex)

По лемме [07b](../claims/07b-cuboctahedron-spheres-and-surface.md) отношение вписанной и описанной сфер кубооктаэдра $O_2(3)$ равно $\kappa = 1/\sqrt{2}$, откуда $\kappa^2 = 1/2$ и $\kappa^6 = 1/8$. По теореме [15a](../claims/15a-coulomb-force-channels-m97.md) при $z = |O_2(3)| = 12$ эти геометрические инварианты однозначно фиксируют число каналов силы и показатель мягкой грани:

$$
\hat M = 1 + \frac{z}{\kappa^6} = 97, \qquad d_{\mathrm{soft}} = \frac{1 - \kappa^6}{\kappa^6} = 7.
$$

Подстановка $(\hat M, d_{\mathrm{soft}}, \kappa) = (97, 7, 1/\sqrt{2})$ в формулу утверждения и доказательство оценки $137 < \alpha_{\mathrm{fs}}^{-1} < 138$ выполнены в задаче [приведения $\alpha_{\mathrm{fs}}^{-1}$ к $\mathbb{Q}(\sqrt{2})$](../problems/alpha-fs-q-sqrt2-reduction.md):

$$
\alpha_{\mathrm{fs}}^{-1} = \frac{17\,351\,739\,044 - 679\sqrt{2}}{131\,726 + 89\,441\,954\sqrt{2}} = 137{,}03599918685\ldots \in (137, 138).
$$

Как явно отмечено в `book/sources/chapters/07-alpha.tex`, сама дробно-рациональная комбинация от $(\hat M, \kappa, d_{\mathrm{soft}})$ является мотивированным анзацем разложения, а не единственно возможным выводом из локальной динамики; проверяется он совпадением с CODATA-2022 до $+7{,}2 \times 10^{-11}$ без подгоночных параметров.

## Следствия

- [Механизм массы покоя: внутренний зигзаг Arg-натяжения без фундаментального поля Хиггса](16-zigzag-mass-mechanism.md)
- [Калибровочный сектор: угол Вайнберга sin^2(theta_W) и сильная связь alpha_s](17d-electroweak-and-strong-couplings.md)
- [Электрослабая полка Этажа 2 и лестница масс v, m_H, m_t](electroweak-scale-and-higgs-mass-ladder.md)
- [Дискретная функция Грина и самосопряжённость графового оператора Дирака на ГЦК](fcc-dirac-green-function.md)
- [Сверхтонкое расщепление водорода 21 см из лестницы масс и магнитного момента клики K_3](hydrogen-21cm-hyperfine-splitting-from-mass-ladder.md)
- [Энергия Ридберга водорода и переход Лайман-альфа](hydrogen-rydberg-and-lyman-alpha.md)
- [Поузловое экранирование Z_eff и первые потенциалы ионизации первых двух периодов](node-screening-zeff-and-ionization.md)
- [Двухфотонное время жизни пара-позитрония и масштабный мост аннигиляции M -> T (серия CE-A)](para-positronium-two-photon-lifetime-and-dipole-bridge.md)
- [2026-12-19: Счёт каналов M_hat = 97, мягкая грань d_soft = 7 и ловушка знаков](../diary/2026-12-19-06-alpha-m97-dsoft7-and-digit-trap.md)
- [Барион-фотонное отношение Вселенной eta_B = (45/208) alpha_fs^4](../next-steps/23c-baryon-asymmetry-eta-b.md)
- [Делитель водородной связи N_HB = 63 и три планетарных окна жизни (7 : 2 : 1)](../next-steps/24a-hydrogen-bond-and-life-windows.md)
- [Графовый оператор Дирака H_Dirac^FCC(Z) на координационных сферах ГЦК](../operators/fcc-graph-dirac-operator.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)
- [Квантовая теория поля и Стандартная модель (КТП / QFT)](../theories/quantum-field-theory.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
