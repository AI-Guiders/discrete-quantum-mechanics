---
type: Claim
title: "Точная степень, мировая линия и старший коэффициент Жегалкина переноса Канала 2"
description: "Для любой ширины k in N: перенос Канала 2 равен единственному моному prod x_i с 2^k - 1 выполняющими прообразами, altSumK k carryInd = (-1)^k != 0 (запрет степени < k), совпадает со знакопеременной суммой вдоль 2^k-тактовой лексикографической мировой линии без хранимой таблицы, а по модулю 2 даёт старший коэффициент Жегалкина 1."
status: stable
tags: [claim, theorem, zhegalkin, carry, complexity, worldline, walsh, constructive]
domain: model-theory
sort: M
osn_kind: Theorem
depends_on:
  - definitions/axial-infinity-t.md
  - claims/post-completeness-and-3sat-channel-branching.md
file: "lean/Constructive/ZhegalkinWorldline.lean"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2026-12-30T18:30:00Z"
---

Для любой ширины дизъюнкта $k \in \mathbb{N}$ и булева индикатора переноса Канала 2 `carryInd : List Bool → Int` ($1$ iff все входы `true` = `256`, иначе $0$):

1. **Единственный моном и прообразы:** `carryInd xs = ∏ b2i(x_i)`, причём среди всех $2^k$ входов ровно $1$ даёт `1` и ровно $2^k - 1$ дают `0`.
2. **Точная степень для всех $k \in \mathbb{N}$:** $k$-мерный гиперкубный дифференциал `altSumK k carryInd = (-1)^k ≠ 0`, тогда как для любой функции, не зависящей хотя бы от одной координаты $i < k$ (и любой их суммы, т. е. полинома степени $< k$), `altSumK k p = 0`.
3. **Лексикографическая мировая линия (без таблицы $2^k$):**
   $$\operatorname{altSumK}(k, f) = \sum_{t=0}^{2^k - 1} (-1)^{\operatorname{popcount}(\operatorname{bits}_k(t))} f(\operatorname{bits}_k(t)).$$
4. **Старший коэффициент Жегалкина ($\mathbb{F}_2$):** по модулю $2$ знак `(-1)^popcount` сокращается, и старший коэффициент Жегалкина равен чётности суммы вдоль мировой линии (`worldlineSum k carryInd % 2 = 1`, против `0` для всех функций степени $< k$).
5. **Следствие для `odd-#SAT` и `Unique-SAT` (Z4–Z6):** для любой формулы $f$ с нечётным числом решений (`worldlineSum k f % 2 = 1`, включая `Unique-SAT`, $\#\mathrm{SAT}(f) = 1$) имеем `zhegalkinTop k f = 1`, `altSumK k f ≠ 0`, и ни одна функция с `altSumK k p = 0` (любой полином степени $< k$) не совпадает с $f$ даже по модулю `2`. Обратно, любая функция с `altSumK k p = 0` имеет чётную сумму на мировой линии (`worldlineSum k p % 2 = 0`).
6. **Коллапс беспереносной линейной суммы:** на полной симметричной `UNSAT` 3-SAT (8 дизъюнктов) точный дефект Канала 2 равен `1` везде, а линейная сумма без переноса тождественно равна `1024`.
