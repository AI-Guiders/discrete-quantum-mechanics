---
type: Proof
title: "Доказательство редукции ⊕CNF-SAT → ⊕2-SAT поворотом дизъюнкта"
description: "Пошаговый вывод точного счёта расширений (1 vs 2), индукции по списку дизъюнктов КНФ и сохранения старшего коэффициента Жегалкина zhegalkinTop на 2^n-тактовой мировой линии."
status: stable
tags: [proof, text-proof, complexity, parity-2sat, clause-rotation, worldline, constructive]
domain: model-theory
sort: M
osn_kind: Proof
kind: Text
proves: "claims/parity-2sat-clause-rotation.md"
file: "lean/Constructive/Parity2SatReduction.lean"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2027-01-01T11:20:00Z"
---

1. **Случай $u = \mathrm{false}$ (`rotatedClause_false`):** в каждом бинарном дизъюнкте $(\neg u \lor \neg \ell_i)$ первый литерал истинен, поэтому вся конъюнкция тождественно равна $\mathrm{true}$ (1 расширение).
2. **Случай $u = \mathrm{true}$ (`rotatedClause_true`):** $\neg u = \mathrm{false}$, поэтому конъюнкция сводится к $\bigwedge_i \neg \ell_i = \neg \bigvee_i \ell_i = \neg \operatorname{evalClause}(c)$.
3. **Сумма по $u \in \{\mathrm{false}, \mathrm{true}\}$ (`clause_rotation_count`, `clause_rotation_parity`):**
   - при $\operatorname{evalClause}(c) = \mathrm{true}$: $1 + 0 = 1 \equiv 1 \pmod 2$;
   - при $\operatorname{evalClause}(c) = \mathrm{false}$: $1 + 1 = 2 \equiv 0 \pmod 2$.
4. **Индукция по списку дизъюнктов (`cnf_rotation_parity`):** число расширений независимых свежих переменных $(u_1, \dots, u_m)$ раскладывается в произведение. По мультипликативности остатка $\bmod 2$ и шагу (3) получаем `rotatedCount cs % 2 = b2n (evalCnf cs)`.
5. **Подстановка в мировую линию (`worldline_cnf_rotation_parity`):** применяя `sumRange_mod2_congr` вдоль $t = 0, \dots, 2^n - 1$, получаем совпадение `zhegalkinTop` (то есть `⊕SAT`) для исходной КНФ и повёрнутой 2-КНФ на $n + m$ переменных. Машинная проверка: `lean/Constructive/Parity2SatReduction.lean`.
