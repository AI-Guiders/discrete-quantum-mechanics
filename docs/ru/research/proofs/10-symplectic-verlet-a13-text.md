# Доказательство единственности симплектического шага Верле A13

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Теорема A13: единственность двухшагового симплектического закона Верле](../claims/10-symplectic-verlet-a13.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

В силу [02c](../claims/02c-reversible-two-step-evolution.md "") локальная эволюция без внешней памяти имеет вид линейной двухшаговой рекурсии на фазовом торе $\mathbb{Z}_{512}^2$:


$$
\begin{pmatrix} q' \\ p' \end{pmatrix} = \begin{pmatrix} \alpha q + \beta p + \Phi \\ q \end{pmatrix} \pmod{512}.
$$


На циклическом кольце $\mathbb{Z}_{512}$ отсутствует выделенный абсолютный нуль фазы (сдвиговая инвариантность $(q + c, p + c) \mapsto q' + c$), а обратимость без потери состояний требует сохранения ориентированного фазового объёма ($\det J = +1$).


Решение полученной системы в задаче [единственности коэффициентов Верле](../problems/verlet-uniqueness-system.md "") однозначно фиксирует $(\alpha, \beta) = (2, -1)$ и инволютивное обращение времени:


$$
q' \equiv 2q - p + \Phi \pmod{512}, \qquad p \equiv 2p' - q' + \Phi \pmod{512}.
$$

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
