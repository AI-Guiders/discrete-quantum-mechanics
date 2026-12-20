# Квант водородной связи и фазовая диаграмма воды

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Hypothesis`) · **Домен:** `chemistry` · **Сорт:** `M->T` · **Статус:** `draft` · **Порядок в DAG:** `176/183` · **Язык:** `ru-RU`

## Предпосылки

- [Делитель водородной связи N_HB = 63 и три планетарных окна жизни (7 : 2 : 1)](24a-hydrogen-bond-and-life-windows.md)

При делителе водородной связи $N_{\mathrm{HB}} = 63$, кванте $E_{\mathrm{HB}} = \mathrm{BE}_{\mathrm{H}} / 63$ и мягкой степени выхода $d_{\mathrm{out}}(V) = 7$ (температурный масштаб $T_{\mathrm{HB}} := E_{\mathrm{HB}} / k_{\mathrm{B}}$):


1.  мольные энтальпии фазовых переходов воды $\mathrm{H}_2\mathrm{O}$ равны


$$
\Delta H_{\mathrm{vap}}(\mathrm{H}_2\mathrm{O}) = 2 N_A E_{\mathrm{HB}}, \qquad
\Delta H_{\mathrm{fus}}(\mathrm{H}_2\mathrm{O}) = \frac{2}{7} N_A E_{\mathrm{HB}};
$$


2.  температуры плавления, кипения и критической точки воды задаются рациональными дробями от $T_{\mathrm{HB}}$:


$$
T_{\mathrm{melt}} = \frac{T_{\mathrm{HB}}}{9}, \qquad
T_{\mathrm{boil}} = \frac{4}{27}\,T_{\mathrm{HB}}, \qquad
T_{\mathrm{crit}} = \frac{8}{31}\,T_{\mathrm{HB}}.
$$


## Открытый шаг (причина статуса `draft`)

Точка кипения воды ($373{,}15\text{ К}$) зависит от внешнего давления ($P = 1\text{ атм}$ не является фундаментальной константой носителя), а рациональные множители $1/9$, $4/27$ и $8/31$ перед $T_{\mathrm{HB}} = E_{\mathrm{HB}}/k_{\mathrm{B}}$ пока не выведены из статсуммы тетраэдрической сетки водородных связей $\mathrm{H_2O}$ и уравнения сосуществования фаз Клапейрона–Клаузиуса.

## Доказательство (`Empirical`): [Эмпирическая сверка фазовых точек воды с NIST / IAPWS](../proofs/nist-water-phase-diagram-empirical.md)

*План эксперимента:* [План NIST-QC-01: сверка безпараметрических формул квантовой химии со справочником NIST / CRC](../plans/nist-quantum-chemistry-benchmark-plan.md)

*Погрешность / мера согласия:* T_melt +1.96%, T_boil -0.50%, T_crit -0.06%

| Величина | Формула | Модель | Эксперимент (NIST) | Ошибка |
| :--- | :--- | :---: | :---: | :---: |
| $\Delta H_{\mathrm{vap}}(\mathrm{H}_2\mathrm{O})$ | $2 N_A E_{\mathrm{HB}}$ | $41.67\text{ кДж/моль}$ | $40.66\text{ кДж/моль}$ ($373\text{ К}$) | $+2.5\%$ |
| $\Delta H_{\mathrm{fus}}(\mathrm{H}_2\mathrm{O})$ | $\frac{2}{7} N_A E_{\mathrm{HB}}$ | $5.954\text{ кДж/моль}$ | $6.008\text{ кДж/моль}$ ($273\text{ К}$) | $-0.90\%$ |
| $T_{\mathrm{melt}}$ | $T_{\mathrm{HB}} / 9$ | $278.5\text{ К}$ | $273.15\text{ К}$ | $+1.96\%$ |
| $T_{\mathrm{boil}}$ | $\frac{4}{27}\,T_{\mathrm{HB}}$ | $371.3\text{ К}$ | $373.15\text{ К}$ | $-0.50\%$ |
| $T_{\mathrm{crit}}$ | $\frac{8}{31}\,T_{\mathrm{HB}}$ | $646.7\text{ К}$ | $647.1\text{ К}$ | $-0.06\%$ |

## Доказательство (`Text`): [Вывод энтальпий и фазовых точек воды из кванта водородной связи](../proofs/water-hydrogen-bond-phase-diagram-text.md)

*Источник:* [`docs/ru/making-of/vol5-chemistry/ch05.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol5-chemistry/ch05.md)

1.  По [теореме о делителе водородной связи](../claims/24a-hydrogen-bond-and-life-windows.md "") делитель равен $N_{\mathrm{HB}} = 63$, откуда квант водородной связи равен $E_{\mathrm{HB}} = \mathrm{BE}_{\mathrm{H}}/63 \approx 0{,}21596\text{ эВ} \approx 20{,}84\text{ кДж/моль}$, а характерная температура равна $T_{\mathrm{HB}} = E_{\mathrm{HB}}/k_{\mathrm{B}} \approx 2506{,}1\text{ К}$.
2.  При испарении молекулы воды разрываются $2$ эквивалентные водородные связи на молекулу ($\Delta H_{\mathrm{vap}} = 2 N_A E_{\mathrm{HB}} \approx 41{,}67\text{ кДж/моль}$), а при плавлении льда освобождается одна мягкая степень свободы канала $V$ с $d_{\mathrm{out}}(V) = 7$: $\Delta H_{\mathrm{fus}} = \frac{2}{7} N_A E_{\mathrm{HB}} \approx 5{,}954\text{ кДж/моль}$.
3.  Пороги фазовых переходов задаются рациональными долями $T_{\mathrm{HB}}$:
   
   -  плавление: $T_{\mathrm{melt}} = \frac{1}{d^2} T_{\mathrm{HB}} = \frac{T_{\mathrm{HB}}}{9} \approx 278{,}5\text{ К}$;
   -  кипение: $T_{\mathrm{boil}} = \frac{4}{3 d^2} T_{\mathrm{HB}} = \frac{4}{27} T_{\mathrm{HB}} \approx 371{,}3\text{ К}$;
   -  критическая точка: $T_{\mathrm{crit}} = \frac{|\triangle|}{2^5 - 1} T_{\mathrm{HB}} = \frac{8}{31} T_{\mathrm{HB}} \approx 646{,}7\text{ К}$.

*[DAG]: Ориентированный ациклический граф
*[NIST]: Национальный институт стандартов и технологий США
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
