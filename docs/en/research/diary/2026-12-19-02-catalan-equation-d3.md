# 2026-12-19: Уравнение Каталана 1 + 2^d = d^2 и рождение Z_512

!!! info "OKF / OSN Passport"
    - **Type:** `Note` (`Observation`) · **Status:** `stable` · **Language:** `ru-RU`
    - **File:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Prerequisites

- [Физическое происхождение уравнения Каталана и единственность d = 3](../claims/03-catalan-equation.md)
- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](../claims/04a-z512-phase-ring.md)
- [Вакуумный квант сдвига mu_vac = 1](../claims/04b-vacuum-quantum-mu-vac.md)

После фиксации конечного регистра возник вопрос: в какой размерности $d$ и при какой разрядности ячейка вообще может плотно заполнять пространство без пустот и одновременно нести полный базис матрицы осевых переходов?


Подсчёт степеней свободы — неделимое ядро ($1$), плотное заполнение ($2^d$) и матрица осевых связей ($d^2$) — неожиданно свёлся к диофантову уравнению Каталана $1 + 2^d = d^2$ ([03](../claims/03-catalan-equation.md "")). Размерность $d = 3$ оказалась не входным параметром модели, а единственным целым решением, которое тут же подарило $9$-битное фазовое кольцо $\mathbb{Z}_{512}$ ([04a](../claims/04a-z512-phase-ring.md "")) и минимальный вакуумный квант $9 - 8 = 1$ ([04b](../claims/04b-vacuum-quantum-mu-vac.md "")).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
