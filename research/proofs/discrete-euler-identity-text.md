---
type: Proof
title: "Вывод дискретной экспоненты и тождества Эйлера на S_{L^1}(Q)"
description: "Проверка сдвигов phi + Q и phi + 2Q на кусочно-линейном ротаторе L^1-окружности."
status: stable
tags: [proof, text-proof, math, euler-identity, rotator, book5]
domain: math
sort: M
osn_kind: Proof
kind: Text
proves: "claims/discrete-euler-identity.md"
file: "lean/MtCarrier/RotatorQuadratureCarrier.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T01:32:00Z"
---

Из определения дискретного ротатора ([определение](../definitions/polar-rotator-zq.md)) $S_Q(\varphi) = C_Q(\varphi - Q)$ и антипериодичности $C_Q(\varphi + 2Q) = -C_Q(\varphi)$:
1. $C_Q(\varphi + Q) = -S_Q(\varphi)$ и $S_Q(\varphi + Q) = C_Q(\varphi)$, что совпадает с действием матрицы четвертьоборота $J = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ ($J^2 = -I$, [поле Q(i)](../claims/26b-weierstrass-circle-and-division-free-fields.md));
2. $e_Q(\varphi + 2Q) = \bigl(C_Q(\varphi + 2Q), S_Q(\varphi + 2Q)\bigr) = \bigl(-C_Q(\varphi), -S_Q(\varphi)\bigr) = -e_Q(\varphi)$, откуда $e_Q(\varphi + 2Q) + e_Q(\varphi) = (0, 0)$, а при $\varphi = 0$ имеем $e_Q(2Q) + (Q, 0) = (0, 0)$.
