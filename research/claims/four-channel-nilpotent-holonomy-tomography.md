---
type: Claim
title: "Четырёхканальная голономная томография сред и обращение 4D-нильпотентного томографа без деления"
description: "Импеданс среды раскладывается без тёмного остатка на барионный фон и чётный дефицит Бома delta K_xy = mu_x mu_y |A_xy| >= 0 (D_dark = 0), а верхнетреугольный 4-канальный оператор каскада (V, E, square, triangle) с N_nil^3 = 0 точно обращается полиномом I_4 - N_nil + N_nil^2."
status: stable
tags: [claim, theorem, lattice-geometry, tomography, nilpotent-inversion, bohm-deficit, refractive-index, dqm]
domain: lattice-geometry
sort: M
osn_kind: Theorem
wikidata: "Q841267"
formula_id: "g10-027"
depends_on:
  - claims/fcc-four-channels-and-selection-rules.md
  - claims/26g-de-rham-cohomology-and-nilpotent-inversion.md
  - claims/no-sterile-dark-matter-particles.md
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:36:00Z"
---

1. **Томографическое разложение импеданса без тёмного остатка:** для любого узла $\mathbf{x}$ с чётным рёберным дефицитом Бома $\delta K_{\mathbf{x}\mathbf{y}} = 128\,\mu_{\mathbf{x}}\mu_{\mathbf{y}} - \mu_{\mathbf{x}}\mu_{\mathbf{y}}\mathcal{C}_3(A_{\mathbf{x}\mathbf{y}}) = \mu_{\mathbf{x}}\mu_{\mathbf{y}}|A_{\mathbf{x}\mathbf{y}}| \ge 0$ знаменатель импеданса раскладывается на барионную массу и фазовый дефицит при тождественно нулевом тёмном остатке ([отсутствие стерильных тёмных частиц](no-sterile-dark-matter-particles.md)):

$$
D(\mathbf{x}) = D_{\mathrm{baryon}}(\mu) - \sum_{\mathbf{y} \in \mathbf{x} + O_2(3)} \mu_{\mathbf{x}}\mu_{\mathbf{y}}|A_{\mathbf{x}\mathbf{y}}|, \qquad D_{\mathrm{dark}}(\mathbf{x}) \equiv 0.
$$

2. **Точное обращение $4$-канального нильпотентного томографа:** на четырёх каналах сфер кубооктаэдра $(V, E, \square, \triangle)$ ([четыре канала](fcc-four-channels-and-selection-rules.md)) верхнетреугольное смешивание $N_{\mathrm{nil}}$ удовлетворяет $N_{\mathrm{nil}}^3 = 0$, поэтому обратный оператор реконструкции $(I_4 + N_{\mathrm{nil}})^{-1} = I_4 - N_{\mathrm{nil}} + N_{\mathrm{nil}}^2$ ([26g](26g-de-rham-cohomology-and-nilpotent-inversion.md)) восстанавливает все четыре канала точно за конечное число целочисленных сложений и сдвигов (`nilpotentTomographInverse24xOp ∘ nilpotentTomographForward2xOp = id`).
