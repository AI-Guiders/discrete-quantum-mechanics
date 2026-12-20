# Вывод кулоновского замка размерности d = 3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Кулоновский замок размерности d = 3](../claims/gaussian-coulomb-lock-d3.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)

1.  При $d = 3$: левая часть равна $2^3 \cdot 2 \cdot 3 \cdot 2 = 8 \cdot 12 = 96$, правая часть равна $4 \cdot 4 + 8 \cdot 10 = 16 + 80 = 96$.
2.  При $d \in \{0, 1, 2, 4, 5\}$ прямая подстановка даёт неравенство левой и правой частей.
3.  При $d \ge 6$ выполняется $2^d > 2d(d-1)$, поэтому $2^d(2^d + 2) + 4(d-1)^2 > 2^d \cdot 2d(d-1)$, и решений нет. Следовательно, уравнение эквивалентно $1 + 2^d = d^2$ ($d = 3$).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
