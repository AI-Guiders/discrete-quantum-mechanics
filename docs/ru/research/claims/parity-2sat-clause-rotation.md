# Поворотом дизъюнкта ⊕CNF-SAT точно сводится к ⊕2-SAT вдоль мировой линии

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `model-theory` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `156/201` · **Язык:** `ru-RU`
    - **Файл:** [`lean/Constructive/Parity2SatReduction.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/Parity2SatReduction.lean)

## Предпосылки

- [Точная степень, мировая линия и старший коэффициент Жегалкина переноса Канала 2](channel2-carry-degree-and-zhegalkin-worldline.md)

Для любой КНФ-формулы `cs : List (List Bool)` из $m$ дизъюнктов произвольной ширины заменим каждый дизъюнкт $c = (\ell_1 \lor \dots \lor \ell_k)$ на $k$ бинарных 2-дизъюнктов $(\neg u \lor \neg \ell_1) \land \dots \land (\neg u \lor \neg \ell_k)$ со свежей переменной $u$:

1.  **Точный счёт расширений одного дизъюнкта (`clause_rotation_count`):**
    
    - если $\operatorname{evalClause}(c) = \mathrm{true}$, подходит ровно $1$ значение ($u = \mathrm{false}$);
    - если $\operatorname{evalClause}(c) = \mathrm{false}$, подходят оба значения $u \in \{\mathrm{false}, \mathrm{true}\}$ (ровно $2$).

2.  **Сохранение чётности для дизъюнкта (`clause_rotation_parity`):**
    `(\mathrm{b2n}(\mathrm{rotatedClause}(\mathrm{false}, c)) + \mathrm{b2n}(\mathrm{rotatedClause}(\mathrm{true}, c))) \bmod 2 = \mathrm{b2n}(\mathrm{evalClause}(c))`.

3.  **Сохранение чётности для всей КНФ (`cnf_rotation_parity`):**
    число расширений $m$ свежих переменных `rotatedCount cs` удовлетворяет `rotatedCount cs % 2 = b2n (evalCnf cs)`.

4.  **Инвариантность `zhegalkinTop` (`⊕SAT`) на всей мировой линии (`worldline_cnf_rotation_parity`):**
    `zhegalkinTop n (fun x => rotatedCount (cnf x)) = zhegalkinTop n (fun x => b2n (evalCnf (cnf x)))` для всех $n \in \mathbb{N}$ и произвольной КНФ `cnf` (всего $n + m$ переменных).

Внешний контекст (литература): `⊕2-SAT` доказана `⊕P`-полной в **Valiant (FOCS 2006, pp. 509–517)** и для монотонного случая в **Faben (`arXiv:0809.1836`, Thm 3.5)**.

## Доказательство (`Text`): [Доказательство редукции ⊕CNF-SAT → ⊕2-SAT поворотом дизъюнкта](../proofs/parity-2sat-clause-rotation-text.md)

*Lean 4:* [`lean/Constructive/Parity2SatReduction.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/Parity2SatReduction.lean)

1.  **Случай $u = \mathrm{false}$ (`rotatedClause_false`):** в каждом бинарном дизъюнкте $(\neg u \lor \neg \ell_i)$ первый литерал истинен, поэтому вся конъюнкция тождественно равна $\mathrm{true}$ (1 расширение).

2.  **Случай $u = \mathrm{true}$ (`rotatedClause_true`):** $\neg u = \mathrm{false}$, поэтому конъюнкция сводится к $\bigwedge_i \neg \ell_i = \neg \bigvee_i \ell_i = \neg \operatorname{evalClause}(c)$.

3.  **Сумма по $u \in \{\mathrm{false}, \mathrm{true}\}$ (`clause_rotation_count`, `clause_rotation_parity`):**
    
    - при $\operatorname{evalClause}(c) = \mathrm{true}$: $1 + 0 = 1 \equiv 1 \pmod 2$;
    - при $\operatorname{evalClause}(c) = \mathrm{false}$: $1 + 1 = 2 \equiv 0 \pmod 2$.

4.  **Индукция по списку дизъюнктов (`cnf_rotation_parity`):** число расширений независимых свежих переменных $(u_1, \dots, u_m)$ раскладывается в произведение. По мультипликативности остатка $\bmod 2$ и шагу (3) получаем `rotatedCount cs % 2 = b2n (evalCnf cs)`.

5.  **Подстановка в мировую линию (`worldline_cnf_rotation_parity`):** применяя `sumRange_mod2_congr` вдоль $t = 0, \dots, 2^n - 1$, получаем совпадение `zhegalkinTop` (то есть `⊕SAT`) для исходной КНФ и повёрнутой 2-КНФ на $n + m$ переменных. Машинная проверка: `lean/Constructive/Parity2SatReduction.lean`.

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
