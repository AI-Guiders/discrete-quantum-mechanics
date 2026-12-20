# Квант водородной связи, гидролиз АТФ и фазовые переходы воды

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `biology` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `168/175` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [аденозинтрифосфат (`Q80863`)](https://www.wikidata.org/wiki/Q80863)

## Предпосылки

- [Делитель водородной связи N_HB = 63 и три планетарных окна жизни (7 : 2 : 1)](24a-hydrogen-bond-and-life-windows.md)
- [Ковалентные радиусы первых трёх периодов и кратных связей](covalent-radii-periods-1-to-3.md)

Из делителя водородной связи $N_{\mathrm{HB}}(3) = K_P(3) - \mu_{\mathrm{vac}}(3) = 63$ ([три окна жизни](24a-hydrogen-bond-and-life-windows.md "")) и ридберговской энергии связи водорода $\mathrm{BE}_{\mathrm{H}} \approx 13{,}6057\text{ эВ}$ без подгоночных параметров следуют:


1.  **Энергия водородной связи и метаболический квант АТФ:**


$$
E_{\mathrm{HB}} = \frac{D_0(\mathrm{H_2})}{S_2(3)/2} = \frac{\mathrm{BE}_{\mathrm{H}}}{N_{\mathrm{HB}}(3)} \approx 0{,}2160\text{ эВ} \approx 20{,}84\text{ кДж/моль}, \qquad
\Delta G_{\mathrm{ATP}} = 2\,E_{\mathrm{HB}} \approx 0{,}432\text{ эВ} \approx 41{,}67\text{ кДж/моль}.
$$


2.  **Энтальпии парообразования и плавления и точки фазовых переходов $\mathrm{H_2O}$:**


$$
\Delta H_{\mathrm{vap}}(\mathrm{H_2O}) = 2\,N_A E_{\mathrm{HB}} \approx 41{,}67\text{ кДж/моль}, \qquad
\Delta H_{\mathrm{fus}}(\mathrm{H_2O}) = \frac{2}{7}\,N_A E_{\mathrm{HB}} \approx 5{,}954\text{ кДж/моль},
$$


$$
\frac{k_{\mathrm{B}}T_{\mathrm{melt}}}{E_{\mathrm{HB}}} = \frac{1}{\mathrm{mod\_bits}(3)} = \frac{1}{9}, \qquad
\frac{k_{\mathrm{B}}T_{\mathrm{boil}}}{E_{\mathrm{HB}}} = \frac{d_{\mathrm{in}}(\square)}{d^3} = \frac{4}{27}, \qquad
\frac{k_{\mathrm{B}}T_{\mathrm{crit}}}{E_{\mathrm{HB}}} = \frac{|\triangle(3)|}{d_{\mathrm{in}}(\square)\,|\triangle(3)| - 1} = \frac{8}{31}.
$$

## Доказательство (`Benchmark`): [Сверка фазовых переходов воды и кванта АТФ со справочными данными IAPWS-95 / NIST](../proofs/water-phase-transitions-and-atp-quantum-benchmark.md)

*Источник:* [`docs/ru/books/book1-monograph/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch07.md)

*Погрешность / мера согласия:* 0.05% (T_crit), 0.50% (T_boil), 0.93% (Delta H_fus)

Сверка безпараметрических значений при $\mathrm{BE}_{\mathrm{H}} = 13{,}605693\text{ эВ}$ ($E_{\mathrm{HB}} / k_{\mathrm{B}} = 2506{,}16\text{ К}$):


-  критическая температура $T_{\mathrm{crit}} = \frac{8}{31}\frac{E_{\mathrm{HB}}}{k_{\mathrm{B}}} = 646{,}75\text{ К}$ против IAPWS-95 $647{,}10\text{ К}$ ($-0{,}054\%$);
-  температура кипения $T_{\mathrm{boil}} = \frac{4}{27}\frac{E_{\mathrm{HB}}}{k_{\mathrm{B}}} = 371{,}28\text{ К}$ против $373{,}15\text{ К}$ ($-0{,}50\%$);
-  порог плавления / максимума плотности воды $T_{\mathrm{melt}} = \frac{1}{9}\frac{E_{\mathrm{HB}}}{k_{\mathrm{B}}} = 278{,}46\text{ К}$ против $273{,}15\text{ К}$ ($+1{,}94\%$; максимум плотности жидкой воды $277{,}13\text{ К}$, $+0{,}48\%$);
-  энтальпия плавления льда $\Delta H_{\mathrm{fus}} = 5{,}954\text{ кДж/моль}$ против NIST $6{,}01\text{ кДж/моль}$ ($-0{,}93\%$);
-  энтальпия парообразования $\Delta H_{\mathrm{vap}} = 41{,}67\text{ кДж/моль}$ (NIST: $40{,}66\text{ кДж/моль}$ при $373\text{ К}$ и $44{,}01\text{ кДж/моль}$ при $298\text{ К}$);
-  свободная энергия гидролиза АТФ в клетке $\Delta G_{\mathrm{ATP}} = 41{,}67\text{ кДж/моль}$ (физиологический диапазон $40\text{–}50\text{ кДж/моль}$).

## Доказательство (`Text`): [Вывод кванта АТФ, теплот фазовых переходов и температурных точек воды из N_HB = 63](../proofs/water-phase-transitions-and-atp-quantum-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch07.md)

1.  Вторая координационная сфера $S_2(3) = 42$ вмещает $21$ спиновую пару Паули, откуда $N_{\mathrm{HB}}(3) = d \cdot (S_2(3)/2) = 63$ ([24a](../claims/24a-hydrogen-bond-and-life-windows.md "")), $E_{\mathrm{HB}} = \mathrm{BE}_{\mathrm{H}} / 63 \approx 0{,}21596\text{ эВ}$ ($20{,}837\text{ кДж/моль}$) и удвоенный квант гидролиза терминальной фосфатной связи АТФ равен $2 E_{\mathrm{HB}} \approx 41{,}67\text{ кДж/моль}$.
2.  В тетраэдрической сетке льда и воды на одну молекулу приходится $4/2 = 2$ водородные связи: полный разрыв обеих связей при парообразовании даёт $\Delta H_{\mathrm{vap}} = 2 N_A E_{\mathrm{HB}}$, а частичное ослабление доли мягкой грани $(c_0/c)^2 / d_{\mathrm{out}}(V) = 2/7$ при плавлении даёт $\Delta H_{\mathrm{fus}} = \frac{2}{7} N_A E_{\mathrm{HB}}$.
3.  Отношение $k_{\mathrm{B}}T / E_{\mathrm{HB}}$ на пороге размораживания $9$-битного регистра равно $1/9$, на границе кипения по $d_{\mathrm{in}}(\square) = 4$ каналам куба $d^3 = 27$ равно $4/27$, а в критической точке на $|\triangle| = 8$ гранях из $4 \cdot 8 - 1 = 31$ непустых состояний квартета граней равно $8/31$ (`Теорема 7.1(1)` в `book1-monograph/ch07.md`).

*[DAG]: Ориентированный ациклический граф
*[NIST]: Национальный институт стандартов и технологий США
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
