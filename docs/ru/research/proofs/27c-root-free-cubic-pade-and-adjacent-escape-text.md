# Доказательство кубического сжатия Паде и закона ухода на соседний этаж

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Бескорневое кубическое сжатие Паде и закон ухода на соседний этаж](../claims/27c-root-free-cubic-pade-and-adjacent-escape.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`books/book5-mathematics/ru/ch03.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch03.tex)

Из определения разности кубов $(a P_{\mathcal{R}} - b Q_{\mathcal{R}})\Phi_3(a P_{\mathcal{R}}, b Q_{\mathcal{R}}) = a^3 P_{\mathcal{R}}^3 - b^3 Q_{\mathcal{R}}^3$ умножение на $U = \widetilde{A}X^3$ и подстановка $a = Y'X$, $b = X'Y$ выносят общий множитель $X^3 \ge 1$ из обеих частей тождества. Для соседнего этажа действие сдвиговой матрицы даёт разность $I_{\mathcal{R}'} - (k_{\mathrm{shift}} + 1)I_{\mathcal{R}}$, пропорциональную $(P_{\mathcal{R}} - Q_{\mathcal{R}}) = \Pi_-(\mathcal{R})C$, что исключает одновременное зануление $I_{\mathcal{R}}$ и $I_{\mathcal{R}'}$ при ненулевой правой части.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
