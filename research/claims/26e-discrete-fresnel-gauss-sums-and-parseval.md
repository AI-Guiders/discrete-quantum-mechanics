---
type: Claim
title: "26e. Квадратичные суммы Гаусса на Z_4Q, равенство Парсеваля и интегралы Френеля"
description: "На кольце N_ring(b) = 8b^2 выживающая нечётная оболочка отображается в биссектрису K_P(b) = b^2, давая символьное равенство Парсеваля и предельное значение интеграла Френеля sqrt(pi/8)."
status: stable
tags: [claim, theorem, gauss-sum, fresnel, parseval, book5]
domain: foundations
sort: M
osn_kind: Theorem
depends_on:
  - claims/26a-constant-wronskian-and-newton-leibniz.md
  - claims/26c-quotient-derivative-tower.md
  - claims/26f-simpson-cubature-on-o2d.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Для фазового кольца масштаба $b \in \mathbb{N}_+$ с параметрами $N_{\mathrm{ring}}(b) = 8b^2$, $Q(b) = 2b^2$, $\Phi_{\mathrm{half}}(b) = 4b^2$ и биссектрисой $K_P(b) = b^2$:

1. Квадрат любого элемента выживающей нечётной оболочки $\varphi(b, k) = b(2k + 1)$ попадает в точку биссектрисы $K_P(b)$ по модулю $N_{\mathrm{ring}}(b)$, давая $\mathcal{C}_{\mathrm{Fresnel}}(b) = \mathcal{S}_{\mathrm{Fresnel}}(b) = 4b^3$ и символьное равенство Парсеваля:

$$
\|\mathbf{I}_{\mathrm{Fresnel}}(b)\|_2^2 = \mathcal{C}_{\mathrm{Fresnel}}(b)^2 + \mathcal{S}_{\mathrm{Fresnel}}(b)^2 \equiv N_{\mathrm{ring}}(b)\,Q(b)^2 = 32 b^6.
$$

2. При спрямлении многоугольника с шагом $\Delta t = \sqrt{2\pi / N_{\mathrm{ring}}(b)}$ период кольца сокращается тождественно при любом $b$:

$$
\left(\frac{\mathcal{C}_{\mathrm{Fresnel}}(b)}{4\,Q(b)}\,\Delta t\right)^2 \equiv \frac{\pi}{8}
\quad\Longrightarrow\quad
\int_0^\infty \cos(x^2)\,\mathrm{d}x = \int_0^\infty \sin(x^2)\,\mathrm{d}x = \sqrt{\frac{\pi}{8}} = \frac{1}{2}\sqrt{\frac{\pi}{2}}.
$$
