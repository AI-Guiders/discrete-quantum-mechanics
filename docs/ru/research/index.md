# Исследовательский граф DQM (OKF / OSN)

Страницы этого раздела **автоматически сгенерированы** скриптом `tools/research.csx` поверх `OpenKnowledgeFormat` из единого источника — OKF-бандла `research/`.

## Единая теория

- **[Discrete Quantum Mechanics (DQM): Единое естествознание](theories/dqm.md)** (`carrier: Discrete`)
  - **Предусловие `{P}`:** U замкнута по взаимодействиям (нет внешнего наблюдателя и внешней памяти); элементарный объём ячейки S_cell неделим
  - **Постусловие `{Q}`:** d = 3 (1 + 2^d = d^2), конечный 9-битный регистр Z_512, решётка O_2(3) (12 соседей), обратимая двухтактовая локальная эволюция

## Топологическая цепь утверждений (`Claim Graph`)

| № | Домен | Вид | Утверждение | Предпосылки (`depends_on`) | Следствия |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | `foundations` | `Axiom` | [01. Отсутствие внешнего наблюдателя (замкнутость природы по взаимодействиям)](claims/01-no-external-observer.md) | — | [02](claims/02-no-external-memory-and-finite-register.md), [12a](claims/12a-a10-flux-quantization.md) |
| 2 | `foundations` | `Theorem` | [02. Отсутствие внешней памяти у природы и конечность регистра ячейки](claims/02-no-external-memory-and-finite-register.md) | [01](claims/01-no-external-observer.md) | [02a](claims/02a-two-sorted-maltsev-model.md), [03](claims/03-catalan-equation.md), [05](claims/05-nearest-edge-step.md), [08a](claims/08a-a1-causality.md), [10](claims/10-symplectic-verlet-a13.md) |
| 3 | `model-theory` | `Theorem` | [02a. Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](claims/02a-two-sorted-maltsev-model.md) | [02](claims/02-no-external-memory-and-finite-register.md) | — |
| 4 | `foundations` | `Theorem` | [03. Физическое происхождение уравнения Каталана и единственность d = 3](claims/03-catalan-equation.md) | [02](claims/02-no-external-memory-and-finite-register.md) | [04](claims/04-z512-phase-ring.md), [06](claims/06-cuboctahedron-o2-3.md) |
| 5 | `foundations` | `Corollary` | [04. Девятибитный регистр Z_512 и вакуумный квант mu_vac = 1](claims/04-z512-phase-ring.md) | [03](claims/03-catalan-equation.md) | [08c](claims/08c-a15-iv263-seed.md), [09a](claims/09a-a5-vacuum-floor.md), [09b](claims/09b-a3-unitarity.md), [10](claims/10-symplectic-verlet-a13.md), [11a](claims/11a-a7-density-ceiling.md), [11b](claims/11b-a6-pauli-ceiling-mixing.md), [12a](claims/12a-a10-flux-quantization.md) |
| 6 | `lattice-geometry` | `Lemma` | [05. Шаг эволюции строго по ближайшему двухосевому ребру](claims/05-nearest-edge-step.md) | [02](claims/02-no-external-memory-and-finite-register.md) | [06](claims/06-cuboctahedron-o2-3.md), [08a](claims/08a-a1-causality.md) |
| 7 | `lattice-geometry` | `Theorem` | [06. Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](claims/06-cuboctahedron-o2-3.md) | [03](claims/03-catalan-equation.md), [05](claims/05-nearest-edge-step.md) | [07](claims/07-cuboctahedron-laplacian-isotropy.md), [08a](claims/08a-a1-causality.md), [08b](claims/08b-a2-locality.md), [09a](claims/09a-a5-vacuum-floor.md), [11c](claims/11c-a8-heisenberg-deadband-41.md), [12c](claims/12c-a9-discrete-cauchy-riemann.md) |
| 8 | `lattice-geometry` | `Theorem` | [07. Изотропия второго момента и сцепление четвёртого момента на O_2(3)](claims/07-cuboctahedron-laplacian-isotropy.md) | [06](claims/06-cuboctahedron-o2-3.md) | [12d](claims/12d-a12-macro-isotropy.md) |
| 9 | `quantum-dynamics` | `Theorem` | [08a. Теорема A1: каузальность одношаговой эволюции на O_2(3)](claims/08a-a1-causality.md) | [02](claims/02-no-external-memory-and-finite-register.md), [05](claims/05-nearest-edge-step.md), [06](claims/06-cuboctahedron-o2-3.md), [light](definitions/light-cone.md) | [08b](claims/08b-a2-locality.md) |
| 10 | `quantum-dynamics` | `Theorem` | [08b. Теорема A2: локальность и центральная симметрия O_2(3)](claims/08b-a2-locality.md) | [06](claims/06-cuboctahedron-o2-3.md), [08a](claims/08a-a1-causality.md) | [08c](claims/08c-a15-iv263-seed.md) |
| 11 | `quantum-dynamics` | `Theorem` | [08c. Теорема A15: единственность начального 9-битного вектора IV(3) = 263](claims/08c-a15-iv263-seed.md) | [04](claims/04-z512-phase-ring.md), [08b](claims/08b-a2-locality.md) | — |
| 12 | `quantum-dynamics` | `Theorem` | [09a. Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](claims/09a-a5-vacuum-floor.md) | [04](claims/04-z512-phase-ring.md), [06](claims/06-cuboctahedron-o2-3.md) | [09b](claims/09b-a3-unitarity.md), [10](claims/10-symplectic-verlet-a13.md) |
| 13 | `quantum-dynamics` | `Theorem` | [09b. Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](claims/09b-a3-unitarity.md) | [04](claims/04-z512-phase-ring.md), [09a](claims/09a-a5-vacuum-floor.md) | [09c](claims/09c-a4-spinor-coherence.md), [10](claims/10-symplectic-verlet-a13.md), [11a](claims/11a-a7-density-ceiling.md) |
| 14 | `quantum-dynamics` | `Theorem` | [09c. Теорема A4: спинорная когерентность U(1) x SU(2)](claims/09c-a4-spinor-coherence.md) | [09b](claims/09b-a3-unitarity.md) | [10](claims/10-symplectic-verlet-a13.md), [11d](claims/11d-a14-u1-cpt-symmetry.md) |
| 15 | `quantum-dynamics` | `Theorem` | [10. Теорема A13: единственность двухшагового симплектического закона Верле](claims/10-symplectic-verlet-a13.md) | [02](claims/02-no-external-memory-and-finite-register.md), [04](claims/04-z512-phase-ring.md), [09a](claims/09a-a5-vacuum-floor.md), [09b](claims/09b-a3-unitarity.md), [09c](claims/09c-a4-spinor-coherence.md) | [11b](claims/11b-a6-pauli-ceiling-mixing.md), [11d](claims/11d-a14-u1-cpt-symmetry.md) |
| 16 | `quantum-dynamics` | `Theorem` | [11a. Теорема A7: потолок плотности четверть-диска rho_q <= 4096](claims/11a-a7-density-ceiling.md) | [04](claims/04-z512-phase-ring.md), [09b](claims/09b-a3-unitarity.md) | [11e](claims/11e-a16-pauli-exclusion.md) |
| 17 | `quantum-dynamics` | `Theorem` | [11b. Теорема A6: полупериод насыщения 256 и фазовое перемешивание](claims/11b-a6-pauli-ceiling-mixing.md) | [04](claims/04-z512-phase-ring.md), [10](claims/10-symplectic-verlet-a13.md) | [11c](claims/11c-a8-heisenberg-deadband-41.md) |
| 18 | `quantum-dynamics` | `Theorem` | [11c. Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](claims/11c-a8-heisenberg-deadband-41.md) | [06](claims/06-cuboctahedron-o2-3.md), [11b](claims/11b-a6-pauli-ceiling-mixing.md) | [11e](claims/11e-a16-pauli-exclusion.md) |
| 19 | `quantum-dynamics` | `Theorem` | [11d. Теорема A14: калибровочная U(1)-инвариантность и C/P/T-симметрия](claims/11d-a14-u1-cpt-symmetry.md) | [09c](claims/09c-a4-spinor-coherence.md), [10](claims/10-symplectic-verlet-a13.md) | — |
| 20 | `quantum-dynamics` | `Theorem` | [11e. Теорема A16: стационарность фермионного запрета Паули](claims/11e-a16-pauli-exclusion.md) | [11a](claims/11a-a7-density-ceiling.md), [11c](claims/11c-a8-heisenberg-deadband-41.md) | — |
| 21 | `electrodynamics` | `Theorem` | [12a. Теорема A10: целочисленное квантование потока и заряда](claims/12a-a10-flux-quantization.md) | [01](claims/01-no-external-observer.md), [04](claims/04-z512-phase-ring.md) | [12b](claims/12b-a11-vortex-stability.md), [12c](claims/12c-a9-discrete-cauchy-riemann.md) |
| 22 | `electrodynamics` | `Theorem` | [12b. Теорема A11: топологическая устойчивость вихрей](claims/12b-a11-vortex-stability.md) | [12a](claims/12a-a10-flux-quantization.md) | — |
| 23 | `electrodynamics` | `Theorem` | [12c. Теорема A9: дискретные условия Коши–Римана и пифагоров ротатор](claims/12c-a9-discrete-cauchy-riemann.md) | [06](claims/06-cuboctahedron-o2-3.md), [12a](claims/12a-a10-flux-quantization.md) | [12d](claims/12d-a12-macro-isotropy.md) |
| 24 | `electrodynamics` | `Theorem` | [12d. Теорема A12: макроизотропия дискретного лапласиана](claims/12d-a12-macro-isotropy.md) | [07](claims/07-cuboctahedron-laplacian-isotropy.md), [12c](claims/12c-a9-discrete-cauchy-riemann.md) | — |
| 25 | `genetics` | `Prediction` | [Окно ветвления сплайсинга интронов 12..42](claims/splicing-branch-window-12-42.md) | — | — |
| 26 | `genetics` | `Definition` | [Двухбитный регистр основания и октеты Румера на Z_4 / Z_16](claims/z4-base-register-and-rumer-octets.md) | — | — |

## Определения (`Definition`)

- `quantum-dynamics` — [Световой конус](definitions/light-cone.md) · Wikidata [`Q1137903`](https://www.wikidata.org/wiki/Q1137903)

## Записи исследовательского дневника

- [2026-12-19: Встреча с Catalog I (Claude Conjectures) и запуск OKF-бандла](diary/2026-12-19-catalog1-genetic-codes-and-splicing.md)

## Открытые гипотезы и следующие шаги (`next-steps/`)

- `Hypothesis` — [Сверка DQM с Catalog I (Claude Conjectures: генетические коды и сплайсинг)](next-steps/claude-conjectures-catalog1.md)
- `Hypothesis` — [Динамика сдвига шага чтения кодона (2, 4, 5 оснований) на автомате](next-steps/dynamic-codon-step-length.md)
