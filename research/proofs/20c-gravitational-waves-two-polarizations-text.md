---
type: Proof
title: "Текстовое доказательство двух поляризаций гравитационных волн"
description: "Линейная система из 4 независимых уравнений (леммы 20e и 20) на 6-мерном пространстве симметричных амплитуд (лемма 20f) и параметризация в базисе (e^+, e^×)."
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
  at: "2026-12-20T10:35:00Z"
---

Рассмотрим плоскую гравитационную волну с ненулевым волновым вектором вдоль оси $z$, $\mathbf{k} = (0, 0, k)$:

$$
h_{ij}^{\mathrm{wave}}(x, t) = \operatorname{Re}\Bigl(A_{ij}\,e^{i(\mathbf{k}\cdot\mathbf{x} - \omega t)}\Bigr).
$$

По лемме [20f](../claims/20f-symmetric-strain-tensor-dof-lemma.md) матрица амплитуд $A_{ij}$ симметрична ($A_{ij} = A_{ji}$) и образует $6$-мерное пространство с координатами $(A_{13}, A_{23}, A_{33}, A_{22}, A_{11}, A_{12})$ ($6 = |\square|$).

По лемме [20e](../claims/20e-transverse-wave-momentum-lemma.md) на эти координаты накладываются три линейных уравнения поперечности:

$$
A_{13} = 0, \qquad A_{23} = 0, \qquad A_{33} = 0,
$$

а по лемме [20](../claims/20-incompressible-traceless-wave-lemma.md) — условие нулевого следа:

$$
\operatorname{Tr}(A) = A_{11} + A_{22} + A_{33} = 0.
$$

Упорядочив координаты как $(A_{13}, A_{23}, A_{33}, A_{22}, A_{11}, A_{12})$, разложим матрицу коэффициентов однородной системы $M a = 0$ на два блока $M = \begin{pmatrix} T & K \end{pmatrix}$:

$$
T = \begin{pmatrix}
1 & 0 & 0 & 0 \\
0 & 1 & 0 & 0 \\
0 & 0 & 1 & 0 \\
0 & 0 & 1 & 1
\end{pmatrix}, \qquad
K = \begin{pmatrix}
0 & 0 \\
0 & 0 \\
0 & 0 \\
1 & 0
\end{pmatrix}.
$$

Блок $T$ является нижнетреугольной $4\times 4$ матрицей с единицами на главной диагонали, поэтому

$$
\det T = 1 \ne 0.
$$

Следовательно, строки $M$ линейно независимы и $\operatorname{rank} M = 4$.

Решая систему $M a = 0$, получаем:

$$
A_{13} = A_{31} = 0, \qquad A_{23} = A_{32} = 0, \qquad A_{33} = 0, \qquad A_{22} = -A_{11}.
$$

Следовательно, пространство допустимых амплитуд волны имеет размерность

$$
N_{\mathrm{GW}} = |\square| - d - 1 = 6 - 3 - 1 = 2
$$

и параметризуется двумя свободными координатами $(A_{11}, A_{12})$ в [поляризационном базисе ($e^+, e^\times$)](../definitions/gw-polarizations-plus-cross.md):

$$
A = A_{11}\,e^+ + A_{12}\,e^\times.
$$
