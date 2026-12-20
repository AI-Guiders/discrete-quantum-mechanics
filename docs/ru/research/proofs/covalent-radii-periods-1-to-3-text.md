# Вывод ковалентных радиусов первых трёх периодов и кратных связей

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `chemistry` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Ковалентные радиусы первых трёх периодов и кратных связей](../claims/covalent-radii-periods-1-to-3.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/making-of/vol5-chemistry/ch03.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol5-chemistry/ch03.md)

1.  Базовый шаг $1s$-оболочки на ГЦК-решётке равен проекции вписанной сферы $r_{\mathrm{cov}}(\mathrm{H}) = \kappa\,a_0$ ($\kappa = 1/\sqrt{2}$), откуда равновесная длина связи $\mathrm{H}_2$ равна $R_e(\mathrm{H}_2) = 2\kappa\,a_0 = a_0/\kappa = \sqrt{2}\,a_0$.
2.  Во $2$-м периоде ($Z \in \{4,\dots,9\}$) линейное сжатие $d$-мерной оболочки $13$-узловым ядром $N_\varphi = 13$ даёт $r_{\mathrm{cov}}^{(1)}(Z) = \bigl(d - \frac{2Z}{N_\varphi}\bigr)\kappa\,a_0 = \frac{39 - 2Z}{13}\kappa\,a_0$; добавление оболочки $3$-го периода ($Z_3 \in \{14,15,16\}$) сдвигает радиус на $12$-вершинный шаг $\frac{12}{13}\kappa\,a_0$.
3.  Кратная связь ($b > 1$) реализуется в гексагональном срезе $\{111\}$ кубооктаэдра с геометрическим фактором $\kappa_{\mathrm{hex}} = \sqrt{3}/2$, откуда $r_{\mathrm{cov}}^{(b)}(Z) = \kappa_{\mathrm{hex}}^{b-1}\,r_{\mathrm{cov}}^{(1)}(Z)$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
