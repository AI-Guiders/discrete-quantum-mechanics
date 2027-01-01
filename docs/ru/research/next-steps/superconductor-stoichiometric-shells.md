# Оболочечные зарядовые замыкания сверхпроводников и сплавов

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Hypothesis`) · **Домен:** `condensed-matter` · **Сорт:** `M->T` · **Статус:** `draft` · **Язык:** `ru-RU`

## Предпосылки

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Следствие: разрядность локального регистра ячейки m = 9 бит](../claims/04d-cell-register-bitwidth.md)
- [Теорема A7: потолок плотности четверть-диска rho_q <= 4096](../claims/11a-a7-density-ceiling.md)

Суммарные заряды формульных единиц функциональных сплавов и сверхпроводников совпадают с инвариантами оболочек $O_2(3)$ и $9$-битного регистра:

$$
Z(\mathrm{TiNi}) = 50, \qquad
Z(\mathrm{MgB}_2) = 22 = Z(\mathrm{Ti}), \qquad
Z(\mathrm{CuO}_2) = 45 = m \cdot d_{\mathrm{out}}(E), \qquad
Z(\mathrm{CaCuO}_2) = 65 = K_P + \mu_{\mathrm{vac}}, \qquad
Z(\mathrm{FeS}) = 42 = N_{\mathrm{shell}}(2).
$$

*Открытый шаг:* в формализации проверена только арифметика суммарных зарядов `clusterChargeSumOp`; динамический отбор этих стехиометрий из минимума импеданса $D(x)$ или устойчивости автомата $g$ пока не выведен.

## Доказательство (`Machine`): [Формальная верификация оболочечных замыканий сверхпроводников в Lean 4](../proofs/superconductor-stoichiometric-shells-lean4.md)

*Lean 4:* [`lean/MtCarrier/SuperconductorBioCad.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/SuperconductorBioCad.lean) · `generative_materials_cooper_pairing_and_superconductor_shells_operator`

## Доказательство (`Text`): [Вывод оболочечных зарядовых замыканий сверхпроводников и сплавов](../proofs/superconductor-stoichiometric-shells-text.md)

*Lean 4:* [`lean/MtCarrier/SuperconductorBioCad.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/SuperconductorBioCad.lean)

1.  **Прямой подсчёт суммарных атомных номеров по формульным единицам:**
    
    - нитинол $\mathrm{TiNi}$: $Z(\mathrm{Ti}) + Z(\mathrm{Ni}) = 22 + 28 = 50 = 2 \cdot 25$;
    - диборид магния $\mathrm{MgB}_2$: $Z(\mathrm{Mg}) + 2\,Z(\mathrm{B}) = 12 + 2 \cdot 5 = 12 + 10 = 22 = Z(\mathrm{Ti})$;
    - медно-кислородная плоскость $\mathrm{CuO}_2$: $Z(\mathrm{Cu}) + 2\,Z(\mathrm{O}) = 29 + 2 \cdot 8 = 29 + 16 = 45 = 9 \cdot 5$;
    - фрагмент купрата $\mathrm{CaCuO}_2$: $Z(\mathrm{Ca}) + Z(\mathrm{CuO}_2) = 20 + 45 = 65 = 64 + 1 = K_P(3) + \mu_{\mathrm{vac}}$;
    - сульфид железа $\mathrm{FeS}$: $Z(\mathrm{Fe}) + Z(\mathrm{S}) = 26 + 16 = 42 = 10 \cdot 2^2 + 2 = S_2(3)$.

2.  **Статус (`draft`):** все арифметические равенства точны и проверены в `lean/MtCarrier/SuperconductorBioCad.lean`. Связь этих зарядовых сумм с критической температурой сверхпроводимости $T_c$, электрон-фононной константой и куперовским спариванием в данной карточке не выведена и требует отдельной динамической модели.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
