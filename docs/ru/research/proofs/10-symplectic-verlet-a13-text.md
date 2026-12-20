# Доказательство единственности симплектического шага Верле A13

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [10. Теорема A13: единственность двухшагового симплектического закона Верле](../claims/10-symplectic-verlet-a13.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. **Двухтактовая форма:** в силу [02c](../claims/02c-reversible-two-step-evolution.md) локальная эволюция без внешней памяти имеет вид линейной двухшаговой рекурсии на $\mathbb{Z}_{512}^2$:

    $$
    \begin{pmatrix} q' \\ p' \end{pmatrix} = \begin{pmatrix} \alpha q + \beta p + \Phi \\ q \end{pmatrix} \pmod{512}.
    $$

2. **Сдвиговая инвариантность циферблата ($\alpha + \beta = 1$):** на циклическом кольце $\mathbb{Z}_{512}$ нет выделенного абсолютного нуля фазы, поэтому одновременный сдвиг отсчётов $(q, p) \mapsto (q + c,\; p + c)$ обязан сдвигать новое положение $q'$ на то же $c$:

    $$
    \alpha(q + c) + \beta(p + c) + \Phi \equiv (\alpha q + \beta p + \Phi) + c \pmod{512}
    \quad\Longrightarrow\quad (\alpha + \beta - 1)\,c \equiv 0 \pmod{512}.
    $$

    При $c = 1$ это фиксирует $\alpha + \beta = 1$.

3. **Сохранение ориентированного фазового объёма ($\beta = -1$):** матрица Якоби линейного перехода на торе $\mathbb{Z}_{512}^2$ равна

    $$
    J = \begin{pmatrix} \alpha & \beta \\ 1 & 0 \end{pmatrix}, \qquad \det J = \alpha \cdot 0 - \beta \cdot 1 = -\beta.
    $$

    Сохранение ориентированного числа состояний ($\det J = +1$) однозначно фиксирует $\beta = -1$, а вместе с $\alpha + \beta = 1$ даёт $\alpha = 2$.

4. **Явная инволютивная обратимость:** при $(\alpha, \beta) = (2, -1)$ прямое отображение имеет вид $q' \equiv 2q - p + \Phi \pmod{512}$, $p' = q$. По паре $(q', p')$ исходное состояние $(q, p)$ восстанавливается однозначно тем же правилом с обращённым временем:

    $$
    q = p', \qquad p \equiv 2p' - q' + \Phi \pmod{512}.
    $$
