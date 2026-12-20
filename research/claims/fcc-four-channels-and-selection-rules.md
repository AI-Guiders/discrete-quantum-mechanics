---
type: Claim
title: "Четыре канала кубооктаэдра на сферах S_k ГЦК и правила отбора"
description: "Все N_shell(k) = 10k^2 + 2 узлов k-й сферы ГЦК исчерпываются ровно четырьмя каналами (V, E, □, △), образующими верхнетреугольную каскадную матрицу переходов k - 1 -> k с запретом V -> △."
status: stable
tags: [claim, theorem, lattice-geometry, fcc, cuboctahedron, four-channels, selection-rules, dqm]
domain: lattice-geometry
sort: M
osn_kind: Theorem
depends_on:
  - definitions/fcc-lattice.md
  - claims/08a-a1-causality.md
  - operators/four-channel-nilpotent-cascade-operator.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T08:00:00Z"
---

На $k$-й координационной сфере $S_k$ ($k \ge 1$) ГЦК-решётки $\Lambda_{\mathrm{FCC}}$ с графовым расстоянием $k = \max\bigl(a, \frac{a+b+c}{2}\bigr)$:

1. все $N_{\mathrm{shell}}(k) = 10k^2 + 2$ узлов исчерпываются ровно четырьмя классами $(d_{\mathrm{in}}, d_{\mathrm{same}}, d_{\mathrm{out}})$ ($d_{\mathrm{in}} + d_{\mathrm{same}} + d_{\mathrm{out}} = 12$):
   - вершинный $V = (1, 4, 7)$, $n_V(k) = 12$;
   - рёберный $E = (2, 5, 5)$, $n_E(k) = 24(k - 1)$;
   - квадратно-граневой $\square = (4, 4, 4)$, $n_\square(k) = 6(k - 1)^2$;
   - треугольно-граневой $\triangle = (3, 6, 3)$, $n_\triangle(k) = 4(k - 1)(k - 2)$;

2. при переходе $k - 1 \to k$ внешние связи $d_{\mathrm{out}}$ образуют верхнетреугольную каскадную матрицу отбора с запретом прямого однотактового перехода $V \to \triangle$ ($d_{V \to \triangle} = 0$):

$$
V \to 1V + 4E + 2\square, \quad
E \to 2E + 2\square + 1\triangle, \quad
\square \to 4\square, \quad
\triangle \to 3\triangle.
$$
