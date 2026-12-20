---
type: Claim
title: "Квант водородной связи, гидролиз АТФ и фазовые переходы воды"
description: "Делитель N_HB(3) = 63 фиксирует энергию водородной связи E_HB = BE_H / 63 ≈ 0.2160 эВ (20.84 кДж/моль), квант гидролиза АТФ 2 E_HB ≈ 41.7 кДж/моль, энтальпии испарения и плавления воды (2 и 2/7 от E_HB) и безразмерные точки фазовых переходов воды (1/9, 4/27, 8/31)."
status: stable
tags: [claim, theorem, biology, water, hydrogen-bond, atp, thermodynamics, dqm]
domain: biology
sort: M->T
osn_kind: Theorem
wikidata: "Q80863"
formula_id: "g06-002"
depends_on:
  - claims/24a-hydrogen-bond-and-life-windows.md
  - claims/covalent-radii-periods-1-to-3.md
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:00:00Z"
---

Из делителя водородной связи $N_{\mathrm{HB}}(3) = K_P(3) - \mu_{\mathrm{vac}}(3) = 63$ ([три окна жизни](24a-hydrogen-bond-and-life-windows.md)) и ридберговской энергии связи водорода $\mathrm{BE}_{\mathrm{H}} \approx 13{,}6057\text{ эВ}$ без подгоночных параметров следуют:

1. **Энергия водородной связи и метаболический квант АТФ:**

$$
E_{\mathrm{HB}} = \frac{D_0(\mathrm{H_2})}{S_2(3)/2} = \frac{\mathrm{BE}_{\mathrm{H}}}{N_{\mathrm{HB}}(3)} \approx 0{,}2160\text{ эВ} \approx 20{,}84\text{ кДж/моль}, \qquad
\Delta G_{\mathrm{ATP}} = 2\,E_{\mathrm{HB}} \approx 0{,}432\text{ эВ} \approx 41{,}67\text{ кДж/моль}.
$$

2. **Энтальпии парообразования и плавления и точки фазовых переходов $\mathrm{H_2O}$:**

$$
\Delta H_{\mathrm{vap}}(\mathrm{H_2O}) = 2\,N_A E_{\mathrm{HB}} \approx 41{,}67\text{ кДж/моль}, \qquad
\Delta H_{\mathrm{fus}}(\mathrm{H_2O}) = \frac{2}{7}\,N_A E_{\mathrm{HB}} \approx 5{,}954\text{ кДж/моль},
$$

$$
\frac{k_{\mathrm{B}}T_{\mathrm{melt}}}{E_{\mathrm{HB}}} = \frac{1}{\mathrm{mod\_bits}(3)} = \frac{1}{9}, \qquad
\frac{k_{\mathrm{B}}T_{\mathrm{boil}}}{E_{\mathrm{HB}}} = \frac{d_{\mathrm{in}}(\square)}{d^3} = \frac{4}{27}, \qquad
\frac{k_{\mathrm{B}}T_{\mathrm{crit}}}{E_{\mathrm{HB}}} = \frac{|\triangle(3)|}{d_{\mathrm{in}}(\square)\,|\triangle(3)| - 1} = \frac{8}{31}.
$$
