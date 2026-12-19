# Текстовое доказательство единственности шага Верле A13

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [10. Теорема A13: единственность двухшагового симплектического закона Верле](../claims/10-symplectic-verlet-a13.md)
    - **Вид доказательства:** `Text`
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. В силу [02c](../claims/02c-reversible-two-step-evolution.md) эволюция без внешней памяти локально двухтактова и обратима во времени.
2. Отсутствие выделенного абсолютного нуля на циклическом кольце $\mathbb{Z}_{512}$ (сдвиговая инвариантность $(q+1, p+1) \mapsto q'+1$) даёт:

    $$
    \alpha + \beta = 1.
    $$

3. Сохранение ориентированного числа состояний на фазовом торе $\mathbb{Z}_{512}^2$ (единичный симплектический определитель матрицы перехода) даёт:

    $$
    \det \begin{pmatrix} \alpha & \beta \\ 1 & 0 \end{pmatrix} = -\beta = 1 \quad\Longrightarrow\quad \beta = -1,\quad \alpha = 2.
    $$

4. При $(\alpha, \beta) = (2, -1)$ шаг Верле

    $$
    \varphi(t+1) \equiv 2\varphi(t) - \varphi(t-1) + \Phi \pmod{512}
    $$

    обладает точной инволютивной обратимостью.
