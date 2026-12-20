# Доказательство параметризации Вейерштрасса и матричного обращения полей

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Параметризация окружности Вейерштрасса и матричное обращение без деления в Q(i, sqrt(d-1))](../claims/26b-weierstrass-circle-and-division-free-fields.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`books/book5-mathematics/ru/ch02.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch02.tex)

Раскрытие квадратов даёт тождество Брахмагупты:


$$
(\mathcal{C}_Q^2 - \mathcal{S}_Q^2)^2 + (2\mathcal{C}_Q\mathcal{S}_Q)^2 = \mathcal{C}_Q^4 + 2\mathcal{C}_Q^2\mathcal{S}_Q^2 + \mathcal{S}_Q^4 = (\mathcal{C}_Q^2 + \mathcal{S}_Q^2)^2 = R_T^2.
$$


Из $|\mathcal{C}_Q| + |\mathcal{S}_Q| = Q \ge 1$ следует $\max(|\mathcal{C}_Q + \mathcal{S}_Q|, |\mathcal{C}_Q - \mathcal{S}_Q|) = Q$, откуда $2R_T \ge Q^2 \ge 1$. Для регулярного матричного представления $L_{a+b\sqrt{m}} = \begin{pmatrix} a & m b \\ b & a \end{pmatrix}$ тождество $L_z \operatorname{adj}(L_z) = \det(L_z) I_n$ даёт обращение без деления:


$$
\operatorname{gaussFieldInv}(X, Y, R) = (R X,\, -R Y,\, X^2 + Y^2), \qquad
\operatorname{quadFieldInv}_m(a, b, D) = (D a,\, -D b,\, a^2 - m b^2).
$$

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
