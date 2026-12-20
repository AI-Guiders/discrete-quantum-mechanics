---
type: Proof
title: "Доказательство параметризации Вейерштрасса и матричного обращения полей"
description: "Вывод тождества Брахмагупты на ротаторе, строгой положительности 2R_T и формулы обращения L_z adj(L_z) = det(L_z) I_n."
status: stable
tags: [proof, text-proof, weierstrass, division-free, book5]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/26b-weierstrass-circle-and-division-free-fields.md"
file: "books/book5-mathematics/ru/ch02.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Раскрытие квадратов даёт тождество Брахмагупты:

$$
(\mathcal{C}_Q^2 - \mathcal{S}_Q^2)^2 + (2\mathcal{C}_Q\mathcal{S}_Q)^2 = \mathcal{C}_Q^4 + 2\mathcal{C}_Q^2\mathcal{S}_Q^2 + \mathcal{S}_Q^4 = (\mathcal{C}_Q^2 + \mathcal{S}_Q^2)^2 = R_T^2.
$$

Из $|\mathcal{C}_Q| + |\mathcal{S}_Q| = Q \ge 1$ следует $\max(|\mathcal{C}_Q + \mathcal{S}_Q|, |\mathcal{C}_Q - \mathcal{S}_Q|) = Q$, откуда $2R_T \ge Q^2 \ge 1$. Для регулярного матричного представления $L_{a+b\sqrt{m}} = \begin{pmatrix} a & m b \\ b & a \end{pmatrix}$ тождество $L_z \operatorname{adj}(L_z) = \det(L_z) I_n$ даёт обращение без деления:

$$
\operatorname{gaussFieldInv}(X, Y, R) = (R X,\, -R Y,\, X^2 + Y^2), \qquad
\operatorname{quadFieldInv}_m(a, b, D) = (D a,\, -D b,\, a^2 - m b^2).
$$
