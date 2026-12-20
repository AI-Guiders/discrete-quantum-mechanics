# Вывод лестницы Белла–Цирельсона (sqrt(2), 2, 2 sqrt(2)) из kappa = 1/sqrt(2)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Геометрическая лестница Белла–Цирельсона (sqrt(2), 2, 2 sqrt(2)) из kappa](../claims/25b-tsirelson-bound-2sqrt2-from-kappa.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/04-macro.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/04-macro.tex)

По лемме [07b](../claims/07b-cuboctahedron-spheres-and-surface.md "") отношение вписанной и описанной сфер кубооктаэдра $O_2(3)$ равно $\kappa = 1/\sqrt{2}$, откуда $1/\kappa = c_0 / c = \sqrt{2}$ ([18c](../claims/18c-two-speeds-c0-and-c.md "")).


Для двух независимых (сепарабельных) состояний проекция диагонального вектора $O_2(3)$ на ось квадратной грани даёт предел $S_{\mathrm{prod}} = 1/\kappa = \sqrt{2}$. Классическая граница локальных скрытых переменных в $d = 3$ равна $S_{\mathrm{LHV}} = d - 1 = 2$.


Для противофазного двухчастичного синглета на $O_2(3)$ допустимый корреляционный радиус расширяется от вписанной сферы к описанной в $1/\kappa = \sqrt{2}$ раз, что даёт точный предел Цирельсона:


$$
S_{\mathrm{QM}} = \frac{S_{\mathrm{LHV}}}{\kappa} = 2\sqrt{2}, \qquad S_{\mathrm{QM}}^2 = \left(\frac{c_0}{c}\right)^2 S_{\mathrm{LHV}}^2 = 8.
$$

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
