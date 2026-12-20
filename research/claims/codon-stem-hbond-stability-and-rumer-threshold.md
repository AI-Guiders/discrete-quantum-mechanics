---
type: Claim
title: Водородно-стекинговый порог устойчивости динуклеотидного стебля и линейное разделение октетов Румера
description: "Число водородных связей Уотсона–Крика динуклеотидного стебля H_stem(s) = 4 + b_{1,keto} + b_{2,keto} в {4, 5, 6} удовлетворяет закону сохранения Румера H_stem(s) + H_stem(R(s)) = 10, а линейный индекс устойчивости J(b_1, b_2) = (H_stem - 4) + (1 - b_{2,ring}) в {0, 1, 2, 3} с J(s) + J(R(s)) = 3 без единого исключения отделяет Октет I (J >= 2, удержание дублета dL = 2) от скользких стеблей Октета II (J <= 1)."
tags:
  - claim
  - theorem
  - genetics
  - rumer-octet
  - watson-crick
  - hydrogen-bond-count
  - frameshift
  - lagerkvist
  - dqm
status: stable
domain: genetics
sort: M
osn_kind: Theorem
wikidata: Q211036
depends_on:
  - definitions/z4-base-register-and-rumer-octets.md
  - claims/chemical-bond-l1-and-saddle-128.md
  - claims/woodward-hoffmann-huckel-selectivity.md
  - claims/kraft-mcmillan-variable-step-codon-surgery.md
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T19:55:00Z"
---

На каноническом двухбитном регистре основания $b = 2\,b_{\mathrm{ring}} + b_{\mathrm{keto}} \in \mathbb{Z}_4$ ([регистр $\mathbb{Z}_4 / \mathbb{Z}_{16}$](../definitions/z4-base-register-and-rumer-octets.md), где комплементарная пара $(b, b \oplus 2)$ образует $n_{\mathrm{HB}}(b) = 2 + b_{\mathrm{keto}} \in \{2, 3\}$ водородные связи) выполняются три точных пороговых закона:

1. **Закон сохранения водородных связей стебля относительно инволюции Румера:** число водородных связей двухбуквенного стебля $s = (b_1, b_2) \in \mathbb{Z}_{16}$ равно $H_{\mathrm{stem}}(s) = 4 + b_{1,\mathrm{keto}} + b_{2,\mathrm{keto}} \in \{4, 5, 6\}$ и на каждой паре Румера $(s, \mathcal{R}(s))$ удовлетворяет тождеству:

$$
H_{\mathrm{stem}}(s) + H_{\mathrm{stem}}\bigl(\mathcal{R}(s)\bigr) \equiv 10 \qquad (\forall\,s \in \mathbb{Z}_{16}).
$$

2. **Точный линейный порог разделения Октета I и Октета II (правило «два из трёх» Лагерквиста–Лемана):** определим индекс дуплексно-стекинговой устойчивости стебля $J(b_1, b_2) := b_{1,\mathrm{keto}} + b_{2,\mathrm{keto}} + (1 - b_{2,\mathrm{ring}}) \in \{0, 1, 2, 3\}$ (сумма числа трёхсвязных пар $G\text{--}C$ в стебле и признака пиримидина во 2-й позиции кодона, комплементарного пурину 35 антикодоновой петли). Тогда $J(s) + J(\mathcal{R}(s)) \equiv 3 = d$, и на всех $16$ стеблях выполняется точная эквивалентность:

$$
s \in \text{Октет I Румера} \quad\Longleftrightarrow\quad J(s) \ge 2 \quad\Longleftrightarrow\quad H_{\mathrm{stem}}(s) - b_{2,\mathrm{ring}} \ge 5.
$$

Все $4$ максимально связанных стебля ($H_{\mathrm{stem}} = 6$: `CC, CG, GC, GG`) лежат в Октете I (допуская беспотерьное дублетное чтение $\Delta L = 2$ по [критерию Крафта–Макмиллана](kraft-mcmillan-variable-step-codon-surgery.md)), тогда как все $4$ минимально связанных скользких стебля ($H_{\mathrm{stem}} = 4$: `UU, UA, AU, AA`) лежат в Октете II ($J \le 1$) и не удерживают рамку двухбуквенным спариванием.

3. **Седловой порог срыва фазового замка на $\mathbb{Z}_{512}$:** в алгебре связи ([седло $Q_\square = 128$](chemical-bond-l1-and-saddle-128.md), [порог $3 \cdot 41 < 128 < 4 \cdot 41$](woodward-hoffmann-huckel-selectivity.md)) трёхквантовый сдвиг $3\Delta\varphi_{\mathrm{disc}} = 123 < 128$ остаётся в связывающей яме ($\mathcal{C}_3(123) = +5 > 0$), а добавление четвёртого порогового кванта при задержке на барьере ($4\Delta\varphi_{\mathrm{disc}} = 164 > 128$, $\mathcal{C}_3(164) = -36 < 0$) перебрасывает узел через седло $Q_\square = 128$ в режим проскальзывания.
