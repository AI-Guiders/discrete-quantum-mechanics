# Доказательство тождества Лагранжа для F_3 и факторизации Ганкеля H_3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Ортогональный репер F_3 планетарного дифференциала и факторизация Ганкеля H_3](../claims/28a-planetary-frame-f3-and-hankel-vandermonde.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`books/book5-mathematics/ru/ch04.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch04.tex)

Тождество Лагранжа для $F_3$ следует из разложения $\|\mathbf{r} \times \boldsymbol{\omega}\|_2^2 + (\mathbf{r}^{\mathsf{T}}\boldsymbol{\omega})^2 = \|\mathbf{r}\|_2^2\|\boldsymbol{\omega}\|_2^2$. Конгруэнтное разложение матрицы Ганкеля $\mathcal{H}_3 = V^{\mathsf{T}} \operatorname{diag}(\widetilde{A}, \widetilde{B}, -\widetilde{C}) V$ в $M_3(\mathbb{Z})$ даёт:


$$
\det\mathcal{H}_3 = \det(V^{\mathsf{T}} D V) = (\det D)(\det V)^2 = -\widetilde{A}\widetilde{B}\widetilde{C}\,(X - Y)^2(Y - Z)^2(Z - X)^2.
$$

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
