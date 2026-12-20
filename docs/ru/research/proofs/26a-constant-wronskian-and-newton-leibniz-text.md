# Доказательство постоянства разностного вронскиана на Z_4Q

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Постоянный разностный вронскиан на Z_4Q и формула Ньютона–Лейбница](../claims/26a-constant-wronskian-and-newton-leibniz.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`books/book5-mathematics/ru/ch02.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch02.tex)

Внутри первого квадранта ($0 \le m < Q$) вектор $\mathbf{u}_Q(m) = (Q - m, m)^{\mathsf{T}}$ и его сдвиг $\mathbf{u}_Q(m+1) = (Q - m - 1, m + 1)^{\mathsf{T}}$ дают определитель:


$$
\det\begin{pmatrix} Q - m & Q - m - 1 \\ m & m + 1 \end{pmatrix} = (Q - m)(m + 1) - m(Q - m - 1) = Q.
$$


Поскольку поворот на четверть периода задаётся унимодулярной матрицей $J \in \mathrm{SL}_2(\mathbb{Z})$ ($\det J = 1$), для любого $\varphi$ имеем $\mathcal{W}_Q(\varphi + Q) = \det(J)\, \mathcal{W}_Q(\varphi) = \mathcal{W}_Q(\varphi) = Q$, включая граничные вершины $\varphi \equiv 0 \pmod Q$. Тождество Ньютона–Лейбница следует по индукции по $N$ из взаимного сокращения промежуточных слагаемых.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
