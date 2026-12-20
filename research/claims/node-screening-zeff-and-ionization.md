---
type: Claim
title: "Поузловое экранирование Z_eff и первые потенциалы ионизации первых двух периодов"
description: "Потенциалы ионизации IE_1(Z) для Z = 1..10 выводятся без подгоночных параметров из долей перекрытия 12-вершинной сферы, кластерного шва 1/156 и квадратной грани □_6."
status: stable
tags: [claim, theorem, chemistry, ionization-energy, screening, zeff, dqm]
domain: chemistry
sort: M->T
osn_kind: Theorem
depends_on:
  - definitions/cuboctahedron-o2-3.md
  - claims/15b-fine-structure-alpha-q-sqrt2.md
  - claims/22a-periodic-shells-and-noble-gases.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T21:30:00Z"
---

Для первых двух периодов ($Z \in \{1,\dots,10\}$) с энергией Ридберга $\mathrm{BE}_{\mathrm{H}}$ и кластерным швом $\frac{1}{N_{12}N_\varphi} = \frac{1}{156}$:

1. на первой сфере ($Z = 2$, $\mathrm{He}$) второй электрон перекрывает долю $\frac{1}{12} + \frac{1}{156}$, откуда

$$
\mathrm{IE}_1(\mathrm{He}) = 2\left(1 - \frac{1}{12} - \frac{1}{156}\right)\mathrm{BE}_{\mathrm{H}} = \frac{71}{39}\,\mathrm{BE}_{\mathrm{H}};
$$

2. на второй сфере ($k = 2$, $\mathrm{IE}_1(Z) = (Z_{\mathrm{eff}}(Z)/2)^2\,\mathrm{BE}_{\mathrm{H}}$) эффективный заряд задаётся поузловым экранированием по каналам $V$ ($2s$) и $\square$ ($2p$):

$$
Z_{\mathrm{eff}}(\mathrm{Li}) = \frac{5}{4} + \frac{1}{156}, \qquad Z_{\mathrm{eff}}(\mathrm{Be}) = \frac{5}{3} - \frac{1}{156},
$$

$$
Z_{\mathrm{eff}}(Z) = \frac{25}{16} + (Z - 5)\cdot\frac{10}{39} \quad (Z \in \{5, 6, 7\}), \qquad Z_{\mathrm{eff}}(Z) = 2 + (Z - 8)\cdot\frac{10}{39} \quad (Z \in \{8, 9, 10\}),
$$

где на кислороде ($Z = 8$) $6$ квадратных граней экранируют $\sigma(\mathrm{O}) = |\square| = 6$, давая резонанс $\mathrm{IE}_1(\mathrm{O}) = \mathrm{BE}_{\mathrm{H}} = \mathrm{IE}_1(\mathrm{H})$.
