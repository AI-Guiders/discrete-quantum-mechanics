---
type: Publication
title: "Вывод размерности d = 3, кубооктаэдра O_2(3) и фазовой группы Z/512Z из замкнутости природы"
description: "Конструктивный вывод размерности пространства d = 3 через уравнение Каталана 1 + 2^d = d^2, 9-битного регистра, группы Z/512Z и решётки кубооктаэдра O_2(3) из отсутствия внешнего наблюдателя и внешней памяти."
status: stable
tags: [publication, paper, foundations, catalan, z512, cuboctahedron, dqm]
domain: foundations
sort: M
osn_kind: Publication
authors:
  - "Д. А. Каратаев"
venue: "Preprint"
date: "2026"
language: ru-RU
acknowledgments: "Базовые константы и изотропия кубооктаэдра верифицированы в Lean 4 (lean/MtCarrier/Spec.lean, Cuboctahedron.lean)."
sections:
  - heading: "1. Замкнутость природы и уравнение Каталана"
    intro: "Из отсутствия внешнего наблюдателя и внешней памяти выводится конечность локального регистра ячейки и единственность размерности d = 3."
    include_proofs: true
    nodes:
      - claims/01-no-external-observer.md
      - claims/02a-no-external-memory.md
      - claims/02b-finite-cell-register.md
      - claims/02c-reversible-two-step-evolution.md
      - claims/03-catalan-equation.md
  - heading: "2. Фазовая группа Z/512Z и кубооктаэдр O_2(3)"
    intro: "Размерность d = 3 фиксирует 9-битный регистр, группу фазовых сдвигов Z/512Z, шаг эволюции по двухосевому ребру и изотропную решётку O_2(3)."
    include_proofs: true
    nodes:
      - claims/04d-cell-register-bitwidth.md
      - claims/04a-z512-phase-ring.md
      - claims/04b-vacuum-quantum-mu-vac.md
      - claims/04c-square-face-l1-identity.md
      - definitions/cuboctahedron-o2-3.md
      - definitions/fcc-lattice.md
      - claims/05-nearest-edge-step.md
      - claims/06-cuboctahedron-so3-dimension.md
      - claims/07-cuboctahedron-laplacian-isotropy.md
      - claims/07b-cuboctahedron-spheres-and-surface.md
    outro: "Тем самым все геометрические и фазовые константы модели фиксируются без единого свободного параметра."
---

В статье из первых принципов (отсутствие внешнего наблюдателя и внешней памяти) выводится единственность трёхмерного пространства ($d = 3$), $9$-битного фазового регистра $\mathbb{Z}/512\mathbb{Z}$ и $12$-лучевой решётки кубооктаэдра $O_2(3)$.
