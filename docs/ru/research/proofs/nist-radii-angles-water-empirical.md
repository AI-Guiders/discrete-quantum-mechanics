# Эмпирическая сверка ковалентных радиусов и углов гидридов с NIST / CRC

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `chemistry` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Ковалентные радиусы первых трёх периодов и кратных связей](../claims/covalent-radii-periods-1-to-3.md)
    - **План эксперимента:** [План NIST-QC-01: сверка безпараметрических формул квантовой химии со справочником NIST / CRC](../plans/nist-quantum-chemistry-benchmark-plan.md)
    - **Вид доказательства:** `Empirical`
    - **Погрешность / мера согласия:** r_cov <= 1.7%; angles <= 0.32 deg (H2O: +0.03 deg)
    - **Набор данных:** `NIST / CRC Handbook (covalent radii, peptide bond lengths, hydride angles)`

| Величина | Расчёт модели | Эксперимент (NIST / CRC) | Ошибка |
| :--- | :---: | :---: | :---: |
| $r_{\mathrm{cov}}(\mathrm{Be\dots F})$ ($Z=4\dots 9$) | $0.892,\ 0.835,\ 0.777,\ 0.720,\ 0.662,\ 0.604\text{ \AA}$ | $0.90,\ 0.84,\ 0.77,\ 0.715,\ 0.66,\ 0.60\text{ \AA}$ | $< 0.93\%$ |
| $r_{\mathrm{cov}}(\mathrm{Si, P, S})$ ($Z=14\dots 16$) | $1.123,\ 1.065,\ 1.007\text{ \AA}$ | $1.110,\ 1.070,\ 1.025\text{ \AA}$ | $0.47\text{--}1.7\%$ |
| Кратные связи $\mathrm{C=C},\ \mathrm{C=O},\ \mathrm{N\equiv N}$ | $1.346,\ 1.246,\ 1.079\text{ \AA}$ | $1.339,\ 1.235,\ 1.098\text{ \AA}$ | $0.53\text{--}1.67\%$ |
| Углы $\mathrm{CH}_4,\ \mathrm{NH}_3,\ \mathrm{H}_2\mathrm{O}$ | $109.47^\circ,\ 106.96^\circ,\ 104.48^\circ$ | $109.47^\circ,\ 107.28^\circ,\ 104.45^\circ$ | $0.00^\circ,\ -0.32^\circ,\ +0.03^\circ$ |

*[NIST]: Национальный институт стандартов и технологий США
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
