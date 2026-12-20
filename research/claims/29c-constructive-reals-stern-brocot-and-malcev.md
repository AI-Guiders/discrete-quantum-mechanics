---
type: Claim
title: "29c. Конструктивное построение R и C через дерево Штерна–Броко и теорема Мальцева"
description: "Дерево Штерна–Броко сохраняет вронскиан интервалов под действием SL_2(Z), L^1-окружность S_{L^1}(Q) биективно изоморфна S^1(C), а фактор по ядру гомоморфизма с сечением удовлетворяет той же элементарной теории (теорема Мальцева)."
status: stable
tags: [claim, theorem, stern-brocot, malcev, constructive-reals, book5]
domain: model-theory
sort: M
osn_kind: Theorem
depends_on:
  - claims/26b-weierstrass-circle-and-division-free-fields.md
  - claims/29b-counterwave-dichotomy-and-model-independence.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Поля $\mathbb{Q}$, $\mathbb{R}$ и $\mathbb{C}$ (включая единичную окружность $S^1(\mathbb{C})$) строятся конструктивно как проективный предел рациональных интервалов:

1. Деление интервала $[p_L/q_L, p_R/q_R]$ медиантой в дереве Штерна–Броко сохраняет определитель $\Delta(p_L, q_L, p_R, q_R) = p_R q_L - p_L q_R$, а действие матрицы $A \in M_2(\mathbb{Z})$ умножает его на $\det A$.
2. Стереографическая параметризация Вейерштрасса на $L^1$-окружности $S_{L^1}(Q)$ биективно обращается без корней линейной матричной системой $(Q^2 + X, Q^2 - X)^{\mathsf{T}} \equiv 2Q (C, S)^{\mathsf{T}}$.
3. По теореме Мальцева для любого сюръективного гомоморфизма $\pi : M_{\mathrm{ext}} \to M_{\mathrm{base}}$ с правым обратным сечением фактор-система $M_{\mathrm{ext}} / \ker\pi$ изоморфна $M_{\mathrm{base}}$, и их элементарные теории первого порядка тождественно совпадают:

$$
\forall\,\phi \in \mathrm{Formula}, \qquad
\bigl(\forall\,y \in M_{\mathrm{ext}},\ M_{\mathrm{ext}}, y \models \phi\bigr)
\iff
\bigl(\forall\,m \in M_{\mathrm{base}},\ M_{\mathrm{base}}, m \models \phi\bigr).
$$
