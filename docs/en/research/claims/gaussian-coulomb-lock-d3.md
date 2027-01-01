# Кулоновский замок размерности d = 3

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Theorem`) · **Domain:** `foundations` · **Sort:** `M` · **Status:** `stable` · **DAG order:** `124/202` · **Language:** `ru-RU`

## Prerequisites

- [Физическое происхождение уравнения Каталана и единственность d = 3](03-catalan-equation.md)

Для любого $d \in \mathbb{N}$ диофантово тождество баланса кулоновских каналов и граней:

$$
2^d \cdot 2d(d-1) = 4(d-1)^2 + 2^d(2^d + 2)
$$

выполняется тогда и только тогда, когда $1 + 2^d = d^2$, то есть $d = 3$.

## Proof (`Machine`): [Формальная верификация кулоновского замка d = 3 в Lean 4](../proofs/gaussian-coulomb-lock-d3-lean4.md)

*Lean 4:* [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean) · `gaussian_coulomb_lock_iff_d3`

## Proof (`Text`): [Вывод кулоновского замка размерности d = 3](../proofs/gaussian-coulomb-lock-d3-text.md)

*Lean 4:* [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)

1.  **Уравнение кулоновского замка:**
    $$2^d \cdot 2d(d - 1) = 4(d - 1)^2 + 2^d(2^d + 2).$$

2.  **Прямая проверка корня $d = 3$:**
    
    - левая часть: $2^3 \cdot (2 \cdot 3 \cdot 2) = 8 \cdot 12 = 96$;
    - правая часть: $4 \cdot 2^2 + 2^3(2^3 + 2) = 16 + 8 \cdot 10 = 16 + 80 = 96$.
        Равенство выполнено точно.

3.  **Конечный перебор $d \in \{0, 1, 2, 4, 5\}$:**
    
    - $d = 0$: $0 \ne 4 + 3 = 7$;
    - $d = 1$: $0 \ne 0 + 8 = 8$;
    - $d = 2$: $16 \ne 4 + 24 = 28$;
    - $d = 4$: $384 \ne 36 + 288 = 324$;
    - $d = 5$: $1280 \ne 64 + 1088 = 1152$.
        Ни одно из значений $d \ne 3$ при $d < 6$ не подходит.

4.  **Оценка при $d \ge 6$:** индукцией по $d$ выполняется $2^d > 2d(d - 1)$ (база $d = 6$: $64 > 60$; шаг: $2^{d+1} = 2 \cdot 2^d > 4d(d-1) > 2(d+1)d$ при $d \ge 6$). Отсюда правая часть строго больше левой:
    $$4(d - 1)^2 + 2^d(2^d + 2) > 2^d \cdot 2^d > 2^d \cdot 2d(d - 1).$$
    Следовательно, $d = 3$ — единственный натуральный корень, эквивалентный уравнению Каталана $1 + 2^d = d^2$. Машинная проверка: `lean/MtCarrier/Spec.lean`.

*[DAG]: Directed Acyclic Graph
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
