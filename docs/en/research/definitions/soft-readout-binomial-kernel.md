# Осреднение с биномиальным ядром

!!! info "OKF / OSN Passport"
    - **Type:** `Definition` (`Definition`) · **Domain:** `quantum-dynamics` · **Sort:** `M->T` · **Status:** `stable` · **Language:** `ru-RU`
    - **File:** [`book/sources/chapters/04-macro.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/04-macro.tex)

## Prerequisites

- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)

На ортогональном срезе произведения осей

$$
\Phi(X, t) = \bigl(\tfrac{1}{4}[1, 2, 1]\bigr)^{\otimes 2R} * z(x, t).
$$

Эквивалентно одному проходу свёртки $3 \times 3$ с ядром $[1, 2, 1;\ 2, 4, 2;\ 1, 2, 1]/16$. Параметр $R \ge 1$ — число проходов (ширина прибора), не планковский предел.

Ядро входит в постановку [оператора измерения $\mathcal{B}_N$](../operators/measurement-operator-bn.md) как окно осреднения прибора; при $R \ge 1$ осреднение $\mathcal{B}$ неинъективно (разные микросостояния дают одно макросреднее — используется в [теореме о невозможности тепловой смерти](../claims/heat-death-impossible-m-layer.md)). Радиус $R$ этого окна задаёт [континуальный предел прибора T-CR/T-CL](../claims/continuum-limit-t-cr-t-cl.md).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
