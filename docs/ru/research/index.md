# Исследовательский граф DQM (OKF / OSN)

Страницы этого раздела **автоматически сгенерированы** скриптом `tools/research.csx` поверх `OpenKnowledgeFormat` из единого источника — OKF-бандла `research/`.

## Единая теория

- **[Discrete Quantum Mechanics (DQM): Единое естествознание](theories/dqm.md)** (`sort: M|T`)
  - **Предусловие `{P}`:** U замкнута по взаимодействиям (нет внешнего наблюдателя и внешней памяти); элементарный объём ячейки S_cell неделим
  - **Постусловие `{Q}`:** d = 3 (1 + 2^d = d^2), конечный 9-битный регистр Z_512, решётка O_2(3) (12 соседей), обратимая двухтактовая локальная эволюция

## Топологическая цепь утверждений (`Claim Graph`)

| № | Домен | Сорт | Вид | Утверждение | Предпосылки (`depends_on`) | Следствия |
| :---: | :--- | :---: | :--- | :--- | :--- | :--- |
| 1 | `foundations` | `M` | `Axiom` | [01. Отсутствие внешнего наблюдателя (замкнутость природы по взаимодействиям)](claims/01-no-external-observer.md) | — | [02a](claims/02a-no-external-memory.md), [12a](claims/12a-a10-flux-quantization.md) |
| 2 | `foundations` | `M` | `Theorem` | [02a. Отсутствие внешней памяти у физической природы](claims/02a-no-external-memory.md) | [01](claims/01-no-external-observer.md) | [02b](claims/02b-finite-cell-register.md), [02c](claims/02c-reversible-two-step-evolution.md) |
| 3 | `foundations` | `M` | `Theorem` | [02b. Неделимость ячейки и конечность локального регистра Z_{2^m}](claims/02b-finite-cell-register.md) | [02a](claims/02a-no-external-memory.md) | [02c](claims/02c-reversible-two-step-evolution.md), [03](claims/03-catalan-equation.md), [04d](claims/04d-cell-register-bitwidth.md), [05](claims/05-nearest-edge-step.md) |
| 4 | `foundations` | `M` | `Theorem` | [02c. Обратимость и двухтактовость локальной эволюции](claims/02c-reversible-two-step-evolution.md) | [02a](claims/02a-no-external-memory.md), [02b](claims/02b-finite-cell-register.md) | [08a](claims/08a-a1-causality.md), [10](claims/10-symplectic-verlet-a13.md) |
| 5 | `foundations` | `M` | `Theorem` | [03. Физическое происхождение уравнения Каталана и единственность d = 3](claims/03-catalan-equation.md) | [02b](claims/02b-finite-cell-register.md) | [04b](claims/04b-vacuum-quantum-mu-vac.md), [04d](claims/04d-cell-register-bitwidth.md) |
| 6 | `foundations` | `M` | `Corollary` | [04d. Следствие: разрядность локального регистра ячейки m = 9 бит](claims/04d-cell-register-bitwidth.md) | [02b](claims/02b-finite-cell-register.md), [03](claims/03-catalan-equation.md) | [04a](claims/04a-z512-phase-ring.md), [22a](claims/22a-periodic-shells-and-noble-gases.md) |
| 7 | `foundations` | `M` | `Corollary` | [04a. Следствие: мощность фазового кольца N_ring = 512 (Z_512)](claims/04a-z512-phase-ring.md) | [04d](claims/04d-cell-register-bitwidth.md) | [04b](claims/04b-vacuum-quantum-mu-vac.md), [04c](claims/04c-square-face-l1-identity.md), [08c](claims/08c-a15-iv263-seed.md), [09a](claims/09a-a5-vacuum-floor.md), [09b](claims/09b-a3-unitarity.md), [10](claims/10-symplectic-verlet-a13.md), [11a](claims/11a-a7-density-ceiling.md), [11b](claims/11b-a6-pauli-ceiling-mixing.md), [12a](claims/12a-a10-flux-quantization.md), [15a](claims/15a-coulomb-force-channels-m97.md), [17e](claims/17e-weak-decay-channels-without-pi3.md), [18d](claims/18d-second-without-cesium.md), [22c](claims/22c-gold-197-bezout-lock.md), [22d](claims/22d-chemical-bond-saddle-128-and-hess-law.md) |
| 8 | `foundations` | `M` | `Theorem` | [04b. Вакуумный квант сдвига mu_vac = 1](claims/04b-vacuum-quantum-mu-vac.md) | [03](claims/03-catalan-equation.md), [04a](claims/04a-z512-phase-ring.md) | [08c](claims/08c-a15-iv263-seed.md), [09a](claims/09a-a5-vacuum-floor.md), [21e](claims/21e-second-and-third-laws-of-thermodynamics.md), [22b](claims/22b-nuclear-magic-shells-and-island-184.md), [24a](claims/24a-hydrogen-bond-and-life-windows.md) |
| 9 | `foundations` | `M` | `Lemma` | [04c. Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128](claims/04c-square-face-l1-identity.md) | [04a](claims/04a-z512-phase-ring.md) | [09a](claims/09a-a5-vacuum-floor.md), [12c](claims/12c-a9-discrete-cauchy-riemann.md), [22d](claims/22d-chemical-bond-saddle-128-and-hess-law.md), [22e](claims/22e-coherent-barrier-collapse-139.md), [23b](claims/23b-no-dark-matter-and-halo-16-3.md) |
| 10 | `lattice-geometry` | `M` | `Lemma` | [05. Шаг эволюции строго по ближайшему двухосевому ребру](claims/05-nearest-edge-step.md) | [02b](claims/02b-finite-cell-register.md) | [08a](claims/08a-a1-causality.md) |
| 11 | `lattice-geometry` | `M` | `Theorem` | [06. Совпадение числа плоскостей вращения O_2(3) с размерностью d = 3](claims/06-cuboctahedron-so3-dimension.md) | [cuboctahedron](definitions/cuboctahedron-o2-3.md) | [07](claims/07-cuboctahedron-laplacian-isotropy.md) |
| 12 | `lattice-geometry` | `M` | `Theorem` | [07. Изотропия второго момента и сцепление четвёртого момента на O_2(3)](claims/07-cuboctahedron-laplacian-isotropy.md) | [cuboctahedron](definitions/cuboctahedron-o2-3.md), [06](claims/06-cuboctahedron-so3-dimension.md) | [12d](claims/12d-a12-macro-isotropy.md), [20b](claims/20b-gravity-ppn-gamma-1-light-deflection.md), [21c](claims/21c-conservation-of-angular-momentum.md) |
| 13 | `foundations` | `M` | `Lemma` | [07b. Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](claims/07b-cuboctahedron-spheres-and-surface.md) | [cuboctahedron](definitions/cuboctahedron-o2-3.md) | [15b](claims/15b-fine-structure-alpha-q-sqrt2.md), [18c](claims/18c-two-speeds-c0-and-c.md), [20d](claims/20d-vacuum-catastrophe-cancellation-and-horizon-lambda.md), [25b](claims/25b-tsirelson-bound-2sqrt2-from-kappa.md) |
| 14 | `quantum-dynamics` | `M` | `Theorem` | [08a. Теорема A1: каузальность одношаговой эволюции на O_2(3)](claims/08a-a1-causality.md) | [02c](claims/02c-reversible-two-step-evolution.md), [05](claims/05-nearest-edge-step.md), [cuboctahedron](definitions/cuboctahedron-o2-3.md), [light](definitions/light-cone-m.md) | [08b](claims/08b-a2-locality.md), [16](claims/16-zigzag-mass-mechanism.md), [16b](claims/16b-floor1-dressing-radius-and-cloud.md), [18c](claims/18c-two-speeds-c0-and-c.md), [19a](claims/19a-navier-stokes-and-vortex-regularization.md) |
| 15 | `quantum-dynamics` | `M` | `Theorem` | [08b. Теорема A2: локальность и центральная симметрия O_2(3)](claims/08b-a2-locality.md) | [cuboctahedron](definitions/cuboctahedron-o2-3.md), [08a](claims/08a-a1-causality.md) | [08c](claims/08c-a15-iv263-seed.md), [17a](claims/17a-c13-clique-atlas-k4-k5.md), [21b](claims/21b-conservation-of-momentum.md) |
| 16 | `quantum-dynamics` | `M` | `Theorem` | [08c. Теорема A15: единственность начального 9-битного вектора IV(3) = 263](claims/08c-a15-iv263-seed.md) | [04a](claims/04a-z512-phase-ring.md), [04b](claims/04b-vacuum-quantum-mu-vac.md), [08b](claims/08b-a2-locality.md) | [23a](claims/23a-iv263-t2-86-vortex-plaquettes.md) |
| 17 | `quantum-dynamics` | `M` | `Theorem` | [09a. Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](claims/09a-a5-vacuum-floor.md) | [04a](claims/04a-z512-phase-ring.md), [04b](claims/04b-vacuum-quantum-mu-vac.md), [04c](claims/04c-square-face-l1-identity.md), [cuboctahedron](definitions/cuboctahedron-o2-3.md) | [09b](claims/09b-a3-unitarity.md), [10](claims/10-symplectic-verlet-a13.md), [20a](claims/20a-gravity-elastic-regge-einstein.md), [20d](claims/20d-vacuum-catastrophe-cancellation-and-horizon-lambda.md), [21e](claims/21e-second-and-third-laws-of-thermodynamics.md), [23b](claims/23b-no-dark-matter-and-halo-16-3.md) |
| 18 | `quantum-dynamics` | `M` | `Theorem` | [09b. Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](claims/09b-a3-unitarity.md) | [04a](claims/04a-z512-phase-ring.md), [09a](claims/09a-a5-vacuum-floor.md) | [09c](claims/09c-a4-spinor-coherence.md), [10](claims/10-symplectic-verlet-a13.md), [11a](claims/11a-a7-density-ceiling.md), [20](claims/20-incompressible-traceless-wave-lemma.md), [21d](claims/21d-discrete-noether-theorem.md) |
| 19 | `quantum-dynamics` | `M` | `Theorem` | [09c. Теорема A4: спинорная когерентность U(1) x SU(2)](claims/09c-a4-spinor-coherence.md) | [09b](claims/09b-a3-unitarity.md), [spinor](definitions/spinor-m.md) | [10](claims/10-symplectic-verlet-a13.md), [11d](claims/11d-a14-u1-cpt-symmetry.md) |
| 20 | `quantum-dynamics` | `M` | `Theorem` | [10. Теорема A13: единственность двухшагового симплектического закона Верле](claims/10-symplectic-verlet-a13.md) | [02c](claims/02c-reversible-two-step-evolution.md), [04a](claims/04a-z512-phase-ring.md), [09a](claims/09a-a5-vacuum-floor.md), [09b](claims/09b-a3-unitarity.md), [09c](claims/09c-a4-spinor-coherence.md) | [11b](claims/11b-a6-pauli-ceiling-mixing.md), [11d](claims/11d-a14-u1-cpt-symmetry.md), [13](claims/13-bijection-and-poincare-recurrence.md), [21a](claims/21a-conservation-of-energy.md), [21b](claims/21b-conservation-of-momentum.md) |
| 21 | `quantum-dynamics` | `M` | `Theorem` | [11a. Теорема A7: потолок плотности четверть-диска rho_q <= 4096](claims/11a-a7-density-ceiling.md) | [04a](claims/04a-z512-phase-ring.md), [09b](claims/09b-a3-unitarity.md) | [11e](claims/11e-a16-pauli-exclusion.md), [16](claims/16-zigzag-mass-mechanism.md), [19a](claims/19a-navier-stokes-and-vortex-regularization.md), [20](claims/20-incompressible-traceless-wave-lemma.md), [22e](claims/22e-coherent-barrier-collapse-139.md), [24a](claims/24a-hydrogen-bond-and-life-windows.md), [25a](claims/25a-cqm-applicability-hoare-triple.md) |
| 22 | `quantum-dynamics` | `M` | `Theorem` | [11b. Теорема A6: полупериод насыщения 256 и фазовое перемешивание](claims/11b-a6-pauli-ceiling-mixing.md) | [04a](claims/04a-z512-phase-ring.md), [10](claims/10-symplectic-verlet-a13.md) | [11c](claims/11c-a8-heisenberg-deadband-41.md), [21e](claims/21e-second-and-third-laws-of-thermodynamics.md) |
| 23 | `quantum-dynamics` | `M` | `Theorem` | [11c. Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](claims/11c-a8-heisenberg-deadband-41.md) | [cuboctahedron](definitions/cuboctahedron-o2-3.md), [11b](claims/11b-a6-pauli-ceiling-mixing.md) | [11e](claims/11e-a16-pauli-exclusion.md), [16a](claims/16a-floor0-energy-ladder-ne.md), [18a](claims/18a-natural-units-ladder.md), [19c](claims/19c-lattice-tunneling-and-born-rule.md), [21e](claims/21e-second-and-third-laws-of-thermodynamics.md), [24b](claims/24b-tetrapyrrole-biometal-selection.md), [25a](claims/25a-cqm-applicability-hoare-triple.md) |
| 24 | `quantum-dynamics` | `M` | `Theorem` | [11d. Теорема A14: калибровочная U(1)-инвариантность и C/P/T-симметрия](claims/11d-a14-u1-cpt-symmetry.md) | [09c](claims/09c-a4-spinor-coherence.md), [10](claims/10-symplectic-verlet-a13.md) | [19b](claims/19b-ginzburg-landau-and-nlse.md), [21d](claims/21d-discrete-noether-theorem.md) |
| 25 | `quantum-dynamics` | `M` | `Theorem` | [11e. Теорема A16: стационарность фермионного запрета Паули](claims/11e-a16-pauli-exclusion.md) | [11a](claims/11a-a7-density-ceiling.md), [11c](claims/11c-a8-heisenberg-deadband-41.md) | — |
| 26 | `electrodynamics` | `M` | `Theorem` | [12a. Теорема A10: целочисленное квантование потока и заряда](claims/12a-a10-flux-quantization.md) | [01](claims/01-no-external-observer.md), [04a](claims/04a-z512-phase-ring.md), [gauge](definitions/gauge-connection-m.md), [winding](definitions/winding-number-m.md) | [12b](claims/12b-a11-vortex-stability.md), [12c](claims/12c-a9-discrete-cauchy-riemann.md), [12e](claims/12e-discrete-faraday-law.md), [12f](claims/12f-discrete-ampere-gauss-electric.md), [14](claims/14-measurement-commutativity-bn.md), [21d](claims/21d-discrete-noether-theorem.md), [23a](claims/23a-iv263-t2-86-vortex-plaquettes.md) |
| 27 | `electrodynamics` | `M` | `Theorem` | [12b. Теорема A11: топологическая устойчивость вихрей](claims/12b-a11-vortex-stability.md) | [12a](claims/12a-a10-flux-quantization.md), [vortex](definitions/vortex-m.md) | — |
| 28 | `electrodynamics` | `M|T` | `Theorem` | [12c. Теорема A9: дискретные условия Коши–Римана и пифагоров ротатор](claims/12c-a9-discrete-cauchy-riemann.md) | [cuboctahedron](definitions/cuboctahedron-o2-3.md), [04c](claims/04c-square-face-l1-identity.md), [12a](claims/12a-a10-flux-quantization.md) | [12d](claims/12d-a12-macro-isotropy.md) |
| 29 | `electrodynamics` | `M|T` | `Theorem` | [12d. Теорема A12: макроизотропия дискретного лапласиана](claims/12d-a12-macro-isotropy.md) | [07](claims/07-cuboctahedron-laplacian-isotropy.md), [12c](claims/12c-a9-discrete-cauchy-riemann.md) | [21c](claims/21c-conservation-of-angular-momentum.md) |
| 30 | `electrodynamics` | `M` | `Theorem` | [12e. Дискретный закон Фарадея на гранях решётки](claims/12e-discrete-faraday-law.md) | [12a](claims/12a-a10-flux-quantization.md), [gauge](definitions/gauge-connection-m.md), [holonomy](definitions/holonomy-m.md), [coboundary](operators/coboundary-operators.md) | — |
| 31 | `electrodynamics` | `M` | `Theorem` | [12f. Вторая пара Максвелла как тождество скачков ветви k_e и n_f](claims/12f-discrete-ampere-gauss-electric.md) | [12a](claims/12a-a10-flux-quantization.md), [gauge](definitions/gauge-connection-m.md), [coboundary](operators/coboundary-operators.md) | [12g](claims/12g-discrete-charge-conservation.md) |
| 32 | `electrodynamics` | `M` | `Theorem` | [12g. Тождественное сохранение вихревого заряда без внешних источников](claims/12g-discrete-charge-conservation.md) | [12f](claims/12f-discrete-ampere-gauss-electric.md), [coboundary](operators/coboundary-operators.md) | — |
| 33 | `quantum-dynamics` | `M` | `Theorem` | [13. Сохранение информации, периодичность и возврат Пуанкаре](claims/13-bijection-and-poincare-recurrence.md) | [evolution](operators/evolution-law-g.md), [world](definitions/world-line-m.md), [10](claims/10-symplectic-verlet-a13.md) | [21e](claims/21e-second-and-third-laws-of-thermodynamics.md) |
| 34 | `model-theory` | `M->T` | `Theorem` | [14. Точная коммутативность оператора измерения B_N при конечном N >= 1](claims/14-measurement-commutativity-bn.md) | [measurement](operators/measurement-operator-bn.md), [coboundary](operators/coboundary-operators.md), [12a](claims/12a-a10-flux-quantization.md) | [19b](claims/19b-ginzburg-landau-and-nlse.md), [21a](claims/21a-conservation-of-energy.md), [21b](claims/21b-conservation-of-momentum.md), [21e](claims/21e-second-and-third-laws-of-thermodynamics.md) |
| 35 | `electrodynamics` | `M` | `Theorem` | [15a. Теорема M_hat = 97: полное число каналов кулоновской силы](claims/15a-coulomb-force-channels-m97.md) | [04a](claims/04a-z512-phase-ring.md), [cuboctahedron](definitions/cuboctahedron-o2-3.md), [fine](definitions/fine-structure-constant-m.md) | [15b](claims/15b-fine-structure-alpha-q-sqrt2.md), [17c](claims/17c-baryon-clique-k3-and-ckm.md), [22c](claims/22c-gold-197-bezout-lock.md) |
| 36 | `electrodynamics` | `M` | `Theorem` | [15b. Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](claims/15b-fine-structure-alpha-q-sqrt2.md) | [07b](claims/07b-cuboctahedron-spheres-and-surface.md), [15a](claims/15a-coulomb-force-channels-m97.md), [fine](definitions/fine-structure-constant-m.md) | [16](claims/16-zigzag-mass-mechanism.md), [17d](claims/17d-electroweak-and-strong-couplings.md), [23c](claims/23c-baryon-asymmetry-eta-b.md), [24a](claims/24a-hydrogen-bond-and-life-windows.md) |
| 37 | `quantum-dynamics` | `M->T` | `Theorem` | [16. Механизм массы покоя: внутренний зигзаг Arg-натяжения без фундаментального поля Хиггса](claims/16-zigzag-mass-mechanism.md) | [binary](definitions/binary-occupancy.md), [08a](claims/08a-a1-causality.md), [11a](claims/11a-a7-density-ceiling.md), [15b](claims/15b-fine-structure-alpha-q-sqrt2.md) | — |
| 38 | `quantum-dynamics` | `M` | `Theorem` | [16a. Два внутренних регистра занятой ячейки (b = 1) и лестница энергии n_E = floor(|Phi| / 41)](claims/16a-floor0-energy-ladder-ne.md) | [binary](definitions/binary-occupancy.md), [spinor](definitions/spinor-m.md), [11c](claims/11c-a8-heisenberg-deadband-41.md) | [16b](claims/16b-floor1-dressing-radius-and-cloud.md), [19c](claims/19c-lattice-tunneling-and-born-rule.md), [21a](claims/21a-conservation-of-energy.md), [21c](claims/21c-conservation-of-angular-momentum.md) |
| 39 | `quantum-dynamics` | `M` | `Theorem` | [16b. Три слоя плотности и минимальный радиус одевания ореола R_dress = dx](claims/16b-floor1-dressing-radius-and-cloud.md) | [16a](claims/16a-floor0-energy-ladder-ne.md), [cuboctahedron](definitions/cuboctahedron-o2-3.md), [08a](claims/08a-a1-causality.md) | [17a](claims/17a-c13-clique-atlas-k4-k5.md), [19a](claims/19a-navier-stokes-and-vortex-regularization.md) |
| 40 | `lattice-geometry` | `M` | `Theorem` | [17a. Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](claims/17a-c13-clique-atlas-k4-k5.md) | [cuboctahedron](definitions/cuboctahedron-o2-3.md), [08b](claims/08b-a2-locality.md), [16b](claims/16b-floor1-dressing-radius-and-cloud.md) | [17b](claims/17b-electron-rotor-1-1-4-7.md), [17c](claims/17c-baryon-clique-k3-and-ckm.md), [17d](claims/17d-electroweak-and-strong-couplings.md), [17e](claims/17e-weak-decay-channels-without-pi3.md), [20a](claims/20a-gravity-elastic-regge-einstein.md), [22a](claims/22a-periodic-shells-and-noble-gases.md), [22b](claims/22b-nuclear-magic-shells-and-island-184.md), [22c](claims/22c-gold-197-bezout-lock.md), [23a](claims/23a-iv263-t2-86-vortex-plaquettes.md), [23d](claims/23d-bbn-helium-and-recombination.md), [24c](claims/24c-chromatin-nucleosome-147-and-capsids.md), [24d](claims/24d-allometry-scaling-ladder.md) |
| 41 | `quantum-dynamics` | `M` | `Theorem` | [17b. Структура электрона: 13-узловой лептонный ротор (1 + 1 + 4 + 7)](claims/17b-electron-rotor-1-1-4-7.md) | [17a](claims/17a-c13-clique-atlas-k4-k5.md), [vortex](definitions/vortex-m.md), [spinor](definitions/spinor-m.md) | [17e](claims/17e-weak-decay-channels-without-pi3.md), [17f](claims/17f-pmns-and-koide-from-c13.md) |
| 42 | `quantum-dynamics` | `M->T` | `Theorem` | [17c. Барионная клика K_3, моменты нуклонов и матрица CKM из M_hat = 4^2 + 9^2](claims/17c-baryon-clique-k3-and-ckm.md) | [17a](claims/17a-c13-clique-atlas-k4-k5.md), [15a](claims/15a-coulomb-force-channels-m97.md) | [23c](claims/23c-baryon-asymmetry-eta-b.md) |
| 43 | `electrodynamics` | `M->T` | `Theorem` | [17d. Калибровочный сектор: угол Вайнберга sin^2(theta_W) и сильная связь alpha_s](claims/17d-electroweak-and-strong-couplings.md) | [17a](claims/17a-c13-clique-atlas-k4-k5.md), [15b](claims/15b-fine-structure-alpha-q-sqrt2.md) | — |
| 44 | `quantum-dynamics` | `M->T` | `Theorem` | [17e. Целочисленные знаменатели слабых распадов без фактора pi^3](claims/17e-weak-decay-channels-without-pi3.md) | [04a](claims/04a-z512-phase-ring.md), [17a](claims/17a-c13-clique-atlas-k4-k5.md), [17b](claims/17b-electron-rotor-1-1-4-7.md) | [23d](claims/23d-bbn-helium-and-recombination.md) |
| 45 | `quantum-dynamics` | `M->T` | `Theorem` | [17f. Углы смешивания PMNS и инвариант Коидэ из слоёв C_13](claims/17f-pmns-and-koide-from-c13.md) | [17b](claims/17b-electron-rotor-1-1-4-7.md) | — |
| 46 | `foundations` | `M` | `Theorem` | [18a. Естественная система единиц от одной ступени действия A_0](claims/18a-natural-units-ladder.md) | [natural](definitions/natural-coordinates.md), [11c](claims/11c-a8-heisenberg-deadband-41.md) | [18b](claims/18b-planck-si-bridge.md), [21a](claims/21a-conservation-of-energy.md), [21b](claims/21b-conservation-of-momentum.md) |
| 47 | `electrodynamics` | `M->T` | `Theorem` | [18b. Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)](claims/18b-planck-si-bridge.md) | [18a](claims/18a-natural-units-ladder.md), [cuboctahedron](definitions/cuboctahedron-o2-3.md), [fine](definitions/fine-structure-constant-t.md), [measurement](operators/measurement-operator-bn.md) | [18c](claims/18c-two-speeds-c0-and-c.md), [18d](claims/18d-second-without-cesium.md), [20a](claims/20a-gravity-elastic-regge-einstein.md) |
| 48 | `quantum-dynamics` | `M->T` | `Theorem` | [18c. Отношение скоростей c_0 / c = sqrt(2) и запрет кинематического доступа к c_0 из T](claims/18c-two-speeds-c0-and-c.md) | [07b](claims/07b-cuboctahedron-spheres-and-surface.md), [speed](definitions/speed-of-light-m.md), [speed](definitions/speed-of-light-t.md), [08a](claims/08a-a1-causality.md), [18b](claims/18b-planck-si-bridge.md) | [18d](claims/18d-second-without-cesium.md), [25b](claims/25b-tsirelson-bound-2sqrt2-from-kappa.md) |
| 49 | `foundations` | `M->T` | `Theorem` | [18d. Эталон секунды дискретной модели без атома цезия-133 и G](claims/18d-second-without-cesium.md) | [04a](claims/04a-z512-phase-ring.md), [18b](claims/18b-planck-si-bridge.md), [18c](claims/18c-two-speeds-c0-and-c.md) | — |
| 50 | `quantum-dynamics` | `M->T` | `Lemma` | [19. Лемма: подавление квантового давления Бома O(eta * chi) при длинных волнах](claims/19-bohm-pressure-lemma.md) | [natural](definitions/natural-coordinates.md), [measurement](operators/measurement-operator-bn.md) | [19a](claims/19a-navier-stokes-and-vortex-regularization.md), [25a](claims/25a-cqm-applicability-hoare-triple.md) |
| 51 | `quantum-dynamics` | `M->T` | `Theorem` | [19b. Макропредел Гинзбурга–Ландау и нелинейное уравнение Шрёдингера](claims/19b-ginzburg-landau-and-nlse.md) | [11d](claims/11d-a14-u1-cpt-symmetry.md), [14](claims/14-measurement-commutativity-bn.md), [measurement](operators/measurement-operator-bn.md) | [25a](claims/25a-cqm-applicability-hoare-triple.md) |
| 52 | `quantum-dynamics` | `M->T` | `Theorem` | [19c. Туннелирование на решётке и пороговое происхождение правила Борна](claims/19c-lattice-tunneling-and-born-rule.md) | [11c](claims/11c-a8-heisenberg-deadband-41.md), [16a](claims/16a-floor0-energy-ladder-ne.md), [measurement](operators/measurement-operator-bn.md) | [25a](claims/25a-cqm-applicability-hoare-triple.md) |
| 53 | `gravity` | `M->T` | `Theorem` | [20a. Гравитация как упругая деформация океана и дискретный тензор Эйнштейна](claims/20a-gravity-elastic-regge-einstein.md) | [09a](claims/09a-a5-vacuum-floor.md), [17a](claims/17a-c13-clique-atlas-k4-k5.md), [18b](claims/18b-planck-si-bridge.md), [measurement](operators/measurement-operator-bn.md) | [20](claims/20-incompressible-traceless-wave-lemma.md), [20b](claims/20b-gravity-ppn-gamma-1-light-deflection.md), [20d](claims/20d-vacuum-catastrophe-cancellation-and-horizon-lambda.md), [20e](claims/20e-transverse-wave-momentum-lemma.md), [20f](claims/20f-symmetric-strain-tensor-dof-lemma.md), [23b](claims/23b-no-dark-matter-and-halo-16-3.md) |
| 54 | `gravity` | `M->T` | `Lemma` | [20. Лемма: нулевой след безмассовой упругой волны Tr(h^wave) = 0](claims/20-incompressible-traceless-wave-lemma.md) | [09b](claims/09b-a3-unitarity.md), [11a](claims/11a-a7-density-ceiling.md), [20a](claims/20a-gravity-elastic-regge-einstein.md), [cuboctahedron](definitions/cuboctahedron-o2-3.md) | [20c](claims/20c-gravitational-waves-two-polarizations.md) |
| 55 | `gravity` | `M->T` | `Theorem` | [20b. Равенство gamma_PPN = 1 и отклонение света из тензорного тождества O_2(3)](claims/20b-gravity-ppn-gamma-1-light-deflection.md) | [20a](claims/20a-gravity-elastic-regge-einstein.md), [07](claims/07-cuboctahedron-laplacian-isotropy.md), [cuboctahedron](definitions/cuboctahedron-o2-3.md) | — |
| 56 | `gravity` | `M->T` | `Theorem` | [20d. Отсутствие вакуумной катастрофы (Lambda_M = 0) и горизонтная кривизна пузыря](claims/20d-vacuum-catastrophe-cancellation-and-horizon-lambda.md) | [07b](claims/07b-cuboctahedron-spheres-and-surface.md), [20a](claims/20a-gravity-elastic-regge-einstein.md), [09a](claims/09a-a5-vacuum-floor.md) | — |
| 57 | `gravity` | `M->T` | `Lemma` | [20f. Лемма: симметрия тензора деформации h_ij и 6 степеней свободы](claims/20f-symmetric-strain-tensor-dof-lemma.md) | [20a](claims/20a-gravity-elastic-regge-einstein.md), [cuboctahedron](definitions/cuboctahedron-o2-3.md) | [20c](claims/20c-gravitational-waves-two-polarizations.md) |
| 58 | `quantum-dynamics` | `M->T` | `Theorem` | [21a. Закон сохранения энергии](claims/21a-conservation-of-energy.md) | [10](claims/10-symplectic-verlet-a13.md), [16a](claims/16a-floor0-energy-ladder-ne.md), [18a](claims/18a-natural-units-ladder.md), [14](claims/14-measurement-commutativity-bn.md) | [21d](claims/21d-discrete-noether-theorem.md) |
| 59 | `quantum-dynamics` | `M->T` | `Theorem` | [21b. Закон сохранения импульса](claims/21b-conservation-of-momentum.md) | [08b](claims/08b-a2-locality.md), [10](claims/10-symplectic-verlet-a13.md), [18a](claims/18a-natural-units-ladder.md), [14](claims/14-measurement-commutativity-bn.md) | [19a](claims/19a-navier-stokes-and-vortex-regularization.md), [20e](claims/20e-transverse-wave-momentum-lemma.md), [21c](claims/21c-conservation-of-angular-momentum.md), [21d](claims/21d-discrete-noether-theorem.md) |
| 60 | `quantum-dynamics` | `M->T` | `Theorem` | [19a. Гидродинамический предел Навье–Стокса и снятие вихревой сингулярности](claims/19a-navier-stokes-and-vortex-regularization.md) | [08a](claims/08a-a1-causality.md), [11a](claims/11a-a7-density-ceiling.md), [16b](claims/16b-floor1-dressing-radius-and-cloud.md), [19](claims/19-bohm-pressure-lemma.md), [21b](claims/21b-conservation-of-momentum.md), [vortex](definitions/vortex-m.md), [measurement](operators/measurement-operator-bn.md) | — |
| 61 | `gravity` | `M->T` | `Lemma` | [20e. Лемма: поперечность упругой волны k_j A_ij = 0 из сохранения импульса](claims/20e-transverse-wave-momentum-lemma.md) | [20a](claims/20a-gravity-elastic-regge-einstein.md), [21b](claims/21b-conservation-of-momentum.md) | [20c](claims/20c-gravitational-waves-two-polarizations.md) |
| 62 | `gravity` | `M->T` | `Theorem` | [20c. Две поперечные поляризации гравитационных волн (+, x)](claims/20c-gravitational-waves-two-polarizations.md) | [gw](definitions/gw-polarizations-plus-cross.md), [20f](claims/20f-symmetric-strain-tensor-dof-lemma.md), [20e](claims/20e-transverse-wave-momentum-lemma.md), [20](claims/20-incompressible-traceless-wave-lemma.md) | — |
| 63 | `quantum-dynamics` | `M->T` | `Theorem` | [21c. Закон сохранения момента импульса](claims/21c-conservation-of-angular-momentum.md) | [07](claims/07-cuboctahedron-laplacian-isotropy.md), [12d](claims/12d-a12-macro-isotropy.md), [16a](claims/16a-floor0-energy-ladder-ne.md), [21b](claims/21b-conservation-of-momentum.md) | [21d](claims/21d-discrete-noether-theorem.md) |
| 64 | `foundations` | `M->T` | `Theorem` | [21d. Дискретная теорема Нётер на решётке O_2(3) x Z_512](claims/21d-discrete-noether-theorem.md) | [09b](claims/09b-a3-unitarity.md), [11d](claims/11d-a14-u1-cpt-symmetry.md), [12a](claims/12a-a10-flux-quantization.md), [21a](claims/21a-conservation-of-energy.md), [21b](claims/21b-conservation-of-momentum.md), [21c](claims/21c-conservation-of-angular-momentum.md) | — |
| 65 | `quantum-dynamics` | `M->T` | `Theorem` | [21e. Второе и третье начала термодинамики при обратимой микродинамике](claims/21e-second-and-third-laws-of-thermodynamics.md) | [04b](claims/04b-vacuum-quantum-mu-vac.md), [09a](claims/09a-a5-vacuum-floor.md), [11b](claims/11b-a6-pauli-ceiling-mixing.md), [11c](claims/11c-a8-heisenberg-deadband-41.md), [13](claims/13-bijection-and-poincare-recurrence.md), [14](claims/14-measurement-commutativity-bn.md) | — |
| 66 | `chemistry` | `M` | `Theorem` | [22a. Подоболочки (s, p, d, f) и благородные газы из инвариантов O_2(3)](claims/22a-periodic-shells-and-noble-gases.md) | [cuboctahedron](definitions/cuboctahedron-o2-3.md), [04d](claims/04d-cell-register-bitwidth.md), [17a](claims/17a-c13-clique-atlas-k4-k5.md) | [22b](claims/22b-nuclear-magic-shells-and-island-184.md) |
| 67 | `chemistry` | `M` | `Theorem` | [22b. Ядерные магические оболочки и остров стабильности N = 184](claims/22b-nuclear-magic-shells-and-island-184.md) | [04b](claims/04b-vacuum-quantum-mu-vac.md), [17a](claims/17a-c13-clique-atlas-k4-k5.md), [22a](claims/22a-periodic-shells-and-noble-gases.md) | [24b](claims/24b-tetrapyrrole-biometal-selection.md) |
| 68 | `chemistry` | `M` | `Corollary` | [22c. Следствие: фиксация изотопа золота 197_79 Au_118 тождествами Безу на Z_512](claims/22c-gold-197-bezout-lock.md) | [04a](claims/04a-z512-phase-ring.md), [15a](claims/15a-coulomb-force-channels-m97.md), [17a](claims/17a-c13-clique-atlas-k4-k5.md) | — |
| 69 | `chemistry` | `M` | `Theorem` | [22d. Химическая связь, седло переходного состояния |A^‡| = 128 и закон Гесса](claims/22d-chemical-bond-saddle-128-and-hess-law.md) | [04a](claims/04a-z512-phase-ring.md), [04c](claims/04c-square-face-l1-identity.md) | [22e](claims/22e-coherent-barrier-collapse-139.md) |
| 70 | `chemistry` | `M` | `Theorem` | [22e. Когерентное схлопывание барьера реакции на угле A_coh = 139](claims/22e-coherent-barrier-collapse-139.md) | [04c](claims/04c-square-face-l1-identity.md), [11a](claims/11a-a7-density-ceiling.md), [22d](claims/22d-chemical-bond-saddle-128-and-hess-law.md) | [23b](claims/23b-no-dark-matter-and-halo-16-3.md) |
| 71 | `cosmology` | `M` | `Corollary` | [23a. Следствие: рождение 86 вихревых плакетов из сида IV(3) = 263 на такте t = 2](claims/23a-iv263-t2-86-vortex-plaquettes.md) | [08c](claims/08c-a15-iv263-seed.md), [12a](claims/12a-a10-flux-quantization.md), [17a](claims/17a-c13-clique-atlas-k4-k5.md) | [23c](claims/23c-baryon-asymmetry-eta-b.md) |
| 72 | `cosmology` | `M->T` | `Theorem` | [23b. Запрет частиц тёмной материи (D_dark = 0) и голономное гало 16/3](claims/23b-no-dark-matter-and-halo-16-3.md) | [04c](claims/04c-square-face-l1-identity.md), [09a](claims/09a-a5-vacuum-floor.md), [20a](claims/20a-gravity-elastic-regge-einstein.md), [22e](claims/22e-coherent-barrier-collapse-139.md) | — |
| 73 | `cosmology` | `M->T` | `Theorem` | [23c. Барион-фотонное отношение Вселенной eta_B = (45/208) alpha_fs^4](claims/23c-baryon-asymmetry-eta-b.md) | [15b](claims/15b-fine-structure-alpha-q-sqrt2.md), [17c](claims/17c-baryon-clique-k3-and-ckm.md), [23a](claims/23a-iv263-t2-86-vortex-plaquettes.md) | — |
| 74 | `cosmology` | `M->T` | `Theorem` | [23d. Первичный гелий BBN (Y_p = 51/208) и температура рекомбинации (3/160)](claims/23d-bbn-helium-and-recombination.md) | [17a](claims/17a-c13-clique-atlas-k4-k5.md), [17e](claims/17e-weak-decay-channels-without-pi3.md) | — |
| 75 | `biology` | `M->T` | `Theorem` | [24a. Делитель водородной связи N_HB = 63 и три планетарных окна жизни (7 : 2 : 1)](claims/24a-hydrogen-bond-and-life-windows.md) | [04b](claims/04b-vacuum-quantum-mu-vac.md), [11a](claims/11a-a7-density-ceiling.md), [15b](claims/15b-fine-structure-alpha-q-sqrt2.md) | — |
| 76 | `biology` | `M` | `Theorem` | [24b. Автономный отбор шести биометаллов в тетрапиррольной клетке N_4](claims/24b-tetrapyrrole-biometal-selection.md) | [11c](claims/11c-a8-heisenberg-deadband-41.md), [22b](claims/22b-nuclear-magic-shells-and-island-184.md) | [24d](claims/24d-allometry-scaling-ladder.md) |
| 77 | `biology` | `M` | `Theorem` | [24c. Нуклеосома хроматина B_3 = 147 и несовпадение с капсидами Каспара–Клуга](claims/24c-chromatin-nucleosome-147-and-capsids.md) | [17a](claims/17a-c13-clique-atlas-k4-k5.md) | — |
| 78 | `biology` | `M->T` | `Theorem` | [24d. Аллометрическая лестница (k - 1)/k для режимов метаболизма](claims/24d-allometry-scaling-ladder.md) | [17a](claims/17a-c13-clique-atlas-k4-k5.md), [24b](claims/24b-tetrapyrrole-biometal-selection.md) | — |
| 79 | `model-theory` | `M->T` | `Theorem` | [25a. Границы применимости непрерывной квантовой механики (CQM)](claims/25a-cqm-applicability-hoare-triple.md) | [11a](claims/11a-a7-density-ceiling.md), [11c](claims/11c-a8-heisenberg-deadband-41.md), [19](claims/19-bohm-pressure-lemma.md), [19b](claims/19b-ginzburg-landau-and-nlse.md), [19c](claims/19c-lattice-tunneling-and-born-rule.md) | — |
| 80 | `quantum-dynamics` | `M->T` | `Theorem` | [25b. Геометрическая лестница Белла–Цирельсона (sqrt(2), 2, 2 sqrt(2)) из kappa](claims/25b-tsirelson-bound-2sqrt2-from-kappa.md) | [07b](claims/07b-cuboctahedron-spheres-and-surface.md), [18c](claims/18c-two-speeds-c0-and-c.md) | — |
| 81 | `genetics` | `M` | `Prediction` | [Окно ветвления сплайсинга интронов 12..42](claims/splicing-branch-window-12-42.md) | — | — |
| 82 | `genetics` | `M` | `Theorem` | [Синонимичность 14/16 стеблей и сохранение октетов Румера](claims/z4-rumer-synonymy-14-of-16.md) | [z4](definitions/z4-base-register-and-rumer-octets.md) | — |

## Доказательства (`Proof`)

- `Machine` — [Формальное доказательство в Lean 4 (Spec.lean / HardwarePhotovoltaics.lean)](proofs/01-no-external-observer-lean4.md)
- `Text` — [Текстовое доказательство отсутствия внешнего наблюдателя](proofs/01-no-external-observer-text.md)
- `Text` — [Текстовое доказательство отсутствия внешней памяти](proofs/02a-no-external-memory-text.md)
- `Text` — [Текстовое доказательство конечности локального регистра Z_{2^m}](proofs/02b-finite-cell-register-text.md)
- `Machine` — [Формальное доказательство обратимости без тепловыделения Ландауэра в Lean 4](proofs/02c-reversible-two-step-evolution-lean4.md)
- `Text` — [Текстовое доказательство обратимости и двухтактовости эволюции](proofs/02c-reversible-two-step-evolution-text.md)
- `External` — [Теорема Михайлеску (бывшая гипотеза Каталана)](proofs/03-catalan-equation-external.md)
- `Machine` — [Конструктивное доказательство единственности d = 3 в Lean 4 (MtCarrier/Spec.lean)](proofs/03-catalan-equation-lean4.md)
- `Machine` — [Доказательство через Mathlib в Lean 4 (CatalanBridge.lean)](proofs/03-catalan-equation-mathlib.md)
- `Text` — [Вывод уравнения Каталана 1 + 2^d = d^2 и единственности d = 3](proofs/03-catalan-equation-text.md)
- `Machine` — [Формальное доказательство канонических констант Z_512 в Lean 4](proofs/04a-z512-phase-ring-lean4.md)
- `Text` — [Текстовое доказательство мощности фазового кольца N_ring = 512](proofs/04a-z512-phase-ring-text.md)
- `Machine` — [Формальное доказательство mu_vac = 1 в Lean 4 (Spec.lean)](proofs/04b-vacuum-quantum-mu-vac-lean4.md)
- `Text` — [Текстовое доказательство вакуумного кванта mu_vac = 1](proofs/04b-vacuum-quantum-mu-vac-text.md)
- `Machine` — [Верификация l_1-тождества грани в Lean 4 (FaceAlgebra.lean)](proofs/04c-square-face-l1-identity-lean4.md)
- `Text` — [Поквадрантный вывод |C(A)| + |S(A)| = 128 на Z_512](proofs/04c-square-face-l1-identity-text.md)
- `Text` — [Текстовое доказательство разрядности регистра m = 9](proofs/04d-cell-register-bitwidth-text.md)
- `Text` — [Текстовое доказательство шага по ближайшему двухосевому ребру](proofs/05-nearest-edge-step-text.md)
- `Text` — [Единственность совпадения числа плоскостей вращения O_2(d) с d = 3](proofs/06-cuboctahedron-so3-dimension-text.md)
- `Machine` — [Машинное доказательство изотропии и единственности O_2(3) в Lean 4](proofs/07-cuboctahedron-laplacian-isotropy-lean4.md)
- `Text` — [Вывод изотропии моментов и единственности O_2(3) среди орбит Мура](proofs/07-cuboctahedron-laplacian-isotropy-text.md)
- `Text` — [Вычисление R_in, R_out, kappa = 1/sqrt(2) и eta_surf для O_2(3)](proofs/07b-cuboctahedron-spheres-and-surface-text.md)
- `Text` — [Текстовое доказательство каузальности A1 на O_2(3)](proofs/08a-a1-causality-text.md)
- `Machine` — [Машинное доказательство центральной симметрии O_2(3) в Lean 4 (Spec.lean)](proofs/08b-a2-locality-lean4.md)
- `Text` — [Текстовое доказательство локальности и центральной симметрии A2](proofs/08b-a2-locality-text.md)
- `Machine` — [Машинное доказательство единственности IV(3) = 263 в Lean 4 (Spec.lean)](proofs/08c-a15-iv263-seed-lean4.md)
- `Text` — [Текстовое доказательство единственности начального вектора IV(3) = 263](proofs/08c-a15-iv263-seed-text.md)
- `Machine` — [Машинное доказательство A5 в Lean 4 (PolarVerletParabola.lean)](proofs/09a-a5-vacuum-floor-lean4.md)
- `Text` — [Доказательство вакуумного пола A5 (mu >= 1)](proofs/09a-a5-vacuum-floor-text.md)
- `Machine` — [Машинное доказательство A3 и A4 в Lean 4 (PolarVerletParabola.lean)](proofs/09b-a3-unitarity-lean4.md)
- `Text` — [Текстовое доказательство дискретной унитарности A3](proofs/09b-a3-unitarity-text.md)
- `Machine` — [Машинное доказательство спинорной когерентности A4 в Lean 4 (PolarVerletParabola.lean)](proofs/09c-a4-spinor-coherence-lean4.md)
- `Text` — [Текстовое доказательство спинорной когерентности A4](proofs/09c-a4-spinor-coherence-text.md)
- `Machine` — [Машинное доказательство единственности шага Верле A13 в Lean 4](proofs/10-symplectic-verlet-a13-lean4.md)
- `Text` — [Доказательство единственности симплектического шага Верле A13](proofs/10-symplectic-verlet-a13-text.md)
- `Machine` — [Машинное доказательство A7 в Lean 4 (PolarVerletParabola.lean)](proofs/11a-a7-density-ceiling-lean4.md)
- `Text` — [Текстовое доказательство потолка плотности четверть-диска A7](proofs/11a-a7-density-ceiling-text.md)
- `Machine` — [Машинное доказательство A6 в Lean 4 (WorldTrajectory.lean)](proofs/11b-a6-pauli-ceiling-mixing-lean4.md)
- `Text` — [Текстовое доказательство полупериода Паули A6 (256 тиков)](proofs/11b-a6-pauli-ceiling-mixing-text.md)
- `Machine` — [Машинное доказательство A8 и единственности делимости 41 в Lean 4](proofs/11c-a8-heisenberg-deadband-41-lean4.md)
- `Text` — [Доказательство порога дискретности 41 и мёртвой зоны Гейзенберга A8](proofs/11c-a8-heisenberg-deadband-41-text.md)
- `Machine` — [Машинное доказательство A14 в Lean 4 (WorldTrajectory.lean / FaceAlgebra.lean)](proofs/11d-a14-u1-cpt-symmetry-lean4.md)
- `Text` — [Текстовое доказательство U(1)-инвариантности и C/P/T-симметрии A14](proofs/11d-a14-u1-cpt-symmetry-text.md)
- `Machine` — [Машинное доказательство A16 (PolarVerletParabola.lean)](proofs/11e-a16-pauli-exclusion-lean4.md)
- `Text` — [Текстовое доказательство стационарности запрета Паули A16](proofs/11e-a16-pauli-exclusion-text.md)
- `Machine` — [Машинное доказательство A10 (HolonomyMaxwell.lean)](proofs/12a-a10-flux-quantization-lean4.md)
- `Text` — [Доказательство квантования потока и дискретного закона Гаусса A10](proofs/12a-a10-flux-quantization-text.md)
- `Machine` — [Машинное доказательство A11 (HolonomyMaxwell.lean)](proofs/12b-a11-vortex-stability-lean4.md)
- `Text` — [Текстовое доказательство топологической устойчивости вихрей A11](proofs/12b-a11-vortex-stability-text.md)
- `Machine` — [Машинное доказательство A9 (FaceAlgebra.lean)](proofs/12c-a9-discrete-cauchy-riemann-lean4.md)
- `Text` — [Вывод тождеств квадратной грани C(A), S(A) и пифагорова ротатора](proofs/12c-a9-discrete-cauchy-riemann-text.md)
- `Machine` — [Машинное доказательство A12 (ContinuumPhysics.lean)](proofs/12d-a12-macro-isotropy-lean4.md)
- `Text` — [Текстовое доказательство макроизотропии дискретного лапласиана A12](proofs/12d-a12-macro-isotropy-text.md)
- `Machine` — [Машинное доказательство закона Фарадея (HolonomyMaxwell.lean)](proofs/12e-discrete-faraday-law-lean4.md)
- `Text` — [Текстовое доказательство дискретного закона Фарадея](proofs/12e-discrete-faraday-law-text.md)
- `Text` — [Текстовое доказательство второй пары Максвелла как тождества ветвей](proofs/12f-discrete-ampere-gauss-electric-text.md)
- `Text` — [Текстовое доказательство сохранения вихревого заряда](proofs/12g-discrete-charge-conservation-text.md)
- `Text` — [Текстовое доказательство сохранения информации и возврата Пуанкаре](proofs/13-bijection-and-poincare-recurrence-text.md)
- `Machine` — [Машинное доказательство положительности знаменателя D >= 8192 (WorldTrajectory.lean)](proofs/14-measurement-commutativity-bn-denom-lean4.md)
- `Machine` — [Машинное доказательство коммутативности B_N (HolonomyMaxwell.lean)](proofs/14-measurement-commutativity-bn-lean4.md)
- `Text` — [Текстовое доказательство коммутативности макроизмерения B_N](proofs/14-measurement-commutativity-bn-text.md)
- `Machine` — [Машинное доказательство M_hat = 97 (Spec.lean)](proofs/15a-coulomb-force-channels-m97-lean4.md)
- `Text` — [Текстовое доказательство числа каналов силы M_hat = 97](proofs/15a-coulomb-force-channels-m97-text.md)
- `Empirical` — [CE-M-02: безпараметрическая сверка alpha_fs^-1 с CODATA-2022](proofs/15b-fine-structure-alpha-q-sqrt2-experimental.md)
- `Machine` — [Машинное доказательство рационализации alpha_fs и целой части 137 (ContinuumPhysics.lean)](proofs/15b-fine-structure-alpha-q-sqrt2-lean4.md)
- `Text` — [Вывод аргументов, сведение к задаче в Q(sqrt(2)) и статус анзаца alpha_fs](proofs/15b-fine-structure-alpha-q-sqrt2-text.md)
- `Text` — [Текстовое доказательство механизма массы через зигзаг Arg-натяжения](proofs/16-zigzag-mass-mechanism-text.md)
- `Computational` — [CE-M-04: полное квантование возбуждений по порогу 41 на сорте M](proofs/16a-floor0-energy-ladder-ne-experimental.md)
- `Text` — [Текстовое доказательство лестницы энергии n_E в занятой ячейке](proofs/16a-floor0-energy-ladder-ne-text.md)
- `Text` — [Текстовое доказательство минимального радиуса одевания R_dress = dx](proofs/16b-floor1-dressing-radius-and-cloud-text.md)
- `Machine` — [Машинное доказательство кликового атласа C_13 (ParticleSpectrum.lean)](proofs/17a-c13-clique-atlas-k4-k5-lean4.md)
- `Text` — [Текстовое доказательство кликового атласа C_13 и отсутствия 5-клик](proofs/17a-c13-clique-atlas-k4-k5-text.md)
- `Machine` — [Машинное доказательство разбиения 1 + 1 + 4 + 7 = 13 (ParticleSpectrum.lean)](proofs/17b-electron-rotor-1-1-4-7-lean4.md)
- `Text` — [Текстовое доказательство слоевого разбиения C_13 (1 + 1 + 4 + 7 = 13)](proofs/17b-electron-rotor-1-1-4-7-text.md)
- `Empirical` — [CE-F-04: сверка вихревого атласа C_13, матриц CKM/PMNS и времён жизни с PDG](proofs/17c-baryon-clique-k3-and-ckm-experimental.md)
- `Machine` — [Машинная проверка CKM и моментов нуклонов (ParticleSpectrum.lean)](proofs/17c-baryon-clique-k3-and-ckm-lean4.md)
- `Text` — [Текстовый вывод CKM и моментов нуклонов из M_hat = 4^2 + 9^2](proofs/17c-baryon-clique-k3-and-ckm-text.md)
- `Text` — [Текстовый вывод угла Вайнберга и сильной связи alpha_s](proofs/17d-electroweak-and-strong-couplings-text.md)
- `Machine` — [Машинная проверка знаменателей распадов (ParticleSpectrum.lean)](proofs/17e-weak-decay-channels-without-pi3-lean4.md)
- `Text` — [Текстовый вывод целочисленных знаменателей слабых распадов](proofs/17e-weak-decay-channels-without-pi3-text.md)
- `Machine` — [Машинная проверка углов PMNS и инварианта Коидэ (ParticleSpectrum.lean)](proofs/17f-pmns-and-koide-from-c13-lean4.md)
- `Text` — [Текстовый вывод углов PMNS и инварианта Коидэ из C_13](proofs/17f-pmns-and-koide-from-c13-text.md)
- `Text` — [Текстовое доказательство механической лестницы от ступени действия A_0](proofs/18a-natural-units-ladder-text.md)
- `Text` — [Текстовое доказательство планковской сшивки с системой СИ](proofs/18b-planck-si-bridge-text.md)
- `Computational` — [CE-M-00 / CE-M-01: две скорости (c_0 = sqrt(2) c) и макросветовой конус](proofs/18c-two-speeds-c0-and-c-experimental.md)
- `Machine` — [Машинное доказательство операторного отношения c_0/c (UnifiedOperators.lean)](proofs/18c-two-speeds-c0-and-c-lean4.md)
- `Text` — [Текстовое доказательство отношения c_0 / c = sqrt(2) и запрета доступа к c_0](proofs/18c-two-speeds-c0-and-c-text.md)
- `Text` — [Текстовый расчёт эталона секунды без цезия-133 и G](proofs/18d-second-without-cesium-text.md)
- `Text` — [Вывод оценки квантового давления Бома на гладкой модуляции](proofs/19-bohm-pressure-lemma-text.md)
- `Text` — [Вывод предела Навье–Стокса и снятия вихревой сингулярности](proofs/19a-navier-stokes-and-vortex-regularization-text.md)
- `Text` — [Вывод функционала Гинзбурга–Ландау и НУШ с диссипацией осреднения](proofs/19b-ginzburg-landau-and-nlse-text.md)
- `Text` — [Вывод решёточного туннелирования и порогового правила Борна](proofs/19c-lattice-tunneling-and-born-rule-text.md)
- `Text` — [Доказательство запрета объёмного сжатия и условия Tr(h^wave) = 0](proofs/20-incompressible-traceless-wave-lemma-text.md)
- `Text` — [Текстовый вывод упругой деформации океана и шаблона Редже](proofs/20a-gravity-elastic-regge-einstein-text.md)
- `Text` — [Текстовое доказательство gamma_PPN = 1 и отклонения света](proofs/20b-gravity-ppn-gamma-1-light-deflection-text.md)
- `Text` — [Текстовое доказательство двух поляризаций гравитационных волн](proofs/20c-gravitational-waves-two-polarizations-text.md)
- `Text` — [Текстовое доказательство обнуления Lambda_M и оценки кривизны пузыря](proofs/20d-vacuum-catastrophe-cancellation-and-horizon-lambda-text.md)
- `Text` — [Вывод поперечности k_j A_ij = 0 из сохранения импульса и тензора напряжений](proofs/20e-transverse-wave-momentum-lemma-text.md)
- `Text` — [Вывод симметрии h_ij = h_ji и подсчёт d(d+1)/2 = 6 компонент](proofs/20f-symmetric-strain-tensor-dof-lemma-text.md)
- `Text` — [Вывод закона сохранения энергии из шага Верле и квантовой лестницы](proofs/21a-conservation-of-energy-text.md)
- `Text` — [Вывод закона сохранения импульса из трансляционной инвариантности FCC](proofs/21b-conservation-of-momentum-text.md)
- `Text` — [Вывод закона сохранения момента импульса из изотропии O_2(3)](proofs/21c-conservation-of-angular-momentum-text.md)
- `Text` — [Доказательство дискретной теоремы Нётер на O_2(3) x Z_512](proofs/21d-discrete-noether-theorem-text.md)
- `Text` — [Вывод второго и третьего начал термодинамики из B_N, A_6 и порога 41](proofs/21e-second-and-third-laws-of-thermodynamics-text.md)
- `Machine` — [Формальная верификация периодической таблицы в Lean 4 (MendeleevPeriodicTable.lean)](proofs/22a-periodic-shells-and-noble-gases-lean4.md)
- `Text` — [Вывод ёмкостей подоболочек и атомных номеров благородных газов](proofs/22a-periodic-shells-and-noble-gases-text.md)
- `Machine` — [Формальная верификация ядерных оболочек и острова стабильности N = 184 в Lean 4](proofs/22b-nuclear-magic-shells-and-island-184-lean4.md)
- `Text` — [Вывод ядерных магических чисел и острова стабильности N = 184](proofs/22b-nuclear-magic-shells-and-island-184-text.md)
- `Machine` — [Формальная верификация тождеств Безу для 197_79 Au_118 в Lean 4](proofs/22c-gold-197-bezout-lock-lean4.md)
- `Text` — [Проверка тождеств Безу для золота 197_79 Au_118 на Z_512](proofs/22c-gold-197-bezout-lock-text.md)
- `Machine` — [Формальная верификация закона связи, седла 128 и закона Гесса в Lean 4](proofs/22d-chemical-bond-saddle-128-and-hess-law-lean4.md)
- `Text` — [Вывод закона сохранения связи |E_bond| + |J_rxn| = 128 b mu_x mu_y и закона Гесса](proofs/22d-chemical-bond-saddle-128-and-hess-law-text.md)
- `Machine` — [Формальная верификация когерентного схлопывания барьера 139 в Lean 4](proofs/22e-coherent-barrier-collapse-139-lean4.md)
- `Text` — [Вывод когерентного схлопывания барьера при A_coh = 139](proofs/22e-coherent-barrier-collapse-139-text.md)
- `Computational` — [CE-C-01 / CE-C-04: 3D-прогон сида IV(3) = 263 против IV = 7 и горлышко 256](proofs/23a-iv263-t2-86-vortex-plaquettes-experimental.md)
- `Machine` — [Формальная верификация рождения 86 вихревых плакетов в Lean 4](proofs/23a-iv263-t2-86-vortex-plaquettes-lean4.md)
- `Text` — [Подсчёт 86 вихревых плакетов из IV(3) = 263 на такте t = 2](proofs/23a-iv263-t2-86-vortex-plaquettes-text.md)
- `Empirical` — [CE-C-02 / CE-C-03: нулевой прогноз частиц тёмной материи и гало 16/3](proofs/23b-no-dark-matter-and-halo-16-3-experimental.md)
- `Machine` — [Формальная верификация запрета тёмной материи и гало 16/3 в Lean 4](proofs/23b-no-dark-matter-and-halo-16-3-lean4.md)
- `Text` — [Вывод запрета тёмной материи D_dark = 0 и отношения гало 16/3](proofs/23b-no-dark-matter-and-halo-16-3-text.md)
- `Machine` — [Формальная верификация барион-фотонного отношения в Lean 4](proofs/23c-baryon-asymmetry-eta-b-lean4.md)
- `Text` — [Вывод барион-фотонного отношения eta_B = (45/208) alpha_fs^4](proofs/23c-baryon-asymmetry-eta-b-text.md)
- `Machine` — [Формальная верификация BBN-гелия и рекомбинации в Lean 4](proofs/23d-bbn-helium-and-recombination-lean4.md)
- `Text` — [Вывод первичного гелия Y_p = 51/208 и рекомбинации 3/160](proofs/23d-bbn-helium-and-recombination-text.md)
- `Machine` — [Формальная верификация делителя N_HB = 63 и окон жизни (7:2:1) в Lean 4](proofs/24a-hydrogen-bond-and-life-windows-lean4.md)
- `Text` — [Вывод делителя N_HB = 63 и трёх фотонных окон жизни](proofs/24a-hydrogen-bond-and-life-windows-text.md)
- `Machine` — [Формальная верификация отбора шести биометаллов в Lean 4](proofs/24b-tetrapyrrole-biometal-selection-lean4.md)
- `Text` — [Вывод однозначного отбора шести биометаллов в клетках N_4 и Cys_2His_2](proofs/24b-tetrapyrrole-biometal-selection-text.md)
- `Machine` — [Формальная верификация шара B_3 = 147 и морфогенеза в Lean 4](proofs/24c-chromatin-nucleosome-147-and-capsids-lean4.md)
- `Text` — [Доказательство мощности нуклеосомы B_3 = 147 и несовпадения с 10k^2 + 2](proofs/24c-chromatin-nucleosome-147-and-capsids-text.md)
- `Machine` — [Формальная верификация аллометрической лестницы (k-1)/k в Lean 4](proofs/24d-allometry-scaling-ladder-lean4.md)
- `Text` — [Вывод аллометрической лестницы (k - 1)/k для k = 3, 4, 5](proofs/24d-allometry-scaling-ladder-text.md)
- `Computational` — [CE-M-05: проверяемые расхождения DQM и CQM на границах регистра](proofs/25a-cqm-applicability-hoare-triple-experimental.md)
- `Text` — [Вывод границ применимости CQM из порогов регистра и длинноволнового предела](proofs/25a-cqm-applicability-hoare-triple-text.md)
- `Machine` — [Формальная верификация предела Цирельсона S_QM^2 = 2 * S_LHV^2 в Lean 4](proofs/25b-tsirelson-bound-2sqrt2-from-kappa-lean4.md)
- `Text` — [Вывод лестницы Белла–Цирельсона (sqrt(2), 2, 2 sqrt(2)) из kappa = 1/sqrt(2)](proofs/25b-tsirelson-bound-2sqrt2-from-kappa-text.md)
- `Text` — [Текстовое доказательство синонимичности 14/16 и сохранения октетов Румера](proofs/z4-rumer-synonymy-14-of-16-text.md)

## Сущности (`Entity`)

- `electrodynamics` — [Постоянная тонкой структуры α_fs](entities/fine-structure-constant.md)
- `electrodynamics` — [Калибровочная связность](entities/gauge-connection.md)
- `electrodynamics` — [Голономия](entities/holonomy.md) · Wikidata [`Q907926`](https://www.wikidata.org/wiki/Q907926)
- `quantum-dynamics` — [Световой конус](entities/light-cone.md) · Wikidata [`Q1137903`](https://www.wikidata.org/wiki/Q1137903)
- `quantum-dynamics` — [Предельная скорость распространения сигнала (c_0 и c)](entities/speed-of-light.md)
- `quantum-dynamics` — [Спинор](entities/spinor.md) · Wikidata [`Q604907`](https://www.wikidata.org/wiki/Q604907)
- `electrodynamics` — [Вихрь](entities/vortex.md)
- `electrodynamics` — [Число намотки](entities/winding-number.md)
- `quantum-dynamics` — [Мировая линия](entities/world-line.md) · Wikidata [`Q856292`](https://www.wikidata.org/wiki/Q856292)

## Определения (`Definition`)

- `quantum-dynamics` — [Бинарная занятость ячейки b(x) ∈ {0, 1}](definitions/binary-occupancy.md)
- `lattice-geometry` — [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](definitions/cuboctahedron-o2-3.md) · Wikidata [`Q847941`](https://www.wikidata.org/wiki/Q847941)
- `electrodynamics` — [Постоянная тонкой структуры α_fs (сорт M)](definitions/fine-structure-constant-m.md)
- `electrodynamics` — [Постоянная тонкой структуры α_fs (сорт T)](definitions/fine-structure-constant-t.md)
- `electrodynamics` — [Калибровочная связность (сорт M)](definitions/gauge-connection-m.md)
- `electrodynamics` — [Калибровочная связность (сорт T)](definitions/gauge-connection-t.md)
- `gravity` — [Поляризационный базис гравитационной волны (e^+, e^×)](definitions/gw-polarizations-plus-cross.md)
- `electrodynamics` — [Голономия (сорт M)](definitions/holonomy-m.md)
- `electrodynamics` — [Голономия (сорт T)](definitions/holonomy-t.md) · Wikidata [`Q907926`](https://www.wikidata.org/wiki/Q907926)
- `quantum-dynamics` — [Световой конус (сорт M)](definitions/light-cone-m.md)
- `quantum-dynamics` — [Световой конус (сорт T)](definitions/light-cone-t.md) · Wikidata [`Q1137903`](https://www.wikidata.org/wiki/Q1137903)
- `foundations` — [Естественные координаты дискретного сорта M (dh, dt и регистр ячейки)](definitions/natural-coordinates.md)
- `quantum-dynamics` — [Тактовая скорость звена c_0 (сорт M)](definitions/speed-of-light-m.md)
- `quantum-dynamics` — [Макроскопическая скорость света c (сорт T)](definitions/speed-of-light-t.md)
- `quantum-dynamics` — [Спинор (сорт M)](definitions/spinor-m.md)
- `quantum-dynamics` — [Спинор (сорт T)](definitions/spinor-t.md) · Wikidata [`Q604907`](https://www.wikidata.org/wiki/Q604907)
- `model-theory` — [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](definitions/two-sorted-maltsev-model.md)
- `electrodynamics` — [Вихрь (сорт M)](definitions/vortex-m.md)
- `electrodynamics` — [Вихрь (сорт T)](definitions/vortex-t.md)
- `electrodynamics` — [Число намотки (сорт M)](definitions/winding-number-m.md)
- `electrodynamics` — [Число намотки (сорт T)](definitions/winding-number-t.md)
- `quantum-dynamics` — [Мировая линия (сорт M)](definitions/world-line-m.md)
- `quantum-dynamics` — [Мировая линия (сорт T)](definitions/world-line-t.md) · Wikidata [`Q856292`](https://www.wikidata.org/wiki/Q856292)
- `genetics` — [Двухбитный регистр основания и октеты Румера на Z_4 / Z_16](definitions/z4-base-register-and-rumer-octets.md) · Wikidata [`Q180618`](https://www.wikidata.org/wiki/Q180618)

## Операторы (`Operator`)

- `electrodynamics` — [Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)](operators/coboundary-operators.md) (`C^k -> C^{k+1} (k = 0, 1, 2)`)
- `quantum-dynamics` — [Оператор шага эволюции g : C -> C](operators/evolution-law-g.md) (`C -> C`)
- `lattice-geometry` — [Оператор Лапласа (Delta_{O_2} / nabla^2)](operators/laplace-operator.md) (`F -> F`)
- `model-theory` — [Оператор макроизмерения B_N (прибор разрешения N >= 1)](operators/measurement-operator-bn.md) (`F(Lambda_FCC) -> T`)

## Планы экспериментов (`ExperimentPlan`)

- `cosmology` — [План CE-C-01 / CE-C-04: 3D-прогон сида IV(3) = 263 и контроль хиральности](plans/ce-c-01-iv263-3d-plan.md)
- `model-theory` — [План CE-M-05: проверка расхождений DQM и CQM на границах регистра](plans/ce-m-05-cqm-boundaries-plan.md)

## Задачи (`Problem`)

- `electrodynamics` — [Задача: приведение alpha_fs^-1 к Q(sqrt(2)) и оценка целой части](problems/alpha-fs-q-sqrt2-reduction.md)
- `lattice-geometry` — [Задача: число узлов k-й координационной сферы кубооктаэдра 10k^2 + 2](problems/cuboctahedron-shell-capacity-10k2-2.md)
- `gravity` — [Задача: эйкональный интеграл гравитационного отклонения света](problems/eikonal-light-deflection-integral.md)
- `gravity` — [Задача: ядро матрицы связей гравитационной волны Ma = 0](problems/gw-kernel-matrix-m.md)
- `quantum-dynamics` — [Задача: множитель затухания на решётке и асимптотики туннелирования](problems/lattice-tunneling-asymptotics.md)
- `lattice-geometry` — [Задача: отбор объединений орбит Мура по делимости (1 + z) | 520](problems/moore-orbits-isotropy-divisibility.md)
- `foundations` — [Задача: размерная лестница квантов от действия A_0 и планковская сшивка](problems/planck-si-units-ladder.md)
- `gravity` — [Задача: линейная поправка к углу треугольника Редже K_3](problems/regge-triangle-angle-perturbation.md)
- `quantum-dynamics` — [Задача: единственность коэффициентов Верле (alpha, beta) и обратный шаг](problems/verlet-uniqueness-system.md)

## Записи исследовательского дневника

- [2026-12-19: Почему проваливается лобовая дискретизация и откуда берётся конечный регистр](diary/2026-12-19-01-descent-from-continuum-to-nodes.md)
- [2026-12-19: Уравнение Каталана 1 + 2^d = d^2 и рождение Z_512](diary/2026-12-19-02-catalan-equation-d3.md)
- [2026-12-19: Развилка ГЦК (кубооктаэдр) против ГПУ (антикубооктаэдр)](diary/2026-12-19-03-fcc-vs-hcp-anticuboctahedron.md)
- [2026-12-19: Деление на 512, рождение 86 плакетов из IV(3)=263 и Lean 4](diary/2026-12-19-04-quotient-remainder-512-and-lean4.md)
- [2026-12-19: Почему отбросили полиномы от pi и вычет 1/(4pi) для α_fs](diary/2026-12-19-05-alpha-rejecting-pi-polynomials.md)
- [2026-12-19: Счёт каналов M_hat = 97, мягкая грань d_soft = 7 и ловушка знаков](diary/2026-12-19-06-alpha-m97-dsoft7-and-digit-trap.md)
- [2026-12-19: Встреча с Catalog I (Claude Conjectures) и запуск OKF-бандла](diary/2026-12-19-catalog1-genetic-codes-and-splicing.md)
- [2026-12-19: Разделение определений по сортам через Entity -> (M, T)](diary/2026-12-19-entity-and-two-sorted-definitions.md)
- [2026-12-20: Масса без Хиггса, клики C_13 и Стандартная модель без пи^3](diary/2026-12-20-07-zigzag-mass-and-c13-layers.md)
- [2026-12-20: Естественные единицы, две скорости c_0/c = sqrt(2) и секунда без цезия](diary/2026-12-20-08-natural-units-two-speeds-and-second.md)
- [2026-12-20: Макропредел, законы сохранения и границы применимости CQM](diary/2026-12-20-09-macro-limit-bohm-and-cqm-boundaries.md)
- [2026-12-20: Гравитация Редже, две поляризации (+, x) и гало 16/3 без тёмной материи](diary/2026-12-20-10-gravity-gw-polarizations-and-halo.md)
- [2026-12-20: Химия оболочек 10k^2 + 2, седло 128, биометаллы и окна жизни](diary/2026-12-20-11-chemistry-saddle-128-and-life-windows.md)

## Открытые гипотезы и следующие шаги (`next-steps/`)

- `Hypothesis` — [Сверка DQM с Catalog I (Claude Conjectures: генетические коды и сплайсинг)](next-steps/claude-conjectures-catalog1.md)
- `Hypothesis` — [Динамика сдвига шага чтения кодона (2, 4, 5 оснований) на автомате](next-steps/dynamic-codon-step-length.md)
- `Hypothesis` — [Сверка переброса фазовой ветви k_xy с КХД-инстантонами (ATLAS 3.5 sigma)](next-steps/qcd-instanton-branch-flip.md)
