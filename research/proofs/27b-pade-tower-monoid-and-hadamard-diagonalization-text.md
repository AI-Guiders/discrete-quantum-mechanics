---
type: Proof
title: "Доказательство моноида башни Паде и диагонализации в базисе Адамара"
description: "Ассоциативность матричного умножения в M_2(Z) и собственные уравнения T_r e_+ = r e_+, T_r e_- = (2-r) e_-."
status: stable
tags: [proof, text-proof, pade-tower, hadamard, book5]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/27b-pade-tower-monoid-and-hadamard-diagonalization.md"
file: "books/book5-mathematics/ru/ch03.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Гомоморфизм $T_{\mathcal{R}_1 \mathbin{+\!+} \mathcal{R}_2} = T_{\mathcal{R}_2}\,T_{\mathcal{R}_1}$ следует из ассоциативности умножения матриц в $M_2(\mathbb{Z})$. Непосредственная проверка даёт:

$$
T_r \begin{pmatrix} 1 \\ 1 \end{pmatrix} = \begin{pmatrix} r \\ r \end{pmatrix} = r\,\mathbf{e}_+, \qquad
T_r \begin{pmatrix} 1 \\ -1 \end{pmatrix} = \begin{pmatrix} 2 - r \\ r - 2 \end{pmatrix} = (2 - r)\,\mathbf{e}_-.
$$

Поскольку все $T_r$ симметричны и диагонализуются в одном и том же ортогональном базисе $\{\mathbf{e}_+, \mathbf{e}_-\}$, они попарно коммутируют, а проекции $\mathbf{e}_\pm^{\mathsf{T}} T_{\mathcal{R}} (U, V)^{\mathsf{T}}$ умножают $(U \pm V)$ на произведения собственных чисел $\Pi_\pm(\mathcal{R})$.
