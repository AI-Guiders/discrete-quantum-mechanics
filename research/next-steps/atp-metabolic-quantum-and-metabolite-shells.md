---
type: Claim
title: Метаболический квант гидролиза АТФ и оболочечные заряды клеточного метаболизма
description: "Свободная энергия гидролиза АТФ равна удвоенному кванту водородной связи 2 E_HB ≈ 0.432 эВ (41.67 кДж/моль), ароматические циклы бензола и боразина замыкают вторую сферу S_2(3) = 42, а заряды базовых метаболитов совпадают с оболочками кубооктаэдра (H2O/NH3/CH4 = 10, глицин 40, витамин C 92 = S_3(3), глюкоза 96 = 12*8 с балансом фотосинтеза 192 = 96 + 96, пальмитат 144 = 12^2, АТФ 260 = 4*5*13)."
tags:
  - claim
  - hypothesis
  - biology
  - atp
  - metabolism
  - benzene
  - glucose
  - photosynthesis
  - dqm
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:30:00Z"
status: draft
domain: biology
sort: "M->T"
osn_kind: Hypothesis
wikidata: Q80863
formula_id: g06-002
depends_on:
  - next-steps/24a-hydrogen-bond-and-life-windows.md
  - claims/peptide-backbone-diophantine-13.md
  - claims/07b-cuboctahedron-spheres-and-surface.md
language: ru-RU
---

1. **Универсальный метаболический квант АТФ:** при $E_{\mathrm{HB}} = \mathrm{BE}_{\mathrm{H}} / 63 \approx 0{,}2160\text{ эВ}$ ($20{,}84\text{ кДж/моль}$, [24a](24a-hydrogen-bond-and-life-windows.md)) удвоение кванта задаёт свободную энергию гидролиза терминальной фосфатной связи АТФ:

$$
\Delta G_{\mathrm{ATP}} = 2\,E_{\mathrm{HB}} \approx 0{,}432\text{ эВ} \approx 41{,}67\text{ кДж/моль}.
$$

2. **Ароматическое замыкание на второй сфере $S_2(3) = 42$:** тримеризация диофантовых остовов $Z(\mathrm{C})+Z(\mathrm{N}) = Z(\mathrm{B})+Z(\mathrm{O}) = 13 = N_\varphi(3)$ ([пептидный хребет](../claims/peptide-backbone-diophantine-13.md)) в гексагональном сечении $O_2(3)$ замыкает вторую координационную сферу ([07b](../claims/07b-cuboctahedron-spheres-and-surface.md)):

$$
Z(\mathrm{C_6H_6}) = Z(\mathrm{B_3N_3H_6}) = 42 = S_2(3).
$$

3. **Канонические зарядовые оболочки метаболитов:** суммарные ядерные заряды базовых молекул метаболизма совпадают с инвариантами $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$: $Z(\mathrm{H_2O}) = Z(\mathrm{NH_3}) = Z(\mathrm{CH_4}) = 10 = Z(\mathrm{Ne})$, $Z(\mathrm{CO_2}) = 22$, $Z(\mathrm{NaCl}) = 28$, мочевина $32 = K_P/2$, глицин $40 = \Delta\varphi_{\mathrm{disc}} - 1$, аланин $48 = 4 \cdot 12$, аскорбиновая кислота $92 = S_3(3)$, глюкоза $Z(\mathrm{C_6H_{12}O_6}) = 12 \cdot 8 = 96 = \widehat{M}(3) - 1$ ($24$ атома, симметричное деление фотосинтеза $6\,\mathrm{CO_2} + 6\,\mathrm{H_2O} \to 192 = 96 + 96$), пальмитиновая кислота $144 = |O_2(3)|^2$ и АТФ $Z(\mathrm{C_{10}H_{16}N_5O_{13}P_3}) = 4 \cdot 5 \cdot 13 = 260$.

## Открытый шаг (причина статуса `draft`)

Суммы атомных номеров молекул метаболизма являются комбинаторными инвариантами состава и сами по себе не объясняют динамический отбор этих соединений: требуется вывести энергетический выигрыш гидролиза пирофосфатного мостика $\mathrm{P\text{--}O\text{--}P}$ ($2 E_{\mathrm{HB}}$) и селективность сборки указанных молекул непосредственно из минимума билинейного оператора химической связи на $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$.
