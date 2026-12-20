# Вывод длин периодов таблицы Менделеева и порогов восьмого периода

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Длины периодов таблицы Менделеева и пороги восьмого периода](../claims/madelung-periods-and-eighth-period-thresholds.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/MendeleevPeriodicTable.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MendeleevPeriodicTable.lean)

1.  Из [теоремы о подоболочках](../claims/atomic-subshells-spdf.md "") ёмкости подоболочек $(s,p,d,f) = (2,6,10,14) = 2(2\ell+1)$ при правиле заполнения $n+\ell$ (Клечковского–Маделунга) удваивают каждое квадратное число $2k^2$ дважды (кроме $k=1$), что даёт длины периодов таблицы Менделеева $L_p = 2\lfloor(p+2)/2\rfloor^2 \in \{2, 8, 8, 18, 18, 32, 32\}$.
2.  В 8-м периоде пробой центральной моды графового оператора Дирака ([предыдущая теорема](../claims/fcc-dirac-green-function.md "")) происходит при $Z = 82$ ($^{208}_{82}\mathrm{Pb}_{126}$) и $Z_{\mathrm{Dirac}}^{(0)} = 3\Delta\varphi_{\mathrm{disc}} = 123$, что вместе с порогами оболочек и острова стабильности $N = 184$ образует строгий ряд $82 < 92 < 114 < 118 < 120 < 123 < 126 < 137 < 172 < 184$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
