---
type: Proof
title: "Вывод изотропии моментов и единственности O_2(3) среди орбит Мура"
description: "Прямой расчёт 2-го и 4-го моментов орбит O_1, O_2, O_3 и исчерпывающий перебор делимости (1 + z) | (521 + z)."
status: stable
tags: [proof, isotropy, laplacian, cuboctahedron, dqm]
domain: lattice-geometry
sort: M
osn_kind: Proof
kind: Text
proves: "claims/07-cuboctahedron-laplacian-isotropy.md"
file: "books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T06:20:00Z"
---

1. **Моменты орбит окрестности Мура:** $26$ ненулевых векторов $\{-1, 0, +1\}^3 \setminus \{\mathbf{0}\}$ распадаются на три $O_h$-орбиты: $O_1(3)$ ($6$ осевых векторов, $\|e\|_1 = 1$), $O_2(3)$ ($12$ двухосевых векторов, $\|e\|_1 = 2$) и $O_3(3)$ ($8$ диагональных векторов, $\|e\|_1 = 3$).
    - В силу нечётности по каждой координате $\sum e_\alpha e_\beta = 0$ при $\alpha \ne \beta$ для всех трёх орбит, а диагональные суммы равны $\sum_{O_1} e_\alpha^2 = 2$, $\sum_{O_2} e_\alpha^2 = 8$, $\sum_{O_3} e_\alpha^2 = 8$, то есть второй момент $\propto I_3$.
    - В четвёртом моменте для $\alpha \ne \beta$:

        $$
        \sum_{\mathbf{e} \in O_1(3)} e_\alpha^2 e_\beta^2 = 0, \qquad
        \sum_{\mathbf{e} \in O_2(3)} e_\alpha^2 e_\beta^2 = 4, \qquad
        \sum_{\mathbf{e} \in O_3(3)} e_\alpha^2 e_\beta^2 = 8.
        $$

        На $O_1(3)$ межосевое сцепление равно нулю (кубическая анизотропия) и поворот на $90^\circ$ невозможен за $1$ такт без внешней памяти ([05](../claims/05-nearest-edge-step.md)).

2. **Исчерпывающий отбор по делимости фазового бюджета:** для $7$ непустых объединений орбит $(b_1, b_2, b_3) \in \{0, 1\}^3 \setminus \{(0,0,0)\}$ с числом соседей $z = 6b_1 + 12b_2 + 8b_3$ условие равномерного распределения $(512 + (1 + z) + 8) \equiv 0 \pmod{1 + z}$ сводится к $(1 + z) \mid 520$:
    - $520 = 2^3 \cdot 5 \cdot 13$;
    - возможные значения $(1 + z)$ для $7$ объединений: $7$ ($O_1$), $9$ ($O_3$), $13$ ($O_2$), $15$ ($O_1 \cup O_3$), $19$ ($O_1 \cup O_2$), $21$ ($O_2 \cup O_3$), $27$ ($O_1 \cup O_2 \cup O_3$);
    - из этого списка ровно одно число делит $520$: $1 + z = 13 \iff z = 12$, что однозначно выбирает $O_2(3)$.
