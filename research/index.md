---
okf_version: "0.3"
type: Index
title: "DQM Research Bundle (Open Science Network)"
description: "OSN-совместимый OKF-бандл с человеко-читаемыми доказательствами (Claim Graph -> Theory {P} T {Q}) и записями исследовательского дневника."
status: draft
tags: [osn, okf, dqm, research]
osn_profile: "open-science-network/v1"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T13:00:00Z"
---

# DQM Research Bundle (Open Science Network)

Модульный OKF v0.3 бандл по схеме **`Research → Claim Graph (TextProof / MachineProof) → Theory ({P} T {Q})`**.

## Структура бандла

- [Журнал изменений](log.md)
- **Единая теория (`theories/`):**
  - [Discrete Quantum Mechanics (DQM): Единое естествознание](theories/dqm.md)
- **Цепочка утверждений и доказательств (`claims/`):**
  - [01. Отсутствие внешнего наблюдателя](claims/01-no-external-observer.md)
  - [02. Отсутствие внешней памяти и конечность регистра ячейки](claims/02-no-external-memory-and-finite-register.md)
  - [02a. Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](claims/02a-two-sorted-maltsev-model.md)
  - [03. Физическое происхождение уравнения Каталана и единственность d = 3](claims/03-catalan-equation.md)
  - [04. Девятибитный регистр Z_512 и вакуумный квант mu_vac = 1](claims/04-z512-phase-ring.md)
  - [05. Шаг эволюции строго по ближайшему двухосевому ребру](claims/05-nearest-edge-step.md)
  - [06. Кубооктаэдр O_2(3) как координационная оболочка](claims/06-cuboctahedron-o2-3.md)
  - [07. Изотропия лапласиана на кубооктаэдре O_2(3)](claims/07-cuboctahedron-laplacian-isotropy.md)
  - [08a. Теорема A1: каузальность одношаговой эволюции](claims/08a-a1-causality.md)
  - [08b. Теорема A2: локальность и центральная симметрия O_2(3)](claims/08b-a2-locality.md)
  - [08c. Теорема A15: единственность начального вектора IV(3) = 263](claims/08c-a15-iv263-seed.md)
  - [09a. Теорема A5: вакуумный пол mu >= 1](claims/09a-a5-vacuum-floor.md)
  - [09b. Теорема A3: дискретная унитарность](claims/09b-a3-unitarity.md)
  - [09c. Теорема A4: спинорная когерентность U(1) x SU(2)](claims/09c-a4-spinor-coherence.md)
  - [10. Теорема A13: единственность шага Верле](claims/10-symplectic-verlet-a13.md)
  - [11a. Теорема A7: потолок плотности rho_q <= 4096](claims/11a-a7-density-ceiling.md)
  - [11b. Теорема A6: полупериод 256 и фазовое перемешивание](claims/11b-a6-pauli-ceiling-mixing.md)
  - [11c. Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](claims/11c-a8-heisenberg-deadband-41.md)
  - [11d. Теорема A14: U(1)-инвариантность и C/P/T-симметрия](claims/11d-a14-u1-cpt-symmetry.md)
  - [11e. Теорема A16: стационарность запрета Паули](claims/11e-a16-pauli-exclusion.md)
  - [12a. Теорема A10: квантование потока и заряда](claims/12a-a10-flux-quantization.md)
  - [12b. Теорема A11: топологическая устойчивость вихрей](claims/12b-a11-vortex-stability.md)
  - [12c. Теорема A9: дискретные условия Коши–Римана](claims/12c-a9-discrete-cauchy-riemann.md)
  - [12d. Теорема A12: макроизотропия дискретного лапласиана](claims/12d-a12-macro-isotropy.md)
  - [Двухбитный регистр основания и октеты Румера](claims/z4-base-register-and-rumer-octets.md)
  - [Окно ветвления сплайсинга 12–42](claims/splicing-branch-window-12-42.md)
- **Исследовательский дневник (`diary/`):**
  - [2026-12-19: Встреча с Catalog I (генетические коды и сплайсинг)](diary/2026-12-19-catalog1-genetic-codes-and-splicing.md)
- **Следующие шаги и открытые гипотезы (`next-steps/`):**
  - [Сверка DQM с Catalog I (Claude Conjectures)](next-steps/claude-conjectures-catalog1.md)
  - [Динамика сдвига шага чтения кодона (2, 4, 5 оснований)](next-steps/dynamic-codon-step-length.md)
