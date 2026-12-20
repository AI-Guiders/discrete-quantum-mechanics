---
type: Claim
title: Геометрия двойной спирали B-ДНК и обратимость штрихкода большой бороздки
description: "Размеры двойной спирали B-ДНК выражаются целыми кратными ковалентного радиуса водорода r_cov(H) = kappa a_0 (шаг 9 -> 3.368 A, 10 п.н./виток, C1'-C1' 29 -> 10.851 A, диаметр 54 -> 20.21 A), а белковый чтец четырёхслотового штрихкода большой бороздки точно обратим со страховкой рамки считывания."
tags:
  - claim
  - hypothesis
  - genetics
  - b-dna
  - major-groove
  - zinc-finger
  - reverse-translation
  - dqm
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:02:00Z"
status: draft
domain: genetics
sort: "M->T"
osn_kind: Hypothesis
wikidata: Q10859466
formula_id: g06-009
depends_on:
  - claims/07b-cuboctahedron-spheres-and-surface.md
  - claims/covalent-radii-periods-1-to-3.md
  - definitions/z4-base-register-and-rumer-octets.md
  - claims/z4-groove-barcode-bijection-and-frame-protection.md
language: ru-RU
---

1. **Геометрия двойной спирали B-ДНК:** через ковалентный радиус водорода $r_{\mathrm{cov}}(\mathrm{H}) = \kappa\,a_0 \approx 0{,}37418\text{ \AA}$ ([ковалентные радиусы](../claims/covalent-radii-periods-1-to-3.md)) и сферы $O_2(3)$ ([07b](../claims/07b-cuboctahedron-spheres-and-surface.md)) вертикальный шаг стекинга, число пар на виток, гликозидный поперечник и диаметр спирали равны:

$$
h_{\mathrm{stack}} = \mathrm{mod\_bits}(3)\,\kappa a_0 = 9\,\kappa a_0 \approx 3{,}368\text{ \AA}, \qquad
n_{\mathrm{turn}} = |O_2(3)| - 2 = 10\text{ п.н./виток},
$$

$$
R(\mathrm{C1'\text{--}C1'}) = \bigl(1 + d_{\mathrm{in}}(\square)\,d_{\mathrm{out}}(V)\bigr)\kappa a_0 = 29\,\kappa a_0 \approx 10{,}851\text{ \AA}, \qquad
D_{\mathrm{DNA}} = \bigl(S_2(3) + |O_2(3)|\bigr)\kappa a_0 = 54\,\kappa a_0 \approx 20{,}21\text{ \AA}.
$$

2. **Штрихкод большой бороздки и обратимый чтец со страховкой рамки:** на тыльном торце пар Уотсона–Крика выставлен четырёхслотовый штрихкод $\mathrm{A\text{--}T} \to [-,+,-,M]$, $\mathrm{T\text{--}A} \to [M,-,+,-]$, $\mathrm{G\text{--}C} \to [-,-,+,0]$, $\mathrm{C\text{--}G} \to [0,+,-,-]$; безветвевой синтез белкового чтеца ($\mathrm{T}\mapsto\mathrm{Ala}$, $\mathrm{C}\mapsto\mathrm{Glu}$, $\mathrm{A}\mapsto\mathrm{Gln}$, $\mathrm{G}\mapsto\mathrm{Arg}$) удовлетворяет $\mathrm{read} \circ \mathrm{synth} = \mathrm{id}_{\mathbb{Z}_4}$, а упаковка третьей позиции трёхсвязевым основанием ($b_3 \equiv 1 \pmod 2$, $\mathrm{C}/\mathrm{G}$) исключает внефазовые старт-кодоны на всех стыках.

## Открытый шаг (причина статуса `draft`)

Обратимость кодирования в $\mathbb{Z}_4$ и защита рамки считывания доказаны формально, однако геометрические множители $9, 29, 54$ перед $r_{\mathrm{cov}}(\mathrm{H})$ пока заданы комбинаторно: требуется вывести их из векторной суммы ковалентных радиусов $\mathrm{C, N, O, P}$ и равновесных углов дезоксирибозофосфатного остова на решётке $O_2(3)$.
