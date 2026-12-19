---
type: Definition
title: "Вихрь (сорт M)"
description: "Локализованный топологический дефект на плакетах ГЦК-решётки с n_f != 0, образующий замкнутую вихревую нить (кольцо) без концов."
status: stable
tags: [definition, vortex, topological-defect, sort-m, dqm]
domain: electrodynamics
sort: M
osn_kind: Definition
entity: "entities/vortex.md"
depends_on:
  - definitions/winding-number-m.md
  - definitions/holonomy-m.md
  - claims/12a-a10-flux-quantization.md
lean_ref: "lean/MtCarrier/HolonomyMaxwell.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T19:15:00Z"
---

# Вихрь (сорт $\mathcal{M}$)

**Вихрь в сорте $\mathcal{M}$** — локализованный топологический дефект фазового поля на элементарной грани-плакете $f$, где переброс хотя бы одного частного ветви $k_e = \pm 1$ даёт ненулевое [число намотки](winding-number-m.md) $n_f \in \mathbb{Z} \setminus \{0\}$ и ненулевую [плакетную голономию](holonomy-m.md) $B_f = 512\,n_f$.

В силу дискретного закона Гаусса $\sum_{f \in \partial\mathrm{cube}} n_f \equiv 0$ ([12a](../claims/12a-a10-flux-quantization.md)) вихревые плакеты в $\Lambda_{\mathrm{FCC}}$ не могут обрываться внутри ячейки и выстраиваются в замкнутые вихревые нити (кольца), стабилизированные потолком плотности $\rho_q \le 4096$ и каузальным пределом скорости.

Проекция в сорт макроприбора: [Вихрь (сорт $\mathcal{T}$)](vortex-t.md).
