# Перебор 7 объединений орбит Мура по делимости 520

!!! info "OKF / OSN Passport"
    - **Type:** `Solution` (`Solution`) · **Domain:** `lattice-geometry` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Solves:** [Задача: отбор объединений орбит Мура по делимости (1 + z) | 520](../problems/moore-orbits-isotropy-divisibility.md)
    - **Solution kind:** `Text`

Поскольку $(1 + z) \equiv 0 \pmod{1 + z}$, условие делимости сводится к


$$
(1 + z) \mid (512 + 8) = 520.
$$


Разложим $520$ на простые множители:


$$
520 = 2^3 \cdot 5 \cdot 13.
$$


Перечислим все $7$ непустых объединений орбит и значения $1 + z$:


1.  $O_1$: $z = 6 \implies 1 + z = 7$ ($7 \nmid 520$);
2.  $O_3$: $z = 8 \implies 1 + z = 9$ ($9 \nmid 520$);
3.  $O_2$: $z = 12 \implies 1 + z = 13$ ($13 \mid 520$, $520 / 13 = 40$);
4.  $O_1 \cup O_3$: $z = 14 \implies 1 + z = 15$ ($15 \nmid 520$);
5.  $O_1 \cup O_2$: $z = 18 \implies 1 + z = 19$ ($19 \nmid 520$);
6.  $O_2 \cup O_3$: $z = 20 \implies 1 + z = 21$ ($21 \nmid 520$);
7.  $O_1 \cup O_2 \cup O_3$: $z = 26 \implies 1 + z = 27$ ($27 \nmid 520$).


Единственное решение — орбита кубооктаэдра $O_2(3)$ ($z = 12$, $1 + z = 13$).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
