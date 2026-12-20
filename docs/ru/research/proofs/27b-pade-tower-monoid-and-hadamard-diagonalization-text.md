# Доказательство моноида башни Паде и диагонализации в базисе Адамара

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Моноид башни аппроксимантов Паде и диагонализация в базисе Адамара](../claims/27b-pade-tower-monoid-and-hadamard-diagonalization.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`books/book5-mathematics/ru/ch03.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch03.tex)

Гомоморфизм $T_{\mathcal{R}_1 \mathbin{+\!+} \mathcal{R}_2} = T_{\mathcal{R}_2}\,T_{\mathcal{R}_1}$ следует из ассоциативности умножения матриц в $M_2(\mathbb{Z})$. Непосредственная проверка даёт:


$$
T_r \begin{pmatrix} 1 \\ 1 \end{pmatrix} = \begin{pmatrix} r \\ r \end{pmatrix} = r\,\mathbf{e}_+, \qquad
T_r \begin{pmatrix} 1 \\ -1 \end{pmatrix} = \begin{pmatrix} 2 - r \\ r - 2 \end{pmatrix} = (2 - r)\,\mathbf{e}_-.
$$


Поскольку все $T_r$ симметричны и диагонализуются в одном и том же ортогональном базисе $\{\mathbf{e}_+, \mathbf{e}_-\}$, они попарно коммутируют, а проекции $\mathbf{e}_\pm^{\mathsf{T}} T_{\mathcal{R}} (U, V)^{\mathsf{T}}$ умножают $(U \pm V)$ на произведения собственных чисел $\Pi_\pm(\mathcal{R})$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
