# Кулоновский замок размерности d = 3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `98/136` · **Язык:** `ru-RU`

## Предпосылки

- [Физическое происхождение уравнения Каталана и единственность d = 3](03-catalan-equation.md)

Для любого $d \in \mathbb{N}$ диофантово тождество баланса кулоновских каналов и граней:


$$
2^d \cdot 2d(d-1) = 4(d-1)^2 + 2^d(2^d + 2)
$$


выполняется тогда и только тогда, когда $1 + 2^d = d^2$, то есть $d = 3$.

## Доказательство (`Machine`): [Формальная верификация кулоновского замка d = 3 в Lean 4](../proofs/gaussian-coulomb-lock-d3-lean4.md)

*Lean 4:* [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean) · `gaussian_coulomb_lock_iff_d3`

## Доказательство (`Text`): [Вывод кулоновского замка размерности d = 3](../proofs/gaussian-coulomb-lock-d3-text.md)

*Lean 4:* [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)

1.  При $d = 3$: левая часть равна $2^3 \cdot 2 \cdot 3 \cdot 2 = 8 \cdot 12 = 96$, правая часть равна $4 \cdot 4 + 8 \cdot 10 = 16 + 80 = 96$.
2.  При $d \in \{0, 1, 2, 4, 5\}$ прямая подстановка даёт неравенство левой и правой частей.
3.  При $d \ge 6$ выполняется $2^d > 2d(d-1)$, поэтому $2^d(2^d + 2) + 4(d-1)^2 > 2^d \cdot 2d(d-1)$, и решений нет. Следовательно, уравнение эквивалентно $1 + 2^d = d^2$ ($d = 3$).

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
