---
type: Definition
title: "Постоянная тонкой структуры α_fs (сорт M)"
description: "Безразмерный коэффициент передачи первичного кванта силы F_prim между двумя единичными топологическими вихрями (n_1 = n_2 = 1) через однотактовый кубооктаэдр и 8-битную иерархию фазового регистра."
status: stable
tags: [definition, fine-structure-constant, alpha, sort-m, dqm]
domain: electrodynamics
sort: M
osn_kind: Definition
entity: "entities/fine-structure-constant.md"
depends_on:
  - definitions/cuboctahedron-o2-3.md
  - definitions/vortex-m.md
  - claims/04a-z512-phase-ring.md
lean_ref: "lean/MtCarrier/ContinuumPhysics.lean"
book_ref: "book/sources/chapters/07-alpha.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T20:00:00Z"
---

# Постоянная тонкой структуры $\alpha_{\mathrm{fs}}$ (сорт $\mathcal{M}$)

**Постоянная тонкой структуры в сорте $\mathcal{M}$** — безразмерная доля первичного кванта силы $F_{\mathrm{prim}} = \mathcal{A}_0 / (\Delta x\,\Delta t)$, передаваемая между двумя единичными топологическими [вихрями](vortex-m.md) ($n_1 = n_2 = 1$) через однотактовый кубооктаэдр $O_2(3)$ и восьмибитную иерархию фазового регистра $\mathbb{Z}_{512}$.

Величина $\alpha_{\mathrm{fs}} \in \mathbb{Q}(\sqrt{2})$ определяется исключительно геометрическими и комбинаторными инвариантами решётки $O_2(3) \times \mathbb{Z}_{512}$ ($\kappa = R_{\mathrm{in}}/R_{\mathrm{out}} = 1/\sqrt{2}$, $z = 12$, $\mathrm{mod\_bits} = 9$) без привлечения размерных эталонов СИ.
