---
type: Publication
title: "Квантовая химия без эмпирических функционалов DFT на решётке O_2(3) x Z/512Z"
description: "Замкнутый вывод периодической системы, графового оператора Дирака, потенциалов ионизации, ковалентных радиусов, углов гидридов, фазовой диаграммы воды и многочастичных операторов катализа без эмпирического E_xc[rho]."
status: stable
tags: [publication, paper, chemistry, dft-free, lean4, nist, dqm]
domain: chemistry
sort: M->T
osn_kind: Publication
authors:
  - "Д. А. Каратаев"
venue: "Preprint"
date: "2026"
language: ru-RU
acknowledgments: "Операторы связи, многочастичного окружения, селективность Вудворда–Хоффмана и 3D-автомат катализа верифицированы в Lean 4 (ChemicalBonding.lean, MendeleevPeriodicTable.lean, NuclearShells.lean)."
sections:
  - heading: "1. Периодическая таблица, графовый оператор Дирака и ядерные оболочки"
    intro: "Инварианты кубооктаэдра O_2(3) и конечность дискретной функции Грина G_FCC(0) задают подоболочки (s, p, d, f), длины периодов таблицы Менделеева, благородные газы и самосопряжённый оператор Дирака."
    include_proofs: true
    nodes:
      - definitions/fcc-lattice.md
      - claims/atomic-subshells-spdf.md
      - claims/noble-gas-atomic-numbers.md
      - claims/fcc-dirac-green-function.md
      - claims/madelung-periods-and-eighth-period-thresholds.md
      - claims/nuclear-magic-numbers.md
      - claims/island-of-stability-184.md
  - heading: "2. Экранирование Z_eff, потенциалы ионизации, ковалентные радиусы и вода"
    intro: "Без подгоночных параметров выводятся первые потенциалы ионизации 1–2 периодов, ковалентные радиусы 1–3 периодов, углы гидридов, диофантов отбор полимерных хребтов Z_1 + Z_2 = 13 и фазовые точки воды."
    include_proofs: true
    nodes:
      - claims/node-screening-zeff-and-ionization.md
      - claims/covalent-radii-periods-1-to-3.md
      - claims/hydride-bond-angles.md
      - claims/peptide-backbone-diophantine-13.md
      - claims/silicon-pi-bond-suppression.md
      - claims/24a-hydrogen-bond-and-life-windows.md
      - claims/water-hydrogen-bond-phase-diagram.md
  - heading: "3. Операторная алгебра связи, многочастичное окружение и катализ"
    intro: "Химическая связь и каталитическое переключение на Z/512Z описываются точными билинейными операторами с постоянным вронскианом, законом Гесса, селективностью Вудворда–Хоффмана и инкапсулированным 3D-автоматом."
    include_proofs: true
    nodes:
      - claims/chemical-bond-l1-and-saddle-128.md
      - claims/discrete-hess-law-cycle.md
      - claims/26a-constant-wronskian-and-newton-leibniz.md
      - claims/multibody-holonomy-bilinear-operators.md
      - claims/woodward-hoffmann-huckel-selectivity.md
      - claims/22e-coherent-barrier-collapse-139.md
      - claims/encapsulated-3d-catalytic-gate.md
    outro: "Таким образом, весь спектр от структуры электронных оболочек до многочастичного катализа выводится на решётке O_2(3) x Z/512Z без эмпирических обменно-корреляционных функционалов."
---

В работе строится конструктивная альтернатива методу функционала плотности Кон–Шэма на решётке $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$: от конечной функции Грина $G_{\mathrm{FCC}}$ и поузлового экранирования до многочастичных билинейных операторов окружения и открытия каталитических ворот в 3D-автомате.
