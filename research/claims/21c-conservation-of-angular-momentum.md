---
type: Claim
title: Закон сохранения момента импульса
description: "Изотропия второго момента O_2(3) и спинорный регистр SU(2) сохраняют квантованный момент L_z в L_0 * Z на микроуровне и полный момент J в макропределе T."
tags:
  - claim
  - theorem
  - conservation-law
  - angular-momentum
  - isotropy
  - dqm
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T11:00:00Z"
status: stable
domain: quantum-dynamics
sort: "M->T"
osn_kind: Theorem
depends_on:
  - claims/07-cuboctahedron-laplacian-isotropy.md
  - claims/12d-a12-macro-isotropy.md
  - claims/16a-floor0-energy-ladder-ne.md
  - claims/21b-conservation-of-momentum.md
language: ru-RU
---

# Закон сохранения момента импульса

## Утверждение

Из $O_h$-симметрии оболочки $O_2(3)$, $\mathrm{SO}(3)$-изотропии её второго момента ([07](07-cuboctahedron-laplacian-isotropy.md), [12d](12d-a12-macro-isotropy.md)) и наличия внутреннего спинорного регистра $\mathrm{SU}(2)$ ([16a](16a-floor0-energy-ladder-ne.md)) следует сохранение полного момента импульса $\mathbf{J} = \mathbf{L} + \mathbf{S}$:

1. в сорте $\mathcal{M}$ проекция дискретного момента квантуется на естественном масштабе $L_0$:

    $$
    L_z \in L_0\cdot\mathbb{Z} \quad (\text{с полуцелым вкладом } S_z = \pm\tfrac{1}{2}\hbar\text{ на }\mathrm{SU}(2)\text{-регистре});
    $$

2. в макропределе сорта $\mathcal{T}$ для замкнутой системы симметрия тензора напряжений ($\sigma_{ij} = \sigma_{ji}$) обеспечивает точное сохранение полного момента импульса:

    $$
    \frac{\mathrm{d}}{\mathrm{d}t}\int_V \bigl(\mathbf{r} \times \mathbf{\pi} + \mathbf{s}\bigr)\,\mathrm{d}^3 x = \mathbf{0}.
    $$
