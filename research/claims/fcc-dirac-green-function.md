---
type: Claim
title: "Дискретная функция Грина и самосопряжённость графового оператора Дирака на ГЦК"
description: "Дискретная гармоническая функция Грина на координационных сферах ГЦК конечна в центре (G_FCC(0) = 3 + G_FCC(1) < ∞), откуда следует самосопряжённость графового оператора Дирака при всех Z."
status: stable
tags: [claim, theorem, chemistry, dirac-operator, fcc, green-function, dqm]
domain: chemistry
sort: M
osn_kind: Theorem
depends_on:
  - definitions/cuboctahedron-o2-3.md
  - definitions/fcc-lattice.md
  - claims/15b-fine-structure-alpha-q-sqrt2.md
  - operators/fcc-graph-dirac-operator.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T22:00:00Z"
---

На координационных сферах $S_k$ ГЦК-решётки ($N_{\mathrm{shell}}(0) = 1$, $N_{\mathrm{shell}}(k) = 10k^2 + 2$ при $k \ge 1$) с числом межсферных рёбер $E(k-1 \leftrightarrow k) = 12(3k^2 - 3k + 1)$:

$$
G_{\mathrm{FCC}}(k) = \sum_{m=k+1}^{\infty} \frac{3}{3m^2 - 3m + 1}, \qquad G_{\mathrm{FCC}}(0) = 3 + G_{\mathrm{FCC}}(1) < \infty,
$$

и двухкомпонентный графовый оператор Дирака $\mathcal{H}_{\mathrm{Dirac}}^{\mathrm{FCC}}(Z)$ самосопряжён со строго вещественным спектром при всех $Z \in \mathbb{N}$.
