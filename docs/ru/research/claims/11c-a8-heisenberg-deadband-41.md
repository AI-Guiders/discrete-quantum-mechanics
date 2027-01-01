# Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `23/202` · **Язык:** `ru-RU`

## Предпосылки

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md)

## Утверждение

Полный фазовый бюджет $13$-узлового ядра $B_1(3)$ задаёт целочисленный порог дискретности $\Delta\varphi_{\mathrm{disc}}(3) = 41$: движение с $|\Phi| < 41$ бездиссипативно, а при $|\Phi| \ge 41$ реализуется линейный макропредел ($A_8$).

## Доказательство (`Machine`): [Машинное доказательство A8 и единственности делимости 41 в Lean 4](../proofs/11c-a8-heisenberg-deadband-41-lean4.md)

*Lean 4:* [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean) · `a8_heisenberg_deadband_41, a6_a8_gate_pauli_ceiling_256_and_heisenberg_deadband_41`

## Доказательство (`Text`): [Доказательство порога дискретности 41 и мёртвой зоны Гейзенберга A8](../proofs/11c-a8-heisenberg-deadband-41-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1.  **Происхождение числа $533$ и порога $41$:** в $d = 3$ полный однотактовый бюджет складывается из мощности фазового кольца $N_{\mathrm{ring}} = 512$ ([04a](../claims/04a-z512-phase-ring.md)), числа узлов локального ядра $N_\varphi(3) = 1 + 12 = 13$ ([определение $O_2(3)$](../definitions/cuboctahedron-o2-3.md)) и числа октантов плотного заполнения $2^3 = 8$:
    
    $$
    512 + 13 + 8 = 533 = 13 \times 41.
    $$
    
    Равномерное распределение этого бюджета по $N_\varphi(3) = 13$ узлам ядра $B_1(3)$ даёт точный целочисленный квант порога $\Delta\varphi_{\mathrm{disc}}(3) = 533 / 13 = 41$ тик.

2.  **Действие затвора дискретности:** пусть $\Phi_0 \in (-256, 256]$ — свёрнутый фазовый импульс шага. Затвор дискретности определяет число пороговых квантов $\widehat{n}_E := \lfloor |\Phi_0| / 41 \rfloor$ и выходной сдвиг:
    
    $$
    \Phi = \mathbf{1}_{\widehat{n}_E \ge 1} \cdot \Phi_0.
    $$
    
    - При $|\Phi_0| < 41$ имеем $\widehat{n}_E = 0$, откуда $\Phi = 0$: подпороговые флуктуации не вызывают сдвига фазы на кольце (бездиссипативная мёртвая зона).
    - При $|\Phi_0| \ge 41$ имеем $\widehat{n}_E \ge 1$, откуда $\Phi = \Phi_0$, что переводит узел в линейный надпороговый режим эволюции.

## Следствия

- [Теорема A16: стационарность фермионного запрета Паули](11e-a16-pauli-exclusion.md)
- [Два внутренних регистра занятой ячейки (b = 1) и лестница энергии n_E = floor(|Phi| / 41)](16a-floor0-energy-ladder-ne.md)
- [Естественная система единиц от одной ступени действия A_0](18a-natural-units-ladder.md)
- [Второе и третье начала термодинамики при обратимой микродинамике](21e-second-and-third-laws-of-thermodynamics.md)
- [Границы применимости непрерывной квантовой механики (CQM)](25a-cqm-applicability-hoare-triple.md)
- [Инфракрасный порог сильной связи alpha_s^(IR) = 123/1024 и размерная трансмутация](alpha-s-ir-threshold-and-dimensional-transmutation.md)
- [Сбалансированный троичный 4-тритный кодек в коридоре Гейзенберга [-40, +40], бабочка Грея и запорный экран 833](balanced-ternary-4trit-subthreshold-codec-and-shield-833.md)
- [Каноническая пара фазы и шов замыкания окружности](canonical-phase-pair-and-seam-21.md)
- [Эйлеровы инварианты трёх клеточных комплексов {2, 0, 41} и аналитический правый обратный компилятор](cellular-complex-euler-invariants-and-inverse-compiler.md)
- [Киральный фазовый храповик целочисленного округления и контраст просветления барьера (25, 587, 833)](chiral-floor-phase-ratchet-and-plaquette-accumulator.md)
- [Шаг кольца mod 512: факты CL-1 – CL-8](cl-ring-step-eight-facts.md)
- [Ограниченный спектр оператора энергии в 6 квадратах](energy-operator-spectrum-0-to-6-squares.md)
- [Канальный потолок времени удержания возбуждений на Этаже 1](floor1-excitation-channel-lifetime-ceiling.md)
- [Четыре физических барьера обращения причинного конуса внутренним вычислителем (невозможность демона Лапласа)](four-causal-cone-inversion-barriers-laplace-demon.md)
- [Замок делимости Гейзенберга на d = 3](heisenberg-divisibility-lock-d3.md)
- [Бездиссипативный коридор Гука ниже порога 41](hooke-lossless-corridor-41.md)
- [Преодоление предела Ландауэра и 12-лучевой демон Максвелла без памяти](landauer-bypass-and-maxwell-demon-o2-3.md)
- [Аддитивный гомоморфизм многокомпонентной внешней среды и достаточность одеяла Маркова](markov-blanket-environment-homomorphism.md)
- [Ряд сферического сжатия Гаусса–Грина, межсферная ёмкость ГЦК и стенка отскока Паули](shell-compression-gauss-flux-and-pauli-rebound.md)
- [Пороговое происхождение правила Борна на 13 фазовых классах вакуума](threshold-born-rule.md)
- [Селективность Хюккеля и Вудворда–Хоффмана на кольце Z_512](woodward-hoffmann-huckel-selectivity.md)
- [Трёхрежимный пороговый оператор инволюций на Z_4, синонимический буфер 15/16 и противофазное гашение нечётного тока](z4-threshold-mutation-regimes-and-counterphase-current-cancellation.md)
- [Естественные координаты дискретного сорта M (dh, dt и регистр ячейки)](../definitions/natural-coordinates.md)
- [Автономный отбор шести биометаллов в тетрапиррольной клетке N_4](../next-steps/24b-tetrapyrrole-biometal-selection.md)
- [Дискретный аналог критерия Лоусона из одного такта g (счёт 81/512 в M и переход к T)](../next-steps/discrete-lawson-criterion-on-m-from-g.md)
- [Топологические фазы морфогенеза, шестислойная кортикальная колонка (42, 147, 41) и обратный компилятор фенотипа](../next-steps/morphogenesis-topologies-and-cortical-column-41.md)
- [Механизм переброса фазовой ветви на O_2(3) при касании барионных клик K_3 и сверка с бенчмарком КХД-инстантонов ATLAS](../next-steps/qcd-instanton-branch-flip.md)
- [Три режима насыщения мутагенеза, эпигенетический сдвиг CpG и противофазная терапия Bio-CAD](../next-steps/saturation-mutagenesis-and-counterphase-bio-cad.md)
- [Бесфононная кремниевая фотовольтаика: деление синего кванта 441 -> 2 x 882 нм, замок тетрацена 128 и пассивация Паули](../next-steps/singlet-fission-silicon-photovoltaics-128-lock.md)
- [Пороговый затвор Гейзенберга–Паули Phi_gate и оператор энергии n_E](../operators/heisenberg-pauli-gate-and-energy-operator.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)
- [Теория возмущений (квантовая механика)](../theories/perturbation-theory.md)

*[CQM]: Непрерывная квантовая механика (Continuous Quantum Mechanics)
*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
