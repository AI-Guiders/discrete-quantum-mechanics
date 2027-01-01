---
type: Claim
title: "Поворотом дизъюнкта ⊕CNF-SAT точно сводится к ⊕2-SAT вдоль мировой линии"
description: "Замена каждого k-дизъюнкта (l_1 ∨ ... ∨ l_k) на k 2-дизъюнктов (¬u ∨ ¬l_i) с одной свежей переменной u даёт 1 расширение при истинности дизъюнкта и 2 расширения при ложности, сохраняя чётность #SAT (zhegalkinTop) на всей 2^n-тактовой мировой линии. В сочетании с Valiant (FOCS 2006) и Faben (arXiv:0809.1836) это фиксирует ⊕P-полноту ⊕2-SAT."
status: stable
tags: [claim, theorem, complexity, parity-2sat, clause-rotation, worldline, constructive]
domain: model-theory
sort: M
osn_kind: Theorem
depends_on:
  - claims/channel2-carry-degree-and-zhegalkin-worldline.md
file: "lean/Constructive/Parity2SatReduction.lean"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2027-01-01T11:20:00Z"
---

Для любой КНФ-формулы `cs : List (List Bool)` из $m$ дизъюнктов произвольной ширины заменим каждый дизъюнкт $c = (\ell_1 \lor \dots \lor \ell_k)$ на $k$ бинарных 2-дизъюнктов $(\neg u \lor \neg \ell_1) \land \dots \land (\neg u \lor \neg \ell_k)$ со свежей переменной $u$:

1. **Точный счёт расширений одного дизъюнкта (`clause_rotation_count`):**
   - если $\operatorname{evalClause}(c) = \mathrm{true}$, подходит ровно $1$ значение ($u = \mathrm{false}$);
   - если $\operatorname{evalClause}(c) = \mathrm{false}$, подходят оба значения $u \in \{\mathrm{false}, \mathrm{true}\}$ (ровно $2$).
2. **Сохранение чётности для дизъюнкта (`clause_rotation_parity`):**
   `(\mathrm{b2n}(\mathrm{rotatedClause}(\mathrm{false}, c)) + \mathrm{b2n}(\mathrm{rotatedClause}(\mathrm{true}, c))) \bmod 2 = \mathrm{b2n}(\mathrm{evalClause}(c))`.
3. **Сохранение чётности для всей КНФ (`cnf_rotation_parity`):**
   число расширений $m$ свежих переменных `rotatedCount cs` удовлетворяет `rotatedCount cs % 2 = b2n (evalCnf cs)`.
4. **Инвариантность `zhegalkinTop` (`⊕SAT`) на всей мировой линии (`worldline_cnf_rotation_parity`):**
   `zhegalkinTop n (fun x => rotatedCount (cnf x)) = zhegalkinTop n (fun x => b2n (evalCnf (cnf x)))` для всех $n \in \mathbb{N}$ и произвольной КНФ `cnf` (всего $n + m$ переменных).

Внешний контекст (литература): `⊕2-SAT` доказана `⊕P`-полной в **Valiant (FOCS 2006, pp. 509–517)** и для монотонного случая в **Faben (`arXiv:0809.1836`, Thm 3.5)**.
