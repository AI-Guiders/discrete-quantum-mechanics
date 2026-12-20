# Оболочечные инварианты ядер и мантий планет

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `cosmology` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `115/123` · **Язык:** `ru-RU`

## Предпосылки

- [Подоболочки (s, p, d, f) и благородные газы из инвариантов O_2(3)](22a-periodic-shells-and-noble-gases.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)

Суммарные атомные заряды ключевых фаз планетогенеза совпадают с инвариантами координационных сфер и граней кубооктаэдра $O_2(3)$:


1.  **Ледяные гиганты и криогенные льды:** $Z(\mathrm{CH}_4) = Z(\mathrm{NH}_3) = Z(\mathrm{H}_2\mathrm{O}) = Z(\mathrm{Ne}) = 10$ и $Z(\mathrm{N}_2) = Z(\mathrm{CO}) = Z(\mathrm{Si}) = 14$;
2.  **Железное ядро и дифференциация мантии:** $Z(\mathrm{Fe}) = 2\,N_\varphi = 26 = Z(\mathrm{Mg}) + Z(\mathrm{Si}) = 2\,Z(\mathrm{Al})$ и $Z(\mathrm{Ni}) = 4\cdot 7 = 28$;
3.  **Эвтектика ядра и глубинный карбонат:** $Z(\mathrm{FeS}) = Z(\mathrm{NiSi}) = Z(\mathrm{MgCO}_3) = N_{\mathrm{shell}}(2) = 42$.

## Доказательство (`Machine`): [Формальная верификация оболочечных инвариантов планетогенеза в Lean 4](../proofs/planetary-core-mantle-shell-invariants-lean4.md)

*Lean 4:* [`lean/MtCarrier/PlanetogenesisAllometry.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PlanetogenesisAllometry.lean) · `planetogenesis_all_planetary_cores_and_mantle_invariants_operator`

## Доказательство (`Text`): [Вывод оболочечных инвариантов ядер и мантий планет](../proofs/planetary-core-mantle-shell-invariants-text.md)

*Lean 4:* [`lean/MtCarrier/PlanetogenesisAllometry.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PlanetogenesisAllometry.lean)

Прямое суммирование атомных номеров по формульным единицам даёт:


-  $Z(\mathrm{CH}_4) = 6 + 4 = 10$, $Z(\mathrm{NH}_3) = 7 + 3 = 10$, $Z(\mathrm{H}_2\mathrm{O}) = 2 + 8 = 10 = Z(\mathrm{Ne})$;
-  $Z(\mathrm{N}_2) = 14$, $Z(\mathrm{CO}) = 6 + 8 = 14 = Z(\mathrm{Si})$;
-  $Z(\mathrm{Mg}) + Z(\mathrm{Si}) = 12 + 14 = 26 = 2 \cdot 13 = Z(\mathrm{Fe}) = 2\,Z(\mathrm{Al})$;
-  $Z(\mathrm{FeS}) = 26 + 16 = 42$, $Z(\mathrm{NiSi}) = 28 + 14 = 42$, $Z(\mathrm{MgCO}_3) = 12 + 6 + 24 = 42 = N_{\mathrm{shell}}(2)$.
