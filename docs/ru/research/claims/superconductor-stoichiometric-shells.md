# Оболочечные зарядовые замыкания сверхпроводников и сплавов

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `condensed-matter` · **Сорт:** `M` · **Статус:** `draft` · **Порядок в DAG:** `127/136` · **Язык:** `ru-RU`

## Предпосылки

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Следствие: разрядность локального регистра ячейки m = 9 бит](04d-cell-register-bitwidth.md)
- [Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md)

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

Прямое суммирование атомных номеров даёт: $\mathrm{Ti}(22)+\mathrm{Ni}(28)=50$, $\mathrm{Mg}(12)+2\cdot\mathrm{B}(5)=22=Z(\mathrm{Ti})$, $\mathrm{Cu}(29)+2\cdot\mathrm{O}(8)=45 = 9\cdot 5$, $\mathrm{Ca}(20)+45=65 = K_P + \mu_{\mathrm{vac}}$, $\mathrm{Fe}(26)+\mathrm{S}(16)=42 = N_{\mathrm{shell}}(2)$.

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
