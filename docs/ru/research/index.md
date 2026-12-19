# Исследовательский граф DQM (OKF / OSN)

Страницы этого раздела **автоматически сгенерированы** скриптом `tools/build_research_docs.py` из единого источника — OKF-бандла `research/`.

## Единая теория

- **[Discrete Quantum Mechanics (DQM): Единое естествознание](theories/dqm.md)** (`carrier: Discrete`)
  - **Предусловие `{P}`:** U замкнута по взаимодействиям (нет внешнего наблюдателя и внешней памяти); элементарный объём ячейки S_cell неделим
  - **Постусловие `{Q}`:** d = 3 (1 + 2^d = d^2), конечный 9-битный регистр Z_512, решётка O_2(3) (12 соседей), обратимая двухтактовая локальная эволюция

## Топологическая цепь утверждений (`Claim Graph`)

| № | Домен | Вид | Утверждение | Предпосылки (`depends_on`) | Следствия |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | `foundations` | `Axiom` | [01. Отсутствие внешнего наблюдателя (замкнутость природы по взаимодействиям)](claims/01-no-external-observer.md) | — | [02](claims/02-no-external-memory-and-finite-register.md) |
| 2 | `foundations` | `Theorem` | [02. Отсутствие внешней памяти у природы и конечность регистра ячейки](claims/02-no-external-memory-and-finite-register.md) | [01](claims/01-no-external-observer.md) | [02a](claims/02a-two-sorted-maltsev-model.md), [03](claims/03-catalan-equation.md), [05](claims/05-nearest-edge-step.md), [10](claims/10-symplectic-verlet-a13.md) |
| 3 | `model-theory` | `Theorem` | [02a. Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](claims/02a-two-sorted-maltsev-model.md) | [02](claims/02-no-external-memory-and-finite-register.md) | — |
| 4 | `foundations` | `Theorem` | [03. Физическое происхождение уравнения Каталана и единственность d = 3](claims/03-catalan-equation.md) | [02](claims/02-no-external-memory-and-finite-register.md) | [04](claims/04-z512-phase-ring.md), [06](claims/06-cuboctahedron-o2-3.md) |
| 5 | `foundations` | `Corollary` | [04. Девятибитный регистр Z_512 и вакуумный квант mu_vac = 1](claims/04-z512-phase-ring.md) | [03](claims/03-catalan-equation.md) | [08](claims/08-causal-lattice-a1-a2-a15.md), [09](claims/09-vacuum-floor-unitarity-spinor-a3-a4-a5.md), [10](claims/10-symplectic-verlet-a13.md), [12](claims/12-topological-cr-holonomy-a9-a10-a11-a12.md) |
| 6 | `lattice-geometry` | `Lemma` | [05. Шаг эволюции строго по ближайшему двухосевому ребру](claims/05-nearest-edge-step.md) | [02](claims/02-no-external-memory-and-finite-register.md) | [06](claims/06-cuboctahedron-o2-3.md), [08](claims/08-causal-lattice-a1-a2-a15.md) |
| 7 | `lattice-geometry` | `Theorem` | [06. Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](claims/06-cuboctahedron-o2-3.md) | [03](claims/03-catalan-equation.md), [05](claims/05-nearest-edge-step.md) | [07](claims/07-cuboctahedron-laplacian-isotropy.md), [08](claims/08-causal-lattice-a1-a2-a15.md), [09](claims/09-vacuum-floor-unitarity-spinor-a3-a4-a5.md), [11](claims/11-ceilings-symmetry-pauli-a6-a7-a8-a14-a16.md) |
| 8 | `lattice-geometry` | `Theorem` | [07. Изотропия второго момента и сцепление четвёртого момента на O_2(3)](claims/07-cuboctahedron-laplacian-isotropy.md) | [06](claims/06-cuboctahedron-o2-3.md) | [12](claims/12-topological-cr-holonomy-a9-a10-a11-a12.md) |
| 9 | `quantum-dynamics` | `Theorem` | [08. Теоремы A1, A2, A15: каузальность, локальность и начальный вектор IV(3) = 263](claims/08-causal-lattice-a1-a2-a15.md) | [04](claims/04-z512-phase-ring.md), [05](claims/05-nearest-edge-step.md), [06](claims/06-cuboctahedron-o2-3.md) | — |
| 10 | `quantum-dynamics` | `Theorem` | [09. Теоремы A5, A3, A4: вакуумный пол, унитарность и спинорная когерентность](claims/09-vacuum-floor-unitarity-spinor-a3-a4-a5.md) | [04](claims/04-z512-phase-ring.md), [06](claims/06-cuboctahedron-o2-3.md) | [10](claims/10-symplectic-verlet-a13.md), [11](claims/11-ceilings-symmetry-pauli-a6-a7-a8-a14-a16.md) |
| 11 | `quantum-dynamics` | `Theorem` | [10. Теорема A13: единственность двухшагового симплектического закона Верле](claims/10-symplectic-verlet-a13.md) | [02](claims/02-no-external-memory-and-finite-register.md), [04](claims/04-z512-phase-ring.md), [09](claims/09-vacuum-floor-unitarity-spinor-a3-a4-a5.md) | [11](claims/11-ceilings-symmetry-pauli-a6-a7-a8-a14-a16.md) |
| 12 | `quantum-dynamics` | `Theorem` | [11. Теоремы A6, A7, A8, A14, A16: потолки кольца, затвор 41, симметрии и запрет Паули](claims/11-ceilings-symmetry-pauli-a6-a7-a8-a14-a16.md) | [06](claims/06-cuboctahedron-o2-3.md), [09](claims/09-vacuum-floor-unitarity-spinor-a3-a4-a5.md), [10](claims/10-symplectic-verlet-a13.md) | [12](claims/12-topological-cr-holonomy-a9-a10-a11-a12.md) |
| 13 | `electrodynamics` | `Theorem` | [12. Теоремы A9, A10, A11, A12: дискретные условия Коши–Римана, квантование заряда, вихри и изотропия](claims/12-topological-cr-holonomy-a9-a10-a11-a12.md) | [04](claims/04-z512-phase-ring.md), [07](claims/07-cuboctahedron-laplacian-isotropy.md), [11](claims/11-ceilings-symmetry-pauli-a6-a7-a8-a14-a16.md) | — |
| 14 | `genetics` | `Prediction` | [Окно ветвления сплайсинга интронов 12..42](claims/splicing-branch-window-12-42.md) | — | — |
| 15 | `genetics` | `Definition` | [Двухбитный регистр основания и октеты Румера на Z_4 / Z_16](claims/z4-base-register-and-rumer-octets.md) | — | — |

## Записи исследовательского дневника

- [2026-12-19: Встреча с Catalog I (Claude Conjectures) и запуск OKF-бандла](diary/2026-12-19-catalog1-genetic-codes-and-splicing.md)

## Открытые гипотезы и следующие шаги (`next-steps/`)

- `Hypothesis` — [Сверка DQM с Catalog I (Claude Conjectures: генетические коды и сплайсинг)](next-steps/claude-conjectures-catalog1.md)
- `Hypothesis` — [Динамика сдвига шага чтения кодона (2, 4, 5 оснований) на автомате](next-steps/dynamic-codon-step-length.md)
