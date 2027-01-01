---
type: Claim
title: "Нижняя оценка памяти M >= 2^r для однопроходного прохода по мировой линии (EQ_r и IP_r)"
description: "Для любого r in N любой детерминированный однопроходный алгоритм через разрез префикс/суффикс мировой линии для явных коротких семейств равенства EQ_r и скалярного произведения mod 2 (IP_r) обязан иметь не менее 2^r внутренних состояний (>= r бит памяти). Доказано конструктивно без случайных таблиц (0 Classical.choice, 0 sorryAx)."
status: stable
tags: [claim, theorem, complexity, streaming, worldline, pigeonhole, constructive]
domain: model-theory
sort: M
osn_kind: Theorem
depends_on:
  - claims/channel2-carry-degree-and-zhegalkin-worldline.md
file: "lean/Constructive/WorldlineRankBound.lean"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2027-01-01T11:20:00Z"
---

Разобьём вход длины $2r$ на префикс $x \in \{0, 1\}^r$ (уже пройденный вдоль мировой линии) и суффикс $y \in \{0, 1\}^r$ (ещё не прочитанный). Пусть детерминированный однопроходный вычислитель сжимает $x$ в состояние $\operatorname{enc}(x) \in \{0, \dots, M - 1\}$ и затем вычисляет $f(x, y) = \operatorname{dec}(\operatorname{enc}(x), y)$ для всех $x, y \in \{0, 1\}^r$.

1. **Общая инъективность (`streaming_enc_inj_of_sep`):** если для любых различных $x_1 \ne x_2$ длины $r$ существует разделяющий суффикс $y$ с $f(x_1, y) \ne f(x_2, y)$, то $\operatorname{enc}$ инъективно.
2. **Конструктивный принцип Дирихле (`injective_on_range_ge_pow2`):** любое инъективное отображение из $\{0, 1\}^r$ в $\{0, \dots, M - 1\}$ вынуждает $2^r \le M$ (доказано через собственные конструктивные `allDistinct`, `memNatBool`, `eraseNat`, без `Classical.choice`).
3. **Явные короткие семейства ($O(r)$-описание, без `largeness` случайных таблиц):**
   - для проверки равенства `eqBool` (`eq_memory_ge_pow2`): $2^r \le M$ ($\ge r$ бит памяти);
   - для скалярного произведения $\bmod 2$ `ipBool` (`ip_memory_ge_pow2`): $2^r \le M$ ($\ge r$ бит памяти).
