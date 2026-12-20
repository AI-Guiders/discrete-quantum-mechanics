---
type: Proof
title: "Доказательство конструктивного построения R/C и теоремы Мальцева"
description: "Мультипликативность определителя в M_2(Z), линейное обращение Вейерштрасса и существование правого сечения."
status: stable
tags: [proof, text-proof, stern-brocot, malcev, book5]
domain: model-theory
sort: M
osn_kind: Proof
kind: Text
proves: "claims/29c-constructive-reals-stern-brocot-and-malcev.md"
file: "books/book5-mathematics/ru/ch05.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Для медианты $(p_M, q_M) = (p_L + p_R, q_L + q_R)$ прямое вычисление даёт $\Delta(p_L, q_L, p_M, q_M) = (p_L + p_R)q_L - p_L(q_L + q_R) = p_R q_L - p_L q_R = \Delta(p_L, q_L, p_R, q_R)$, а преобразование матрицей $A \in M_2(\mathbb{Z})$ даёт $\det(A B) = (\det A)(\det B)$. Линейное обращение Вейерштрасса следует из $C + S = Q$ и $X = (C^2 - S^2)/(C^2 + S^2)$ (в однородных координатах $Q^2 \pm X_T/R_T$). Эквивалентность элементарных теорий первого порядка следует из существования правого обратного сечения для сюръекции $\pi : M_{\mathrm{ext}} \to M_{\mathrm{base}}$.
