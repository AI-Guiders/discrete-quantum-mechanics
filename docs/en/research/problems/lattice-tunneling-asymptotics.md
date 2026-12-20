# Задача: множитель затухания на решётке и асимптотики туннелирования

!!! info "OKF / OSN Passport"
    - **Type:** `Problem` (`Problem`) · **Domain:** `quantum-dynamics` · **Sort:** `M->T` · **Status:** `stable` · **Language:** `ru-RU`

Найти решение $\tau = e^{-\kappa_{\mathrm{tun}} h_L} \in (0, 1)$ уравнения дисперсии внутри потенциального барьера


$$
\frac{\tau + \tau^{-1}}{2} - 1 = u \qquad (u > 0)
$$


и определить асимптотическое поведение коэффициента прохождения $\tau^N$ на барьере толщины $L = N h_L$ в предельных случаях $u \ll 1$ и $u \gg 1$.

## Solution (`Text`): [Решение уравнения затухания и асимптотики туннелирования](../solutions/lattice-tunneling-asymptotics-text.md)

Умножая уравнение на $2\tau$, получаем квадратное уравнение:


$$
\tau^2 - 2(1 + u)\,\tau + 1 = 0.
$$


Поскольку произведение корней равно $1$, убывающий корень ($\tau < 1$) равен:


$$
\tau = 1 + u - \sqrt{(1 + u)^2 - 1} = \frac{1}{1 + u + \sqrt{2u + u^2}}, \qquad \kappa_{\mathrm{tun}} h_L = \ln\bigl(1 + u + \sqrt{2u + u^2}\bigr).
$$


В двух предельных режимах:


1.  При слабом барьере ($u \ll 1$) разложение корня даёт $\kappa_{\mathrm{tun}} h_L = \sqrt{2u} + O(u^{3/2})$, откуда на $N$ шагах воспроизводится стандартный интеграл ВКБ:
   
       $$
       \tau^N \simeq \exp\!\left(-\frac{1}{\hbar}\int_B \sqrt{2m(V - E)}\,\mathrm{d}x\right).
       $$
2.  При высоком барьере ($u \gg 1$) разложение даёт $\kappa_{\mathrm{tun}} h_L = \ln(2u) + O(u^{-1})$, что устраняет корневую сингулярность $\sqrt{2u}$ на одном шаге и даёт степенное убывание вероятности прохождения на $N$ шагах:
   
       $$
       \tau^{2N} \simeq (2u)^{-2N} \to 0.
       $$

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
