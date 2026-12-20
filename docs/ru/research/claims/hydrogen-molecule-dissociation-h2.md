# Энергия диссоциации молекулы водорода H_2

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `116/190` · **Язык:** `ru-RU`

## Предпосылки

- [Энергия Ридберга водорода и переход Лайман-альфа](hydrogen-rydberg-and-lyman-alpha.md)
- [Ковалентные радиусы первых трёх периодов и кратных связей](covalent-radii-periods-1-to-3.md)

Для двухатомной молекулы водорода $\mathrm{H}_2$ с равновесной длиной связи $R_e(\mathrm{H}_2) = \sqrt{2}\,a_0$ ([ковалентные радиусы](covalent-radii-periods-1-to-3.md "")) энергия диссоциации равна энергии Ридберга, делённой на размерность пространства $d = 3$:


$$
D_0(\mathrm{H}_2) = \frac{\mathrm{BE}_{\mathrm{H}}}{d} = \frac{\mathrm{BE}_{\mathrm{H}}}{3} \approx 4{,}5352\text{ эВ}.
$$

## Доказательство (`Empirical`): [Эмпирическая сверка параметров молекулы H_2 с NIST](../proofs/hydrogen-molecule-dissociation-h2-empirical.md)

*План эксперимента:* [План NIST-QC-01: сверка безпараметрических формул квантовой химии со справочником NIST / CRC](../plans/nist-quantum-chemistry-benchmark-plan.md)

*Погрешность / мера согласия:* R_e +0.94%, D_0 +1.28%

| Величина | Формула | Модель | Эксперимент (NIST) | Ошибка |
| :--- | :--- | :---: | :---: | :---: |
| $R_e(\mathrm{H}_2)$ | $\sqrt{2}\,a_0$ | $0{,}7484\text{ \AA}$ | $0{,}7414\text{ \AA}$ | $+0{,}94\%$ |
| $D_0(\mathrm{H}_2)$ | $\mathrm{BE}_{\mathrm{H}} / 3$ | $4{,}535\text{ эВ}$ | $4{,}478\text{ эВ}$ | $+1{,}28\%$ |

## Доказательство (`Text`): [Вывод энергии диссоциации молекулы водорода H_2](../proofs/hydrogen-molecule-dissociation-h2-text.md)

*Источник:* [`docs/ru/making-of/vol5-chemistry/ch02.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol5-chemistry/ch02.md)

При образовании $\sigma$-связи $\mathrm{H}_2$ на расстоянии $R_e(\mathrm{H}_2) = \sqrt{2}\,a_0$ ([ковалентные радиусы](../claims/covalent-radii-periods-1-to-3.md "")) изотропная энергия связи $1s$-уровня $\mathrm{BE}_{\mathrm{H}}$ делится по $d = 3$ пространственным осям кубооктаэдра $O_2(3)$, давая энергию диссоциации $D_0(\mathrm{H}_2) = \mathrm{BE}_{\mathrm{H}} / 3 \approx 13{,}6057 / 3 \approx 4{,}5352\text{ эВ}$.

*[DAG]: Ориентированный ациклический граф
*[NIST]: Национальный институт стандартов и технологий США
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
