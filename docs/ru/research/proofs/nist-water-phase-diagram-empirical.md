# Эмпирическая сверка фазовых точек воды с NIST / IAPWS

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `chemistry` · **Сорт:** `M->T` · **Статус:** `draft` · **Язык:** `ru-RU`
    - **Доказывает:** [Квант водородной связи и фазовая диаграмма воды](../next-steps/water-hydrogen-bond-phase-diagram.md)
    - **План эксперимента:** [План NIST-QC-01: сверка безпараметрических формул квантовой химии со справочником NIST / CRC](../plans/nist-quantum-chemistry-benchmark-plan.md)
    - **Вид доказательства:** `Empirical`
    - **Погрешность / мера согласия:** T_melt +1.96%, T_boil -0.50%, T_crit -0.06%
    - **Набор данных:** `NIST Chemistry WebBook / IAPWS-95 (H2O phase points)`

| Величина | Формула | Модель | Эксперимент (NIST) | Ошибка |
| :--- | :--- | :---: | :---: | :---: |
| $\Delta H_{\mathrm{vap}}(\mathrm{H}_2\mathrm{O})$ | $2 N_A E_{\mathrm{HB}}$ | $41.67\text{ кДж/моль}$ | $40.66\text{ кДж/моль}$ ($373\text{ К}$) | $+2.5\%$ |
| $\Delta H_{\mathrm{fus}}(\mathrm{H}_2\mathrm{O})$ | $\frac{2}{7} N_A E_{\mathrm{HB}}$ | $5.954\text{ кДж/моль}$ | $6.008\text{ кДж/моль}$ ($273\text{ К}$) | $-0.90\%$ |
| $T_{\mathrm{melt}}$ | $T_{\mathrm{HB}} / 9$ | $278.5\text{ К}$ | $273.15\text{ К}$ | $+1.96\%$ |
| $T_{\mathrm{boil}}$ | $\frac{4}{27}\,T_{\mathrm{HB}}$ | $371.3\text{ К}$ | $373.15\text{ К}$ | $-0.50\%$ |
| $T_{\mathrm{crit}}$ | $\frac{8}{31}\,T_{\mathrm{HB}}$ | $646.7\text{ К}$ | $647.1\text{ К}$ | $-0.06\%$ |

*[NIST]: Национальный институт стандартов и технологий США
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
