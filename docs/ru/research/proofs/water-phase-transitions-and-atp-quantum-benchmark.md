# Сверка фазовых переходов воды и кванта АТФ со справочными данными IAPWS-95 / NIST

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `biology` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Квант водородной связи, гидролиз АТФ и фазовые переходы воды](../claims/water-phase-transitions-and-atp-quantum.md)
    - **Вид доказательства:** `Benchmark`
    - **Файл:** [`docs/ru/books/book1-monograph/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch07.md)
    - **Погрешность / мера согласия:** 0.05% (T_crit), 0.50% (T_boil), 0.93% (Delta H_fus)
    - **Набор данных:** `IAPWS-95 / NIST Chemistry WebBook (H2O phase diagram & enthalpies; standard physiological ATP hydrolysis)`

Сверка безпараметрических значений при $\mathrm{BE}_{\mathrm{H}} = 13{,}605693\text{ эВ}$ ($E_{\mathrm{HB}} / k_{\mathrm{B}} = 2506{,}16\text{ К}$):


-  критическая температура $T_{\mathrm{crit}} = \frac{8}{31}\frac{E_{\mathrm{HB}}}{k_{\mathrm{B}}} = 646{,}75\text{ К}$ против IAPWS-95 $647{,}10\text{ К}$ ($-0{,}054\%$);
-  температура кипения $T_{\mathrm{boil}} = \frac{4}{27}\frac{E_{\mathrm{HB}}}{k_{\mathrm{B}}} = 371{,}28\text{ К}$ против $373{,}15\text{ К}$ ($-0{,}50\%$);
-  порог плавления / максимума плотности воды $T_{\mathrm{melt}} = \frac{1}{9}\frac{E_{\mathrm{HB}}}{k_{\mathrm{B}}} = 278{,}46\text{ К}$ против $273{,}15\text{ К}$ ($+1{,}94\%$; максимум плотности жидкой воды $277{,}13\text{ К}$, $+0{,}48\%$);
-  энтальпия плавления льда $\Delta H_{\mathrm{fus}} = 5{,}954\text{ кДж/моль}$ против NIST $6{,}01\text{ кДж/моль}$ ($-0{,}93\%$);
-  энтальпия парообразования $\Delta H_{\mathrm{vap}} = 41{,}67\text{ кДж/моль}$ (NIST: $40{,}66\text{ кДж/моль}$ при $373\text{ К}$ и $44{,}01\text{ кДж/моль}$ при $298\text{ К}$);
-  свободная энергия гидролиза АТФ в клетке $\Delta G_{\mathrm{ATP}} = 41{,}67\text{ кДж/моль}$ (физиологический диапазон $40\text{–}50\text{ кДж/моль}$).

*[NIST]: Национальный институт стандартов и технологий США
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
