---
type: Claim
title: "Топологические фазы морфогенеза, шестислойная кортикальная колонка (42, 147, 41) и обратный компилятор фенотипа"
description: "В совместимой активной среде кавитация замкнутого узла и замки (sigma_axis, sigma_Ig) порождают альвеолярный пузырёк (chi_2D = 2), сосудистую трубку (chi_2D = 0) и 6-слойную кортикальную колонку с V = S_2(3) = 42 нейронами, E = B_3(3) = 147 синапсами и chi_2D = 41, а компилятор фенотипа точно восстанавливает геном во всех трёх окнах среды."
status: stable
tags: [claim, theorem, biology, morphogenesis, cortical-column, euler-characteristic, inverse-compiler, dqm]
domain: biology
sort: M
osn_kind: Theorem
wikidata: "Q2495836"
formula_id: "g06-019"
depends_on:
  - claims/07b-cuboctahedron-spheres-and-surface.md
  - claims/11c-a8-heisenberg-deadband-41.md
  - claims/chromatin-nucleosome-ball-147.md
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:08:00Z"
---

1. **Три морфогенетических класса ткани:** при открытых затворах растворителя и метаболизма ($|\Phi_{\mathrm{env}}| \ge 41$) граничная кавитация полностью запертого узла (`envFreeSurfaceGateOp(3, 12) = 0`) и пара протеомных замков $(\sigma_{\mathrm{axis}}, \sigma_{\mathrm{Ig}}) \in \{0, 1\}^2$ переводят делящуюся зиготу в одну из трёх топологий с поверхностной эйлеровой характеристикой $\chi_{2\mathrm{D}} = V - E + F_{2\mathrm{D}}$:
   - $(0, 0)$ — полый альвеолярный пузырёк на первой сфере $S_1(3)$: $(V, E, F_{2\mathrm{D}}) = (12, 24, 14)$, $\chi_{2\mathrm{D}} = (c_0/c)^2 = 2$;
   - $(1, 0)$ — полая гексагональная сосудистая/нейральная трубка из $R \ge 1$ колец: $(V, E, F_{2\mathrm{D}}) = (6R,\; 16R - 10,\; 10(R - 1))$, $\chi_{2\mathrm{D}} \equiv 0$ для любого $R$;
   - $(1, 1)$ — ламинарная кортикальная колонка неокортекса из $|\square(3)| = 6$ слоёв по $7$ нейронов: $V = S_2(3) = 42$ ($41$ митотическое деление от одной клетки радиальной глии), $E = B_3(3) = 147$ синаптических контактов, $F_{2\mathrm{D}} = 146$ и

$$
\chi_{\mathrm{col}}(3) = E - V - K_P(3) = 147 - 42 - 64 = 41 = \Delta\varphi_{\mathrm{disc}}(3), \qquad
\chi_{2\mathrm{D}}(\mathrm{Col}_6) = 42 - 147 + 146 = 41.
$$

2. **Аналитический правый обратный компилятор фенотипа:** оператор `compilePhenotypeInEnvOp` по целевому инварианту $\chi_{\mathrm{target}} \in \{2, 0, 41\}$ и окну среды $m_{\mathrm{env}} \in \{-1, 0, +1\}$ аналитически восстанавливает замки $(\sigma_{\mathrm{axis}}, \sigma_{\mathrm{Ig}})$ так, что выращенный комплекс точно воспроизводит $\chi_{2\mathrm{D}} = \chi_{\mathrm{target}}$ (и $(V, E) = (42, 147)$ при $\chi_{\mathrm{target}} = 41$).
