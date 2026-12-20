---
type: Claim
title: Биективность четырёхслотового оператора чтения-синтеза на Z_4 и защита стыков кодонов от внефазового старта
description: "Безветвевая пара операторов grooveSynthOp / grooveReadOp задаёт точную правую инверсию на Z_4, а фиксация нечётного бита третьей позиции кодона (b_3 in {C, G}) сохраняет обратимость по 20 аминокислотным классам и исключает внефазовый кодон ATG на всех 400 стыках."
tags:
  - claim
  - theorem
  - genetics
  - z4-register
  - frame-protection
  - bijection
  - dqm
status: stable
domain: genetics
sort: M
osn_kind: Theorem
depends_on:
  - claims/03-catalan-equation.md
  - definitions/z4-base-register-and-rumer-octets.md
  - claims/rumer-21-classes-second-shell-catalan-equivalence.md
language: ru-RU
---

На двухбитном регистре оснований $\mathbb{Z}_4$ (`0 = U/T`, `1 = C`, `2 = A`, `3 = G`, [регистр $\mathbb{Z}_4$](../definitions/z4-base-register-and-rumer-octets.md)) и пространстве $21$ смыслового класса кода ([замыкание 21 класса Румера](rumer-21-classes-second-shell-catalan-equivalence.md)) при $d = 3$ ([03](03-catalan-equation.md)) выполняются точные операторные тождества:

1. **Точная обратимость операторов синтеза и чтения на $\mathbb{Z}_4$:** безветвевой оператор `grooveSynthOp` ($0 \mapsto 3$, $1 \mapsto 19$, $2 \mapsto 15$, $3 \mapsto 2$) и оператор распознавания `grooveReadOp` удовлетворяют для каждого $b \in \mathbb{Z}_4$:

    $$
    \mathrm{grooveSynthOp}(3, b) < 21, \qquad \mathrm{grooveReadOp}\bigl(3, \mathrm{grooveSynthOp}(3, b)\bigr) = b.
    $$

2. **Обратимость по 20 кодирующим классам и защита рамки на всех $20 \times 20 = 400$ стыках:** канонический кодировщик `aminoAcidToTripletCodonOp`, выбирающий для каждого из $20$ аминокислотных классов триплет с нечётным младшим битом третьей позиции ($b_3 \bmod 2 = 1$, т.е. $b_3 \in \{1, 3\}$), является точным правым обратным к `tripletCodonToAminoAcidOp`, а на конкатенации любой пары таких триплетов $(b_1 b_2 b_3)(b_4 b_5 b_6)$ ни сдвиг рамки $+1$ $(b_2, b_3, b_4)$, ни сдвиг рамки $+2$ $(b_3, b_4, b_5)$ не образует старт-триплет `ATG` $ = (2, 0, 3)$.
