---
type: Proof
title: "Вывод сохранения четверичной меры Крафта K_1024 = 1024, биекции на окнах Z_4^5 и критерия Октета I Румера"
description: "Поуровневое разбиение листьев полного 4-ичного дерева глубины 5 и проверка условной энтропии 3-й позиции на 16 стеблях генетического кода."
status: stable
tags: [proof, text-proof, genetics, kraft-mcmillan, prefix-code, rumer-octet, dqm]
domain: genetics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/kraft-mcmillan-variable-step-codon-surgery.md"
file: "docs/ru/books/book1-monograph/ch07.md"
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T19:35:00Z"
---

1. Раскрытие линейной комбинации даёт $1024 - 64 m_2 - 16 k_4 - 16 k_5 + 64 m_2 + 16 k_4 - 4 q_5 + 16 k_5 + 4 q_5 \equiv 1024$. Каждому кодовому слову $c \in \mathbb{Z}_4^{\Delta L}$ сопоставляется подмножество его продолжений $S(c) = c \cdot \mathbb{Z}_4^{5 - \Delta L} \subset \mathbb{Z}_4^5$ мощности $|S(c)| = 4^{5 - \Delta L}$.
2. Беспрефиксность словаря $\mathcal{C}$ эквивалентна попарной непересекаемости множеств $\{S(c)\}_{c \in \mathcal{C}}$. Поскольку сумма их мощностей равна $\sum_{c \in \mathcal{C}} |S(c)| = \mathcal{K}_{1024}(\mathcal{C}) = 1024 = |\mathbb{Z}_4^5|$, семейство $\{S(c)\}_{c \in \mathcal{C}}$ образует точное разбиение $\mathbb{Z}_4^5$: каждое $5$-буквенное окно попадает ровно в одно $S(c)$, однозначно задавая длину шага $\Delta L(c) \in \{2, 3, 4, 5\}$ и сохраняя обратимость разбора потока.
3. Факторизация отображения $\Phi: \mathbb{Z}_4^3 \to \mathcal{A}$ через проекцию $(b_1, b_2, b_3) \mapsto (b_1, b_2)$ существует для стебля $s = (b_1, b_2)$ тогда и только тогда, когда $|\{\Phi(s, b_3) : b_3 \in \mathbb{Z}_4\}| = 1$, что по определению выделяет в точности $8$ четырёхкратно вырожденных стеблей Октета I Румера (`UC, CU, CC, CG, AC, GU, GC, GG`), тогда как на всех $8$ стеблях Октета II $|\{\Phi(s, b_3)\}| \ge 2$.
