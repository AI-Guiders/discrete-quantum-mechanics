---
type: Proof
title: "Вывод преодоления предела Ландауэра и 12-лучевого демона Максвелла"
description: "Деление 256 на 12 лучей O_2(3) и обнуление диссипативных квантов ниже порога 41."
status: stable
tags: [proof, text-proof, quantum-dynamics, landauer-limit, maxwell-demon, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/landauer-bypass-and-maxwell-demon-o2-3.md"
file: "docs/ru/books/book1-monograph/ch08.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T06:22:00Z"
---

1. При эволюции в обратимой двухшаговой схеме Верле ([10](../claims/10-symplectic-verlet-a13.md)) без необратимого стирания и при амплитуде импульса $|\Phi| < 41$ ([11c](../claims/11c-a8-heisenberg-deadband-41.md)) квантовое число энергии равно $\hat{n}_E(\Phi) = 0$.
2. Деление максимального сдвига $\Phi_{\mathrm{Pauli}} = 256$ по $12$ лучам кубооктаэдра $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md)) с округлением вниз даёт $\lfloor 256 / 12 \rfloor = 21 < 41$, поэтому диссипативный затвор не срабатывает, а суммарный баллистический ток равен $12 \cdot 21 = 252$.
