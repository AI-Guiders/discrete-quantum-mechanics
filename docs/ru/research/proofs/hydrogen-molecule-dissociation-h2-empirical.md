# Эмпирическая сверка параметров молекулы H_2 с NIST

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `chemistry` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Энергия диссоциации молекулы водорода H_2](../claims/hydrogen-molecule-dissociation-h2.md)
    - **План эксперимента:** [План NIST-QC-01: сверка безпараметрических формул квантовой химии со справочником NIST / CRC](../plans/nist-quantum-chemistry-benchmark-plan.md)
    - **Вид доказательства:** `Empirical`
    - **Погрешность / мера согласия:** R_e +0.94%, D_0 +1.28%
    - **Набор данных:** `NIST Chemistry WebBook (H2 bond length and dissociation energy)`

| Величина | Формула | Модель | Эксперимент (NIST) | Ошибка |
| :--- | :--- | :---: | :---: | :---: |
| $R_e(\mathrm{H}_2)$ | $\sqrt{2}\,a_0$ | $0{,}7484\text{ \AA}$ | $0{,}7414\text{ \AA}$ | $+0{,}94\%$ |
| $D_0(\mathrm{H}_2)$ | $\mathrm{BE}_{\mathrm{H}} / 3$ | $4{,}535\text{ эВ}$ | $4{,}478\text{ эВ}$ | $+1{,}28\%$ |

*[NIST]: Национальный институт стандартов и технологий США
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
