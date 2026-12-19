---
type: Proof
title: "Текстовое доказательство шага по ближайшему двухосевому ребру"
description: "Невозможность дробных шагов, перескока через узел и чисто осевого поворота без внешней памяти."
status: stable
tags: [proof, text-proof, locality, nearest-edge, dqm]
domain: lattice-geometry
sort: M
osn_kind: Proof
proof_kind: TextProof
proves: "claims/05-nearest-edge-step.md"
book_ref: "books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T01:30:00Z"
---

# Текстовое доказательство шага по ближайшему двухосевому ребру

1. В силу неделимости элементарного объёма ([02b](../claims/02b-finite-cell-register.md)) промежуточных дробных положений между ячейками не существует.
2. В силу локальности причинного взаимодействия за $1$ такт состояние передаётся только непосредственному соседу без перескока через узел.
3. На чисто осевой кубической сетке ($\pm\mathbf{e}_i$) поворот на ортогональную ось требует $2$ тактов, и промежуточный узел был бы вынужден помнить ось прихода во внешней памяти, что запрещено утверждением [02b](../claims/02b-finite-cell-register.md). Следовательно, каждый элементарный переход обязан иметь ненулевые проекции на две ортогональные оси сразу.
