---
type: Claim
title: Ко-трансляционная укладка белка за линейное время O(L) и геометрия вторичных структур Полинга–Кори
description: "На решётке O_2(3) выбор одного из 3 тетраэдрических пазов K_4 на каждом шаге трансляции укладывает полипептид длины L за T_fold(L) <= 3L = O(L) без парадокса Левинталя, а параметры alpha-спирали (3.6 ост./виток, шаг 1.497 A, виток 5.388 A, мембранный стержень 26.94 A) и beta-листа (3.492 A) выражаются через r_cov(H)."
tags:
  - claim
  - hypothesis
  - biology
  - protein-folding
  - levinthal
  - pauling-corey
  - alpha-helix
  - beta-sheet
  - dqm
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:06:00Z"
status: draft
domain: biology
sort: "M->T"
osn_kind: Hypothesis
wikidata: Q847556
formula_id: g06-015
depends_on:
  - claims/17a-c13-clique-atlas-k4-k5.md
  - claims/fcc-four-channels-and-selection-rules.md
  - claims/covalent-radii-periods-1-to-3.md
language: ru-RU
---

1. **Линейная сложность ко-трансляционной укладки:** при пошаговом выходе цепи длины $L$ из рибосомного туннеля каждый $\mathrm{C}_\alpha$-узел на решётке $O_2(3)$ выбирает один из $3$ дискретных пазов тетраэдра $K_4$ ([кликовый атлас $\mathcal{C}_{13}$](../claims/17a-c13-clique-atlas-k4-k5.md)), максимизирующий число замкнутых водородных квантов в локальной $12$-лучевой окрестности, поэтому время укладки линейно:

$$
T_{\mathrm{fold}}(L) \le 3L = O(L).
$$

2. **Безпараметрические размеры вторичных структур Полинга–Кори:** через $r_{\mathrm{cov}}(\mathrm{H}) = \kappa\,a_0 \approx 0{,}37418\text{ \AA}$ ([ковалентные радиусы](../claims/covalent-radii-periods-1-to-3.md)) и ранги каналов $O_2(3)$ ([четыре канала](../claims/fcc-four-channels-and-selection-rules.md)) число остатков на виток $\alpha$-спирали ($13$-атомное кольцо $N_\varphi$), осевой шаг $h_\alpha$, шаг витка $P_\alpha$, толщина $18$-остаточного трансмембранного стержня $L_{\mathrm{TM}}$ и шаг $\beta$-листа $h_\beta$ равны:

$$
n_\alpha = \frac{|O_2(3)| + |\square(3)|}{d_{\mathrm{out}}(E)} = \frac{18}{5} = 3{,}6, \qquad
h_\alpha = d_{\mathrm{in}}(\square)\,\kappa a_0 = 4\,\kappa a_0 \approx 1{,}497\text{ \AA},
$$

$$
P_\alpha = n_\alpha\,h_\alpha = \frac{72}{5}\,\kappa a_0 \approx 5{,}388\text{ \AA}, \qquad
L_{\mathrm{TM}} = 18\,h_\alpha = 72\,\kappa a_0 \approx 26{,}94\text{ \AA}, \qquad
h_\beta = \left(\mathrm{mod\_bits}(3) + \frac{1}{d}\right)\kappa a_0 = \frac{28}{3}\,\kappa a_0 \approx 3{,}492\text{ \AA}.
$$

## Открытый шаг (причина статуса `draft`)

Линейная оценка $O(L)$ по $3$ дискретным слотам $K_4$ строга на решёточном графе, однако рациональные множители $18/5$, $4$ и $28/3$ перед $r_{\mathrm{cov}}(\mathrm{H})$ для $\alpha$-спирали и $\beta$-листа требуют прямого вывода из минимизации билинейной энергии связи по углам Рамачандрана пептидного звена $\mathrm{C_\alpha\text{--}C\text{--}N}$.
