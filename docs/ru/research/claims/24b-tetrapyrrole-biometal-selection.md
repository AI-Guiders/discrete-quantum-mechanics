# Автономный отбор шести биометаллов в тетрапиррольной клетке N_4

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Hypothesis`) · **Домен:** `biology` · **Сорт:** `M->T` · **Статус:** `draft` · **Порядок в DAG:** `132/183` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)
- [Ядерные магические оболочки на кубооктаэдрическом носителе](nuclear-magic-numbers.md)

## Утверждение

Координационные клетки азота $N_4$ ($Z(N_4) = 4\cdot 7 = 28$, первая высокая магическая оболочка) и $N_6$ ($Z(N_6) = 6\cdot 7 = 42 = S_2(3)$) при поиске по таблице Менделеева $[0, K_P)$ однозначно отбирают по условию замыкания оболочек носителя шесть фундаментальных биометаллов:


1.  $\mathrm{Mg}$ ($Z = 12$) в хлорофилле $\mathrm{MgN_4}$: $28 + 12 = 40 = \Delta\varphi_{\mathrm{disc}} - \mu_{\mathrm{vac}}$;
2.  $\mathrm{Co}$ ($Z = 27 = 3^3$) в кобаламине $B_{12}$: $28 + 27 = 55 = B_2(3) = 1 + S_1 + S_2$;
3.  $\mathrm{Ni}$ ($Z = 28$) в коферменте $F_{430}$: $28 + 28 = 56 = 2\,Z(\mathrm{Ni})$;
4.  $\mathrm{Fe}$ ($Z = 26$) в оксигемоглобине $\mathrm{FeN_4O_2}$ ($28 + 26 + 16 = 70 = K_P + |\square|$) и кластерах $\mathrm{FeS}$ ($26 + 16 = 42 = S_2(3)$);
5.  $\mathrm{Zn}$ ($Z = 30$) в цинковых пальцах $\mathrm{ZnS_2N_2}$ ($30 + 32 + 14 = 76 = K_P + |O_2(3)|$).


*Открытый шаг:* проверена зарядовая арифметика комплексных ячеек, но не выведен механизм термодинамического/каталитического отбора этих ионов из динамики $g$ и $D(x)$.

## Доказательство (`Machine`): [Формальная верификация отбора шести биометаллов в Lean 4](../proofs/24b-tetrapyrrole-biometal-selection-lean4.md)

*Lean 4:* [`lean/MtCarrier/PlanetogenesisAllometry.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PlanetogenesisAllometry.lean) · `generative_biometal_discovery_and_multi_regime_allometry_operator`

## Доказательство (`Text`): [Вывод однозначного отбора шести биометаллов в клетках N_4 и Cys_2His_2](../proofs/24b-tetrapyrrole-biometal-selection-text.md)

*Источник:* [`book/sources/chapters/course/06-stage6-biology.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/course/06-stage6-biology.tex)

Тетрапиррольное кольцо из четырёх атомов азота имеет суммарный заряд $Z(N_4) = 4 \cdot 7 = 28$, а две молекулы диоксигена $O_2$ в гемоглобине дают $2 \cdot 8 = 16$. Для каждого биологического комплекса уравнение замыкания целевой оболочки однозначно определяет заряд металла $Z \in [0, 64)$:


1.  хлорофилл (порог $\Delta\varphi_{\mathrm{disc}} - 1 = 40$, [11c](../claims/11c-a8-heisenberg-deadband-41.md "")): $Z = 40 - 28 = 12$ ($\mathrm{Mg}$);
2.  витамин $B_{12}$ (двухсферный шар $B_2 = 1 + 12 + 42 = 55$): $Z = 55 - 28 = 27 = 3^3$ ($\mathrm{Co}$);
3.  кофермент $F_{430}$ (удвоенная оболочка $2 \cdot 28 = 56$): $Z = 56 - 28 = 28$ ($\mathrm{Ni}$);
4.  оксигемоглобин ($K_P + |\square| = 70$) и кластер $\mathrm{FeS}$ ($S_2 = 42$): $Z = 70 - 28 - 16 = 26$ и $Z = 42 - 16 = 26$ ($\mathrm{Fe}$);
5.  цинковый палец $\mathrm{ZnS_2N_2}$ ($K_P + |O_2(3)| = 76$, $Z(S_2N_2) = 32 + 14 = 46$): $Z = 76 - 46 = 30$ ($\mathrm{Zn}$).

## Следствия

- [Аллометрическая лестница (k - 1)/k для режимов метаболизма](24d-allometry-scaling-ladder.md)
- [2026-12-20: Химия оболочек 10k^2 + 2, седло 128, биометаллы и окна жизни](../diary/2026-12-20-11-chemistry-saddle-128-and-life-windows.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
