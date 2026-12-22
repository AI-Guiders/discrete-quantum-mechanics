---
type: Claim
title: "Шаг кольца mod 512: факты CL-1 – CL-8"
description: "По модулю N_ring = 512 шаг эволюции обратим, поворот на половину кольца меняет знак спинора, энергия и импульс кратны кванту, а числа 41 и 13 порождают кольцо."
status: stable
tags: [claim, proposition, ring-step, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proposition
language: ru-RU
depends_on:
  - claims/09b-a3-unitarity.md
  - claims/11c-a8-heisenberg-deadband-41.md
  - claims/16a-floor0-energy-ladder-ne.md
file: "book/sources/chapters/03-evolution.tex"
generated:
  by: opencode/mimo-v2.6-flash-free
  at: "2026-12-22T08:45:00Z"
---

# Шаг кольца mod 512: факты CL-1 – CL-8

## Утверждение

По модулю $N_{\mathrm{ring}} = 512$ шаг эволюции:

1. обратим ([обратимость $A_3$](09b-a3-unitarity.md)) — формулировка обратного шага CL-1–CL-2;
2. поворот фазы на половину кольца ($\Phi \mapsto \Phi + 256$) меняет знак спинора;
3. энергия и импульс кратны кванту: $E \in E_0 \cdot \mathbb{Z}$, импульс — по модулю обратной решётки ([лестница $n_E$](16a-floor0-energy-ladder-ne.md));
4. числа $41$ и $13$ порождают кольцо: полный однотактовый бюджет $533 = 13 \cdot 41$ ([порог 41](11c-a8-heisenberg-deadband-41.md)) замыкается на кольце $\mathbb{Z}_{512}$.

В книге доказательство раскладывает утверждение на восемь пунктов CL-1 – CL-8 (схема второго порядка, шаг кольца $2\pi/N_{\mathrm{ring}}$, кратность кванту, порождение кольца).
