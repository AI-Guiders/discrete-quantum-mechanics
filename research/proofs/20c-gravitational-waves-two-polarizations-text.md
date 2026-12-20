---
type: Proof
title: "Текстовое доказательство двух поляризаций гравитационных волн"
description: "Подсчёт 6 компонент симметричного h_ij, исключение 3 продольных мод по сохранению импульса и 1 скалярного следа по несжимаемости A_3 и жёсткости K_P с явным базисом (+, x)."
status: stable
tags: [proof, text-proof, gravity, gravitational-waves, dqm]
domain: gravity
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/20c-gravitational-waves-two-polarizations.md"
file: "book/sources/chapters/06-si-sm.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T07:35:00Z"
---

1. **Число степеней свободы симметричного тензора $h_{ij}$:** в размерности $d = 3$ пространственный симметричный тензор деформации $h_{ij} = h_{ji}$ имеет $\frac{d(d + 1)}{2} = 6$ независимых компонент, что совпадает с числом квадратных граней $|\square| = 6$ кубооктаэдра $O_2(3)$. Для плоской волны $h_{ij}(x, t) = \operatorname{Re}\bigl(A_{ij}\,e^{i(\mathbf{k}\cdot\mathbf{x} - \omega t)}\bigr)$ выберем ось $z$ вдоль волнового вектора $\mathbf{k} = (0, 0, k)$.
2. **Исключение $d = 3$ продольных мод (сохранение импульса):** в линейной бездиссипативной динамике сорта $\mathcal{T}$ без внешних источников закон сохранения импульса $\partial_j \pi_{ij} = 0$ накладывает $d = 3$ независимых условия поперечности $k_j A_{ij} = 0$:

    $$
    A_{13} = A_{31} = 0, \qquad A_{23} = A_{32} = 0, \qquad A_{33} = 0.
    $$

3. **Исключение следа $\operatorname{Tr}(h^{\mathrm{wave}}) = 0$:** по лемме [20](../claims/20-incompressible-traceless-wave-lemma.md) при унитарном сохранении нормы ($A_3$) и потолке жёсткости $K_P$ ($A_7$) след безмассовой волны равен нулю:

    $$
    \operatorname{Tr}(A) = A_{11} + A_{22} + A_{33} = 0 \quad\stackrel{A_{33}=0}{\Longrightarrow}\quad A_{22} = -A_{11}.
    $$

4. **Две независимые моды ($+, \times$):** из $|\square| = 6$ компонент после наложения $3 + 1 = 4$ независимых линейных связей остаётся $N_{\mathrm{GW}} = 6 - 3 - 1 = 2$ физические степени свободы $(A_{11}, A_{12})$, образующие ортогональный базис поперечных мод с нулевым следом ($+, \times$):

    $$
    e^+ = \begin{pmatrix} 1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & 0 \end{pmatrix}, \qquad
    e^\times = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}.
    $$
