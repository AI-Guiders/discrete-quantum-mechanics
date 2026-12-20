# Водородно-стекинговый порог устойчивости динуклеотидного стебля и линейное разделение октетов Румера

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `genetics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `168/171` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [психостимулятор (`Q211036`)](https://www.wikidata.org/wiki/Q211036)

## Предпосылки

- [Двухбитный регистр основания и октеты Румера на Z_4 / Z_16](../definitions/z4-base-register-and-rumer-octets.md)
- [L1-закон сохранения химической связи и седло переходного состояния |A^‡| = 128](chemical-bond-l1-and-saddle-128.md)
- [Селективность Хюккеля и Вудворда–Хоффмана на кольце Z_512](woodward-hoffmann-huckel-selectivity.md)
- [Префиксные перестройки Крафта–Макмиллана для переменного шага чтения кодона (2, 3, 4, 5) на Z_4^* и критерий Октета I Румера](kraft-mcmillan-variable-step-codon-surgery.md)

На каноническом двухбитном регистре основания $b = 2\,b_{\mathrm{ring}} + b_{\mathrm{keto}} \in \mathbb{Z}_4$ ([регистр $\mathbb{Z}_4 / \mathbb{Z}_{16}$](../definitions/z4-base-register-and-rumer-octets.md), где комплементарная пара $(b, b \oplus 2)$ образует $n_{\mathrm{HB}}(b) = 2 + b_{\mathrm{keto}} \in \{2, 3\}$ водородные связи) выполняются три точных пороговых закона:

1.  **Закон сохранения водородных связей стебля относительно инволюции Румера:** число водородных связей двухбуквенного стебля $s = (b_1, b_2) \in \mathbb{Z}_{16}$ равно $H_{\mathrm{stem}}(s) = 4 + b_{1,\mathrm{keto}} + b_{2,\mathrm{keto}} \in \{4, 5, 6\}$ и на каждой паре Румера $(s, \mathcal{R}(s))$ удовлетворяет тождеству:

$$
H_{\mathrm{stem}}(s) + H_{\mathrm{stem}}\bigl(\mathcal{R}(s)\bigr) \equiv 10 \qquad (\forall\,s \in \mathbb{Z}_{16}).
$$

2.  **Точный линейный порог разделения Октета I и Октета II (правило «два из трёх» Лагерквиста–Лемана):** определим индекс дуплексно-стекинговой устойчивости стебля $J(b_1, b_2) := b_{1,\mathrm{keto}} + b_{2,\mathrm{keto}} + (1 - b_{2,\mathrm{ring}}) \in \{0, 1, 2, 3\}$ (сумма числа трёхсвязных пар $G\text{--}C$ в стебле и признака пиримидина во 2-й позиции кодона, комплементарного пурину 35 антикодоновой петли). Тогда $J(s) + J(\mathcal{R}(s)) \equiv 3 = d$, и на всех $16$ стеблях выполняется точная эквивалентность:

$$
s \in \text{Октет I Румера} \quad\Longleftrightarrow\quad J(s) \ge 2 \quad\Longleftrightarrow\quad H_{\mathrm{stem}}(s) - b_{2,\mathrm{ring}} \ge 5.
$$

Все $4$ максимально связанных стебля ($H_{\mathrm{stem}} = 6$: `CC, CG, GC, GG`) лежат в Октете I (допуская беспотерьное дублетное чтение $\Delta L = 2$ по [критерию Крафта–Макмиллана](kraft-mcmillan-variable-step-codon-surgery.md)), тогда как все $4$ минимально связанных скользких стебля ($H_{\mathrm{stem}} = 4$: `UU, UA, AU, AA`) лежат в Октете II ($J \le 1$) и не удерживают рамку двухбуквенным спариванием.

3.  **Седловой порог срыва фазового замка на $\mathbb{Z}_{512}$:** в алгебре связи ([седло $Q_\square = 128$](chemical-bond-l1-and-saddle-128.md), [порог $3 \cdot 41 < 128 < 4 \cdot 41$](woodward-hoffmann-huckel-selectivity.md)) трёхквантовый сдвиг $3\Delta\varphi_{\mathrm{disc}} = 123 < 128$ остаётся в связывающей яме ($\mathcal{C}_3(123) = +5 > 0$), а добавление четвёртого порогового кванта при задержке на барьере ($4\Delta\varphi_{\mathrm{disc}} = 164 > 128$, $\mathcal{C}_3(164) = -36 < 0$) перебрасывает узел через седло $Q_\square = 128$ в режим проскальзывания.

## Доказательство (`Text`): [Вывод инвариантов H_stem(s) + H_stem(R(s)) = 10, J(s) + J(R(s)) = 3 и линейного порога J(s) >= 2 для Октета I](../proofs/codon-stem-hbond-stability-and-rumer-threshold-text.md)

*Источник:* [`docs/ru/making-of/vol6-biology/ch02.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol6-biology/ch02.md)

1.  Поскольку $\mathcal{R}(b) = b \oplus 3$ инвертирует оба бита $b_{\mathrm{ring}} \mapsto 1 - b_{\mathrm{ring}}$ и $b_{\mathrm{keto}} \mapsto 1 - b_{\mathrm{keto}}$, для любого стебля $s = (b_1, b_2) \in \mathbb{Z}_{16}$ имеем:

$$
H_{\mathrm{stem}}(s) + H_{\mathrm{stem}}(\mathcal{R}(s)) = (4 + b_{1,\mathrm{keto}} + b_{2,\mathrm{keto}}) + (4 + 1 - b_{1,\mathrm{keto}} + 1 - b_{2,\mathrm{keto}}) \equiv 10,
$$

$$
J(s) + J(\mathcal{R}(s)) = \bigl(b_{1,\mathrm{keto}} + b_{2,\mathrm{keto}} + 1 - b_{2,\mathrm{ring}}\bigr) + \bigl(1 - b_{1,\mathrm{keto}} + 1 - b_{2,\mathrm{keto}} + b_{2,\mathrm{ring}}\bigr) \equiv 3.
$$

2.  Так как сумма $J(s) + J(\mathcal{R}(s)) = 3$ нечётна, условие $J(s) \ge 2$ выбирает ровно по одному представителю из каждой из $8$ пар Румера. Прямая таблица по $s \in \{0,\dots,15\}$ даёт $J = 3$ на `CC, GC`, $J = 2$ на `UC, CU, CG, AC, GU, GG` (все $8$ стеблей Октета I), $J = 1$ на `UU, UG, CA, AU, AG, GA` и $J = 0$ на `UA, AA` (все $8$ стеблей Октета II).
3.  Неравенства $3 \cdot 41 = 123 < 128$ ($\mathcal{C}_3(123) = 128 - 123 = +5 > 0$) и $4 \cdot 41 = 164 > 128$ ($\mathcal{C}_3(164) = 128 - 164 = -36 < 0$) следуют из определения кусочно-линейного ротатора на $\mathbb{Z}_{512}$.

## Следствия

- [Операторное замыкание 21 смыслового класса кода Румера на второй сфере S_2(3) = 42](rumer-21-classes-second-shell-catalan-equivalence.md)
- [Динамика сдвига шага чтения кодона (2, 4, 5 оснований) на автомате](../next-steps/dynamic-codon-step-length.md)
- [Коридор точки ветвления лариатного сплайсинга между сферами S_1(3) = 12 и S_2(3) = 42](../predictions/splicing-branch-window-12-42.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
