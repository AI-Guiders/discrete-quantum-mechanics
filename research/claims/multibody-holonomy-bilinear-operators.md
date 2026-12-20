---
type: Claim
title: "Билинейные операторы многочастичного окружения и инвариантность масштаба"
description: "Продольная и поперечная голономии произвольного молекулярного окружения строго линейны по потоку, а при масштабировании этажа множитель K^2 сокращается в уравнении ворот."
status: stable
tags: [claim, theorem, chemistry, holonomy, multibody, scale-invariance, dqm]
domain: chemistry
sort: M
osn_kind: Theorem
depends_on:
  - claims/chemical-bond-l1-and-saddle-128.md
  - claims/scale-invariance-action-and-cuboctahedron.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T22:00:00Z"
---

Для центрального узла с амплитудой $\mu_x$ в произвольном многочастичном окружении $\mathrm{env} = [(\mu_e, d\varphi_e)]_{e=1}^m$ на кольце $\mathbb{Z}/512\mathbb{Z}$ с масштабом этажа $K$ и полом $\varepsilon(3) = K_P Q_\square = 8192$ билинейные операторы:

$$
\zeta_{\mathrm{real}}(\mu_x, \mathrm{env}) = \mu_x \sum_{e \in \mathrm{env}} \mu_e\,C(d\varphi_e), \qquad
\zeta_{\mathrm{imag}}(\mu_x, \mathrm{env}) = \mu_x \sum_{e \in \mathrm{env}} \mu_e\,S(d\varphi_e),
$$

$$
z_{\mathrm{drive}} = \zeta_{\mathrm{imag}} + s\bigl(Q_\square \mu_x \Sigma\mu - \zeta_{\mathrm{real}}\bigr), \qquad
D^{(K)} = \max\bigl(\zeta_{\mathrm{real}} + Q_\square \mu_x^2 + K^2 \varepsilon(3),\; K^2 \varepsilon(3)\bigr)
$$

строго линейны по суперпозиции окружений $\alpha\,\mathrm{env}_1 \mathbin{++} \beta\,\mathrm{env}_2$, а при масштабировании $(\mu_x, \Sigma\mu) \mapsto (K\mu_x, K\Sigma\mu)$ множитель $K^2$ тождественно сокращается:

$$
z_{\mathrm{drive}}^{(K)} \cdot D^{(1)} \equiv z_{\mathrm{drive}}^{(1)} \cdot D^{(K)}.
$$
