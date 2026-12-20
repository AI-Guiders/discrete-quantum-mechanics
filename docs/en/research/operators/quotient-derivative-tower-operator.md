# Оператор башни разностных производных частного без полюсов D^n(f/g) = N_n / G_n

!!! info "OKF / OSN Passport"
    - **Type:** `Operator` (`Operator`) · **Domain:** `foundations` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Signature:** `(Z -> Z)^2 x N -> (Z -> Z)^2`
    - **File:** [`lean/Constructive/ProjectiveFieldCalculus.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/ProjectiveFieldCalculus.lean)

## Prerequisites

- [Дискретный ротатор на кольце Z_4Q и целочисленные полярные координаты](../definitions/polar-rotator-zq.md)
- [Постоянный разностный вронскиан на Z_4Q и формула Ньютона–Лейбница](../claims/26a-constant-wronskian-and-newton-leibniz.md)

**Оператор однородной башни разностных производных частного** $\mathcal{D}_Q^n : (\mathbb{Z} \to \mathbb{Z})^2 \to (\mathbb{Z} \to \mathbb{Z})^2$ (`quotientDerivNumerN`, `quotientDerivDenomN`) вычисляет $n$-ю прямую разностную производную отношения $f(x)/g(x)$ чисто в кольце целых чисел $\mathbb{Z}$ в виде проективной пары $[N_n(x) : G_n(x)]$.


## Рекуррентное правило и отсутствие полюсов

1.  **Прямая разность и вронскиан первого шага ([26a](../claims/26a-constant-wronskian-and-newton-leibniz.md "")):** при $(Df)(x) = f(x+1) - f(x)$ первая производная отношения кодируется разностным вронскианом $N_1(x) = f(x+1)g(x) - f(x)g(x+1)$ над знаменателем $G_1(x) = g(x)g(x+1)$.
2.  **Башня произвольного порядка $n \ge 0$:**
   
       $$
       N_0(x) := f(x), \qquad
       N_{n+1}(x) := N_n(x+1)\,g(x) - N_n(x)\,g(x+n+1), \qquad
       G_n(x) := \prod_{j=0}^n g(x+j).
       $$
3.  **Глобальная регулярность на $S_{L^1}(Q)$:** для квадратичного знаменателя Вейерштрасса $g(\varphi) = \mathcal{C}_Q(\varphi)^2 + \mathcal{S}_Q(\varphi)^2$ выполнено $2g(\varphi) \ge Q^2 \ge 1$, откуда $G_n(\varphi) > 0$ во всех точках кольца $\mathbb{Z}/4Q\mathbb{Z}$ и во всех порядках дифференцирования $n \in \mathbb{N}$.

## Dependents

- [Высшие разностные производные частного без полюсов](../claims/26c-quotient-derivative-tower.md)

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
