# Диофантов отбор полимерных хребтов Z_1 + Z_2 = 13

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `129/172` · **Язык:** `ru-RU`

## Предпосылки

- [Ковалентные радиусы первых трёх периодов и кратных связей](covalent-radii-periods-1-to-3.md)

Для одинарной гетероатомной связи $R(Z_1\text{--}Z_2) = r_{\mathrm{cov}}^{(1)}(Z_1) + r_{\mathrm{cov}}^{(1)}(Z_2)$ элементов второго периода ($Z_1, Z_2 \in \{5,\dots,8\}$) целочисленная соизмеримость с шагом водорода $r_{\mathrm{cov}}(\mathrm{H}) = \kappa a_0$ эквивалентна условию:

$$
\frac{r_{\mathrm{cov}}^{(1)}(Z_1) + r_{\mathrm{cov}}^{(1)}(Z_2)}{r_{\mathrm{cov}}(\mathrm{H})} = 6 - \frac{2(Z_1 + Z_2)}{13} \in \mathbb{Z} \quad\Longleftrightarrow\quad Z_1 + Z_2 = N_\varphi = 13,
$$

что выделяет в канале $\square_6$ пары $\mathrm{C\text{--}N}$ ($6+7=13$) и $\mathrm{B\text{--}O}$ ($5+8=13$).

## Доказательство (`Text`): [Вывод диофантова отбора полимерных хребтов Z_1 + Z_2 = 13](../proofs/peptide-backbone-diophantine-13-text.md)

*Источник:* [`docs/ru/making-of/vol5-chemistry/ch04.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol5-chemistry/ch04.md)

Подставляя формулу ординарного радиуса из [теоремы о ковалентных радиусах](../claims/covalent-radii-periods-1-to-3.md) для пары элементов $2$-го периода ($Z_1, Z_2 \in \{5,\dots,8\}$), получаем:

$$
\frac{r_{\mathrm{cov}}^{(1)}(Z_1) + r_{\mathrm{cov}}^{(1)}(Z_2)}{r_{\mathrm{cov}}(\mathrm{H})} = \frac{39 - 2Z_1}{13} + \frac{39 - 2Z_2}{13} = 6 - \frac{2(Z_1 + Z_2)}{13}.
$$

Так как $\gcd(2, 13) = 1$ и $10 \le Z_1 + Z_2 \le 16$, дробь $\frac{2(Z_1+Z_2)}{13}$ целая тогда и только тогда, когда $Z_1 + Z_2 = 13$, что выделяет пары $\mathrm{C\text{--}N}$ ($6+7=13$) и $\mathrm{B\text{--}O}$ ($5+8=13$).

## Следствия

- [Метаболический квант гидролиза АТФ и оболочечные заряды клеточного метаболизма](../next-steps/atp-metabolic-quantum-and-metabolite-shells.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
