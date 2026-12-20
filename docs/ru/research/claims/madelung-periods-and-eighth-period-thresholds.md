# Длины периодов таблицы Менделеева и пороги восьмого периода

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `104/136` · **Язык:** `ru-RU`

## Предпосылки

- [Ёмкости атомных подоболочек (s, p, d, f) из инвариантов O_2(3)](atomic-subshells-spdf.md)
- [Дискретная функция Грина и самосопряжённость графового оператора Дирака на ГЦК](fcc-dirac-green-function.md)

Из ёмкостей подоболочек $(s, p, d, f) = (2, 6, 10, 14)$ и правила заполнения $n + \ell$ (Клечковского–Маделунга) длины периодов таблицы Менделеева и упорядоченные пороги $8$-го периода имеют вид:


$$
L_p = 2\left\lfloor\frac{p+2}{2}\right\rfloor^2 \in \{2, 8, 8, 18, 18, 32, 32\},
$$


$$
82 < 92 < 114 < 118 < 120 < 123 < 126 < 137 < 172 < 184.
$$

## Доказательство (`Machine`): [Формальная верификация порогов восьмого периода в Lean 4](../proofs/madelung-periods-and-eighth-period-thresholds-lean4.md)

*Lean 4:* [`lean/MtCarrier/MendeleevPeriodicTable.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MendeleevPeriodicTable.lean) · `generative_periodic_table_feynman_core_limits_and_end_to_end_dna_genesis`

## Доказательство (`Text`): [Вывод длин периодов таблицы Менделеева и порогов восьмого периода](../proofs/madelung-periods-and-eighth-period-thresholds-text.md)

*Lean 4:* [`lean/MtCarrier/MendeleevPeriodicTable.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MendeleevPeriodicTable.lean)

1.  Из [теоремы о подоболочках](../claims/atomic-subshells-spdf.md "") ёмкости подоболочек $(s,p,d,f) = (2,6,10,14) = 2(2\ell+1)$ при правиле заполнения $n+\ell$ (Клечковского–Маделунга) удваивают каждое квадратное число $2k^2$ дважды (кроме $k=1$), что даёт длины периодов таблицы Менделеева $L_p = 2\lfloor(p+2)/2\rfloor^2 \in \{2, 8, 8, 18, 18, 32, 32\}$.
2.  В 8-м периоде пробой центральной моды графового оператора Дирака ([предыдущая теорема](../claims/fcc-dirac-green-function.md "")) происходит при $Z = 82$ ($^{208}_{82}\mathrm{Pb}_{126}$) и $Z_{\mathrm{Dirac}}^{(0)} = 3\Delta\varphi_{\mathrm{disc}} = 123$, что вместе с порогами оболочек и острова стабильности $N = 184$ образует строгий ряд $82 < 92 < 114 < 118 < 120 < 123 < 126 < 137 < 172 < 184$.

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
