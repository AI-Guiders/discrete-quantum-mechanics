---
type: Operator
title: "Оператор макроизмерения B_N (прибор разрешения N >= 1)"
description: "Линейная трансляционно-инвариантная свёртка B_N[F](x) по 2N-шаговым путям на O_2(3), моделирующая физический макроприбор с конечным пространственно-временным окном N >= 1."
status: stable
tags: [operator, measurement, instrument, resolution, maltsev-model, dqm]
domain: model-theory
sort: M->T
osn_kind: Operator
signature: "F(Lambda_FCC) -> T"
depends_on:
  - definitions/two-sorted-maltsev-model.md
  - definitions/cuboctahedron-o2-3.md
lean_ref: "lean/MtCarrier/Spec.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T18:10:00Z"
---

# Оператор макроизмерения $\mathcal{B}_N$ (разрешение $N \ge 1$)

**Оператор измерения (макроприбор) $\mathcal{B}_N$** с целым параметром разрешения $N \ge 1$ — линейный трансляционно-инвариантный оператор усреднения на решётке Браве $\Lambda_{\mathrm{FCC}}$, отображающий микрополе $F$ сорта $\mathcal{M}$ в наблюдаемые показания сорта $\mathcal{T}$ ([определение](../definitions/two-sorted-maltsev-model.md)):

$$
\mathcal{B}_N[F]\,(x) = \sum_{y \in \Lambda_{\mathrm{FCC}}} W_N(x - y)\, F(y),
$$

где рациональное ядро $W_N(z)$ равно доле $2N$-шаговых блужданий на координационной оболочке $O_2(3)$, суммирующихся в вектор $z$:

$$
W_N(z) = 12^{-2N}\, \#\Bigl\{\, \gamma \in O_2(3)^{2N} \;\Big|\; \sum_{j=1}^{2N} \gamma_j = z \,\Bigr\}, \qquad \sum_{z \in \Lambda_{\mathrm{FCC}}} W_N(z) = 1.
$$

## Физический смысл параметра $N$

1. $N \ge 1$ задаёт конечную пространственную и временную апертуру измерительного прибора (число элементарных ячеек/тактов в окне усреднения).
2. При любом конечном $N \ge 1$ веса $12^{2N} W_N(z) \in \mathbb{Z}_{\ge 0}$ остаются строго целыми, а сама операция $\mathcal{B}_N$ реализует $\pi_{\mathcal{M}\to\mathcal{T}}$ без обращения к $\mathbb{R}$.
