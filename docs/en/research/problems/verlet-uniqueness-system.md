# Задача: единственность коэффициентов Верле (alpha, beta) и обратный шаг

!!! info "OKF / OSN Passport"
    - **Type:** `Problem` (`Problem`) · **Domain:** `quantum-dynamics` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`

Рассмотрим линейный двухтактовый закон эволюции на фазовом торе $\mathbb{Z}_{512}^2$:


$$
\begin{pmatrix} q' \\ p' \end{pmatrix} = \begin{pmatrix} \alpha q + \beta p + \Phi \\ q \end{pmatrix} \pmod{512}.
$$


Требуются два условия:


1.  сдвиговая инвариантность: одновременный сдвиг $(q, p) \mapsto (q + c,\; p + c)$ сдвигает $q' \mapsto q' + c$ при любом $c \in \mathbb{Z}_{512}$;
2.  сохранение ориентированного фазового объёма: определитель матрицы Якоби перехода равен $+1$.


Найти единственную пару коэффициентов $(\alpha, \beta)$ и явную формулу обратного отображения $(q', p') \mapsto (q, p)$.

## Solution (`Text`): [Вывод (alpha, beta) = (2, -1) и инволютивной обратимости шага Верле](../solutions/verlet-uniqueness-system-text.md)

Подстановка сдвинутых координат $(q + c,\; p + c)$ в первое уравнение даёт:


$$
\alpha(q + c) + \beta(p + c) + \Phi \equiv (\alpha q + \beta p + \Phi) + c \pmod{512}
\quad\Longrightarrow\quad
(\alpha + \beta - 1)\,c \equiv 0 \pmod{512}.
$$


При $c = 1$ отсюда следует $\alpha + \beta = 1$.


Матрица Якоби перехода равна


$$
J = \begin{pmatrix} \alpha & \beta \\ 1 & 0 \end{pmatrix}, \qquad \det J = -\beta.
$$


Условие $\det J = +1$ однозначно фиксирует $\beta = -1$, а из $\alpha + \beta = 1$ получаем $\alpha = 2$.


При $(\alpha, \beta) = (2, -1)$ прямое отображение имеет вид $q' \equiv 2q - p + \Phi \pmod{512}$ и $p' = q$. Выражая $(q, p)$ через $(q', p')$, получаем явный обратный шаг:


$$
q = p', \qquad p \equiv 2p' - q' + \Phi \pmod{512}.
$$

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
