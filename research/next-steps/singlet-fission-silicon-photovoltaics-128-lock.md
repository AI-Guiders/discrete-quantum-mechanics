---
type: Claim
title: "Бесфононная кремниевая фотовольтаика: деление синего кванта 441 -> 2 x 882 нм, замок тетрацена 128 и пассивация Паули"
description: "Деление синего кванта 21^2 = 441 нм в пару триплетов 882 = 6 * 147 нм ниже края кремния 27 * 41 = 1107 нм (запас 225 = 15^2 нм) согласуется с кремнием через кислородный замок седла Z(C18H12) + Z(O) = 120 + 8 = 128 = Q_square(3), барьер пассивации Z(SiO4)^2 = 2116 > 2048 > 2025 = Z(AlO4)^2 и антиотражающее окно Френеля 288/289 = 99.65%."
tags:
  - claim
  - hypothesis
  - condensed-matter
  - photovoltaics
  - silicon
  - singlet-fission
  - tetracene
  - passivation
  - dqm
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:32:00Z"
status: draft
domain: condensed-matter
sort: "M->T"
osn_kind: Hypothesis
wikidata: Q17100192
formula_id: g10-001
depends_on:
  - claims/11c-a8-heisenberg-deadband-41.md
  - claims/chemical-bond-l1-and-saddle-128.md
  - next-steps/24a-hydrogen-bond-and-life-windows.md
  - definitions/pauli-density-threshold.md
language: ru-RU
---

1. **Бесфононное деление синего кванта (*Singlet Fission*) над краем кремния:** синий пик $\lambda_{\mathrm{blue}}(3) = \Delta\varphi_{\mathrm{seam}}(3)^2 = 21^2 = 441\text{ нм}$ ([24a](24a-hydrogen-bond-and-life-windows.md)) удваивается по длине волны в пару триплетов ниже края поглощения кремния $\lambda_{\mathrm{Si}}(3) = d^d\,\Delta\varphi_{\mathrm{disc}}(3) = 27 \cdot 41 = 1107\text{ нм}$ ($E_g \approx 1{,}12\text{ эВ}$) с квадратичным запасом:

$$
\lambda_{\mathrm{triplet}}(3) = \left(\frac{c_0}{c}\right)^2 \lambda_{\mathrm{blue}}(3) = 882\text{ нм} = |\square(3)|\,B_3(3), \qquad
\lambda_{\mathrm{Si}}(3) - \lambda_{\mathrm{triplet}}(3) = 1107 - 882 = 225\text{ нм} = 15^2,
$$

причём перенос шва $\Delta\varphi_{\mathrm{seam}} = 21 < 41$ идёт в подпороговом коридоре без излучения фононов ($\hat{n}_E(21) = 0$, [11c](../claims/11c-a8-heisenberg-deadband-41.md)).

2. **Кислородно-тетраценовый замок седла $Q_\square = 128$:** прямое нанесение тетрацена ($Z(\mathrm{C_{18}H_{12}}) = 120 = 128 - 8$) на голый кремний сдвигает щель на $|O_2(3)|^2 = 144\text{ мэВ}$ и гасит триплеты, тогда как монослойный кислородный мостик замыкает седло переходного состояния ([седло 128](../claims/chemical-bond-l1-and-saddle-128.md)):

$$
Z(\mathrm{C_{18}H_{12}}) + Z(\mathrm{O}) = 120 + 8 = 128 = Q_\square(3) \quad\Longrightarrow\quad \bigl(\mathcal{C}_3(128),\, \mathcal{S}_3(128)\bigr) = (0,\, +128).
$$

3. **Барьер пассивации Паули и окно Френеля:** квадрат заряда тетраэдра пассивации пересекает [полупорог плотности Паули](../definitions/pauli-density-threshold.md) $P_{\mathrm{Pauli}}(3) = 2048$, а согласованное окно Френеля даёт пропускание $288/289$:

$$
Z(\mathrm{AlO_4})^2 = 45^2 = 2025 < P_{\mathrm{Pauli}}(3) = 2048 < 2116 = 46^2 = Z(\mathrm{SiO_4})^2 = Z([\mathrm{AlO_4H}])^2, \qquad
T_{\mathrm{Fresnel}}(3) = \frac{8 \cdot 4 \cdot 9}{(9 + 8)^2} = \frac{288}{289} \approx 99{,}65\%.
$$

## Открытый шаг (причина статуса `draft`)

Соотношения $27 \cdot 41 = 1107$ и $21^2 = 441$ записаны напрямую в размерных единицах СИ (нанометрах), а условия $Z(\mathrm{C_{18}H_{12}}) + Z(\mathrm{O}) = 128$ и $Z(\mathrm{SiO_4})^2 = 2116 > 2048$ опираются на суммы атомных номеров формульных единиц: требуется вывести ширину непрямой щели кремния $E_g(\mathrm{Si})$ и триплетный уровень тетрацена в безразмерных ридберговских единицах $\mathrm{BE}_{\mathrm{H}}$ (через масштаб $2\pi a_0 \alpha_{\mathrm{fs}}^{-1} \approx 45{,}563\text{ нм}$) и получить матричный элемент безызлучательного переноса через силоксановый мостик из решёточного оператора связи.
