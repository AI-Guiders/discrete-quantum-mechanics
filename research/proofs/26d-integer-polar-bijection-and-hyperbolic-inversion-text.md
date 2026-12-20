---
type: Proof
title: "Доказательство целочисленной биекции и обращения гиперболических функций"
description: "Сокращение радиуса M в L^1-норме и полиномиальная факторизация числителя invHyp_Q."
status: stable
tags: [proof, text-proof, polar-bijection, hyperbolic, book5]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/26d-integer-polar-bijection-and-hyperbolic-inversion.md"
file: "books/book5-mathematics/ru/ch02.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

В первом квадранте $X = M(Q - \varphi)$ и $Y = M\varphi$, откуда $QY / (|X| + |Y|) = QM\varphi / (MQ) = \varphi$. Для гиперболической тройки раскрытие квадратов даёт $(\mathcal{C}_Q^2 + \mathcal{S}_Q^2)^2 - (2\mathcal{C}_Q\mathcal{S}_Q)^2 = (\mathcal{C}_Q^2 - \mathcal{S}_Q^2)^2 = D_{\mathrm{hyp}}^2$, а числитель обратного оператора факторизуется:

$$
\mathcal{Ch}_Q(\varphi) + \mathcal{Sh}_Q(\varphi) - D_{\mathrm{hyp}}(\varphi) \equiv 2\,\mathcal{S}_Q(\varphi)\,\bigl(\mathcal{C}_Q(\varphi) + \mathcal{S}_Q(\varphi)\bigr) = 2\varphi Q,
$$

что после деления на $2Q$ даёт точное значение фазового угла $\varphi$.
