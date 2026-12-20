# Бесфононная кремниевая фотовольтаика: деление синего кванта 441 -> 2 x 882 нм, замок тетрацена 128 и пассивация Паули

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Hypothesis`) · **Домен:** `condensed-matter` · **Сорт:** `M->T` · **Статус:** `draft` · **Порядок в DAG:** `170/189` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [Singlet fission (`Q17100192`)](https://www.wikidata.org/wiki/Q17100192)

## Предпосылки

- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)
- [L1-закон сохранения химической связи и седло переходного состояния |A^‡| = 128](chemical-bond-l1-and-saddle-128.md)
- [Делитель водородной связи N_HB = 63 и три планетарных окна жизни (7 : 2 : 1)](24a-hydrogen-bond-and-life-windows.md)
- [Полупорог плотности Паули P_Pauli(3) = 2048](../definitions/pauli-density-threshold.md)

1.  **Бесфононное деление синего кванта (*Singlet Fission*) над краем кремния:** синий пик $\lambda_{\mathrm{blue}}(3) = \Delta\varphi_{\mathrm{seam}}(3)^2 = 21^2 = 441\text{ нм}$ ([24a](24a-hydrogen-bond-and-life-windows.md "")) удваивается по длине волны в пару триплетов ниже края поглощения кремния $\lambda_{\mathrm{Si}}(3) = d^d\,\Delta\varphi_{\mathrm{disc}}(3) = 27 \cdot 41 = 1107\text{ нм}$ ($E_g \approx 1{,}12\text{ эВ}$) с квадратичным запасом:


$$
\lambda_{\mathrm{triplet}}(3) = \left(\frac{c_0}{c}\right)^2 \lambda_{\mathrm{blue}}(3) = 882\text{ нм} = |\square(3)|\,B_3(3), \qquad
\lambda_{\mathrm{Si}}(3) - \lambda_{\mathrm{triplet}}(3) = 1107 - 882 = 225\text{ нм} = 15^2,
$$


причём перенос шва $\Delta\varphi_{\mathrm{seam}} = 21 < 41$ идёт в подпороговом коридоре без излучения фононов ($\hat{n}_E(21) = 0$, [11c](11c-a8-heisenberg-deadband-41.md "")).


2.  **Кислородно-тетраценовый замок седла $Q_\square = 128$:** прямое нанесение тетрацена ($Z(\mathrm{C_{18}H_{12}}) = 120 = 128 - 8$) на голый кремний сдвигает щель на $|O_2(3)|^2 = 144\text{ мэВ}$ и гасит триплеты, тогда как монослойный кислородный мостик замыкает седло переходного состояния ([седло 128](chemical-bond-l1-and-saddle-128.md "")):


$$
Z(\mathrm{C_{18}H_{12}}) + Z(\mathrm{O}) = 120 + 8 = 128 = Q_\square(3) \quad\Longrightarrow\quad \bigl(\mathcal{C}_3(128),\, \mathcal{S}_3(128)\bigr) = (0,\, +128).
$$


3.  **Барьер пассивации Паули и окно Френеля:** квадрат заряда тетраэдра пассивации пересекает [полупорог плотности Паули](../definitions/pauli-density-threshold.md "") $P_{\mathrm{Pauli}}(3) = 2048$, а согласованное окно Френеля даёт пропускание $288/289$:


$$
Z(\mathrm{AlO_4})^2 = 45^2 = 2025 < P_{\mathrm{Pauli}}(3) = 2048 < 2116 = 46^2 = Z(\mathrm{SiO_4})^2 = Z([\mathrm{AlO_4H}])^2, \qquad
T_{\mathrm{Fresnel}}(3) = \frac{8 \cdot 4 \cdot 9}{(9 + 8)^2} = \frac{288}{289} \approx 99{,}65\%.
$$


## Открытый шаг (причина статуса `draft`)

Соотношения $27 \cdot 41 = 1107$ и $21^2 = 441$ записаны напрямую в размерных единицах СИ (нанометрах), а условия $Z(\mathrm{C_{18}H_{12}}) + Z(\mathrm{O}) = 128$ и $Z(\mathrm{SiO_4})^2 = 2116 > 2048$ опираются на суммы атомных номеров формульных единиц: требуется вывести ширину непрямой щели кремния $E_g(\mathrm{Si})$ и триплетный уровень тетрацена в безразмерных ридберговских единицах $\mathrm{BE}_{\mathrm{H}}$ (через масштаб $2\pi a_0 \alpha_{\mathrm{fs}}^{-1} \approx 45{,}563\text{ нм}$) и получить матричный элемент безызлучательного переноса через силоксановый мостик из решёточного оператора связи.

## Доказательство (`Machine`): [Формальная верификация кремниевой фотовольтаики Singlet Fission и пассивации Паули в Lean 4](../proofs/singlet-fission-silicon-photovoltaics-128-lock-lean4.md)

*Lean 4:* [`lean/MtCarrier/HardwarePhotovoltaics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HardwarePhotovoltaics.lean) · `laplace_demon_impossibility_and_geometric_maxwell_demon_operator`

## Доказательство (`Text`): [Вывод условий бесфононного согласования тетрацен–оксид–кремний и окна Френеля 288/289](../proofs/singlet-fission-silicon-photovoltaics-128-lock-text.md)

*Источник:* [`docs/ru/books/book2-laboratory/ch02.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book2-laboratory/ch02.md)

1.  Для шва $\Delta\varphi_{\mathrm{seam}}(3) = \lfloor 256/12 \rfloor = 21$ квадрат равен $441$, удвоение даёт $882 = 6 \cdot 147 = 18 \cdot 49$, а край зоны кремния $3^3 \cdot 41 = 1107$ оставляет запас $1107 - 882 = 225 = (3 \cdot 5)^2 > 0$. Так как $21 < 41$, квантовое число потерь равно $\hat{n}_E(21) = \lfloor 21/41 \rfloor = 0$.
2.  Заряд тетрацена $\mathrm{C_{18}H_{12}}$ равен $18 \cdot 6 + 12 = 120$ (для пентацена $\mathrm{C_{22}H_{14}}$ — $22 \cdot 6 + 14 = 146 = B_3(3) - 1$, что проваливает энергетический порог кремния); добавление атома кислорода $Z(\mathrm{O}) = 8$ даёт $120 + 8 = 128 = Q_\square(3)$, где связывающая задержка $\mathcal{C}_3(128) = 0$ и ток инжекции максимален $\mathcal{S}_3(128) = +128$.
3.  Для непассивированного $\mathrm{AlO_4}$ имеем $(13+32)^2 = 2025 < 2048$ (утечка рекомбинации), тогда как для $\mathrm{SiO_4}$ и водородно-пассивированного $[\mathrm{AlO_4H}]$ заряд равен $46$ и $46^2 = 2116 > 2048$ (включение репульсивного зеркала Паули). Для окна Френеля $(9 + 8)^2 = 17^2 = 289$ и $8 \cdot 4 \cdot 9 = 288 = 289 - 1$ (`book2-laboratory/ch02.md` и `HardwarePhotovoltaics.lean`).

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
