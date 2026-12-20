---
type: Claim
title: "21d. Дискретная теорема Нётер на решётке O_2(3) x Z_512"
description: "Каждой симметрии локального закона g на O_2(3) x Z_512 (U(1), временные сдвиги, трансляции FCC, SO(3)-изотропия, целые ветви) соответствует собственный закон сохранения."
status: stable
tags: [claim, theorem, noether, symmetry, conservation-laws, dqm]
domain: foundations
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/09b-a3-unitarity.md
  - claims/11d-a14-u1-cpt-symmetry.md
  - claims/12a-a10-flux-quantization.md
  - claims/21a-conservation-of-energy.md
  - claims/21b-conservation-of-momentum.md
  - claims/21c-conservation-of-angular-momentum.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T11:00:00Z"
---

# 21d. Дискретная теорема Нётер на решётке $O_2(3) \times \mathbb{Z}_{512}$

## Утверждение

На дискретном носителе $O_2(3) \times \mathbb{Z}_{512}$ каждой симметрии обратимого локального закона эволюции $g$ однозначно отвечает сохраняющаяся величина (заряд или ток):

1. глобальная $\mathrm{U}(1)$-инвариантность фазы ([11d](11d-a14-u1-cpt-symmetry.md)) $\implies$ сохранение локальной нормы ([09b](09b-a3-unitarity.md)) и электрического заряда $Q = \sum |z|^2$;
2. однородность шага времени $\Delta t$ $\implies$ сохранение квантованной энергии $E \in E_0\cdot\mathbb{Z}$ ([21a](21a-conservation-of-energy.md));
3. трансляционная инвариантность ГЦК-решётки $\Lambda_{\mathrm{FCC}}$ $\implies$ сохранение квазиимпульса $\mathbf{p}$ по модулю обратной решётки ([21b](21b-conservation-of-momentum.md));
4. $\mathrm{SO}(3)$-изотропия второго момента оболочки $O_2(3)$ $\implies$ сохранение момента импульса $\mathbf{J}$ ([21c](21c-conservation-of-angular-momentum.md));
5. целочисленность скачка ветви $k_e \in \mathbb{Z}$ на фазовом кольце $\mathbb{Z}_{512}$ $\implies$ сохранение топологического заряда $n_f \in \mathbb{Z}$ ([12a](12a-a10-flux-quantization.md)).
