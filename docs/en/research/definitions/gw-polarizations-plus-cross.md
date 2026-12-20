# Поляризационный базис гравитационной волны (e^+, e^×)

!!! info "OKF / OSN Passport"
    - **Type:** `Definition` (`Definition`) · **Domain:** `gravity` · **Sort:** `T` · **Status:** `stable` · **Language:** `ru-RU`
    - **Wikidata / References:** [гравитационная волна (`Q190035`)](https://www.wikidata.org/wiki/Q190035) · [nLab](<https://ncatlab.org/nlab/show/gravitational wave>)

## Prerequisites

- [Гравитация как упругая деформация океана и дискретный тензор Эйнштейна](../claims/20a-gravity-elastic-regge-einstein.md)

В сорте $\mathcal{T}$ для плоской гравитационной волны, распространяющейся вдоль оси $z$ ($\mathbf{k} = (0, 0, k)$), пространством допустимых амплитуд является двумерное линейное пространство симметричных поперечных матриц с нулевым следом ($A^T = A$, $k_j A_{ij} = 0$, $\operatorname{Tr}(A) = 0$).


Его канонический ортогональный базис образуют две моды $(e^+, e^\times)$:


$$
e^+ = \begin{pmatrix} 1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & 0 \end{pmatrix}, \qquad
e^\times = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix},
$$


которые удовлетворяют условиям ортогональности по Фробениусу $\operatorname{Tr}(e^+ e^\times) = 0$, $\operatorname{Tr}\bigl((e^+)^2\bigr) = \operatorname{Tr}\bigl((e^\times)^2\bigr) = 2$ и задают разложение амплитуды волны:


$$
A = A_{11}\,e^+ + A_{12}\,e^\times = \begin{pmatrix} A_{11} & A_{12} & 0 \\ A_{12} & -A_{11} & 0 \\ 0 & 0 & 0 \end{pmatrix}.
$$

## Dependents

- [Две поперечные поляризации гравитационных волн (+, x)](../claims/20c-gravitational-waves-two-polarizations.md)
- [Задача: ядро матрицы связей гравитационной волны Ma = 0](../problems/gw-kernel-matrix-m.md)

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
