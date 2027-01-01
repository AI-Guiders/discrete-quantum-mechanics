---
type: Proof
title: Вывод мощности трёхсферного шара B_3(3) = 147
description: Пошаговый вывод формулы мощности координационной сферы S_k(3) = 10k^2 + 2 и суммирования центрального узла с первыми тремя сферами ГЦК до B_3(3) = 147 = 3 * 7^2.
tags:
  - proof
  - text-proof
  - biology
  - nucleosome
  - dqm
generated:
  by: opencode/gemini-helium
  at: "2027-01-01T11:30:00Z"
status: stable
domain: lattice-geometry
sort: M
osn_kind: Proof
kind: Text
proves: claims/cuboctahedron-ball-147-and-shell-parity-mismatch.md
file: lean/MtCarrier/OntogenyMutagenesis.lean
language: ru-RU
---

1. **Мощность координационных сфер ГЦК:** для $k \ge 1$ число узлов на $k$-й оболочке кубооктаэдра задаётся формулой $S_k(3) = 10 k^2 + 2$ ([определение ГЦК](../definitions/fcc-lattice.md)), а центральный узел ($k = 0$) даёт $S_0(3) = 1$.
2. **Подстановка для $k = 0, 1, 2, 3$:**
   - $S_0(3) = 1$ (центр);
   - $S_1(3) = 10 \cdot 1^2 + 2 = 12$ (первая координационная сфера $O_2(3)$);
   - $S_2(3) = 10 \cdot 2^2 + 2 = 42$ (вторая сфера);
   - $S_3(3) = 10 \cdot 3^2 + 2 = 92$ (третья сфера).
3. **Пошаговое суммирование объёма шара $B_3(3)$:**
   $$B_1(3) = 1 + 12 = 13 = N_\phi, \qquad B_2(3) = 13 + 42 = 55, \qquad B_3(3) = 55 + 92 = 147.$$
4. **Факторизация:** $147 = 3 \cdot 49 = 3 \cdot 7^2$, причём остаток $147 \bmod 10 = 7$ отличает его от любой одиночной оболочки $10 k^2 + 2$ (см. `caspar-klug-capsid-mismatch-text.md`). Машинная проверка: `lean/MtCarrier/OntogenyMutagenesis.lean`.
