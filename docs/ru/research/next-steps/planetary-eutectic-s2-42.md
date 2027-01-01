# Эвтектики планетных ядер и глубинных карбонатов на второй сфере

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Hypothesis`) · **Домен:** `cosmology` · **Сорт:** `M->T` · **Статус:** `draft` · **Язык:** `ru-RU`

## Предпосылки

- [Гранецентрированная кубическая решётка Lambda_FCC](../definitions/fcc-lattice.md)

Суммарные атомные заряды эвтектических фаз ядра ($\mathrm{FeS}, \mathrm{NiSi}$) и глубинного мантийного карбоната ($\mathrm{MgCO}_3$) совпадают с числом узлов второй координационной сферы ГЦК-решётки:

$$
Z(\mathrm{FeS}) = Z(\mathrm{NiSi}) = Z(\mathrm{MgCO}_3) = N_{\mathrm{shell}}(2) = 42.
$$

*Открытый шаг:* проверена только зарядовая арифметика; динамический вывод устойчивости этих фаз из $g$ и $D(x)$ отсутствует.

## Доказательство (`Machine`): [Формальная верификация эвтектик на второй сфере в Lean 4](../proofs/planetary-eutectic-s2-42-lean4.md)

*Lean 4:* [`lean/MtCarrier/PlanetogenesisAllometry.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PlanetogenesisAllometry.lean) · `planetogenesis_all_planetary_cores_and_mantle_invariants_operator`

## Доказательство (`Text`): [Вывод эвтектик планетных ядер на второй сфере S_2(3) = 42](../proofs/planetary-eutectic-s2-42-text.md)

*Lean 4:* [`lean/MtCarrier/PlanetogenesisAllometry.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PlanetogenesisAllometry.lean)

1.  **Ёмкость второй координационной сферы ГЦК:** по формуле $S_k(3) = 10 k^2 + 2$ ([определение ГЦК](../definitions/fcc-lattice.md)) при $k = 2$ имеем:
    $$S_2(3) = 10 \cdot 2^2 + 2 = 10 \cdot 4 + 2 = 42.$$

2.  **Поэлементное суммирование атомных номеров формульных единиц:**
    
    - сульфид железа $\mathrm{FeS}$: $Z(\mathrm{Fe}) + Z(\mathrm{S}) = 26 + 16 = 42$;
    - силицид никеля $\mathrm{NiSi}$: $Z(\mathrm{Ni}) + Z(\mathrm{Si}) = 28 + 14 = 42$;
    - карбонат магния $\mathrm{MgCO}_3$: $Z(\mathrm{Mg}) + Z(\mathrm{C}) + 3\,Z(\mathrm{O}) = 12 + 6 + 3 \cdot 8 = 18 + 24 = 42$.

3.  **Статус (`draft`):** все три суммы точно совпадают с $S_2(3) = 42$ (проверено в `lean/MtCarrier/PlanetogenesisAllometry.lean`). Динамический вывод самих температур эвтектики и растворимости примесей при давлениях планетных ядер остаётся открытым шагом.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
