# Задача: размерная лестница квантов от действия A_0 и планковская сшивка

!!! info "OKF / OSN Passport"
    - **Type:** `Problem` (`Problem`) · **Domain:** `foundations` · **Sort:** `M->T` · **Status:** `stable` · **Language:** `ru-RU`

## Prerequisites

- [Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](../claims/07b-cuboctahedron-spheres-and-surface.md)

В дискретной модели заданы элементарный квант действия $\mathcal{A}_0 = \hbar / 2$, шаг решётки $dh = \ell_P = \sqrt{\hbar G / c^3}$ и геометрическое соотношение между тактовой скоростью переноса по ребру $c_0 = dh / dt$ и макроскопической скоростью света $c$:


$$
c = \kappa\,c_0, \qquad \kappa = \frac{1}{\sqrt{2}}.
$$


Выразить такт времени $dt$, тактовую скорость $c_0$, кванты импульса $p_0$, энергии $E_0$, силы $F_0$ и инерциальной массы $m_{\arg} = E_0 / c^2$ через планковские единицы $(t_P, E_P, m_P, c)$.

## Solution (`Text`): [Вычисление механической лестницы и планковских множителей kappa](../solutions/planck-si-units-ladder-text.md)

Из $c = \kappa\,c_0$ и $c_0 = \ell_P / dt$ с учётом $t_P = \ell_P / c$ находим такт времени и тактовую скорость:


$$
c_0 = \frac{c}{\kappa} = \sqrt{2}\,c, \qquad dt = \frac{\ell_P}{c_0} = \kappa\,\frac{\ell_P}{c} = \kappa\,t_P = \frac{t_P}{\sqrt{2}}.
$$


Деля квант действия $\mathcal{A}_0 = \hbar / 2$ на шаг $dh = \ell_P$ и на такт $dt = \kappa\,t_P$ (с учётом $E_P = \hbar / t_P = m_P c^2$), получаем первичные кванты импульса, энергии и силы:


$$
p_0 = \frac{\mathcal{A}_0}{dh} = \frac{\hbar}{2\ell_P} = \frac{m_P c}{2}, \qquad
E_0 = \frac{\mathcal{A}_0}{dt} = \frac{\hbar/2}{t_P/\sqrt{2}} = \frac{1}{\sqrt{2}}\,\frac{\hbar}{t_P} = \kappa\,E_P,
$$


$$
F_0 = \frac{p_0}{dt} = \frac{\mathcal{A}_0}{\ell_P\,dt} = \frac{\hbar}{2\ell_P\,(t_P/\sqrt{2})} = \kappa\,\frac{E_P}{\ell_P}.
$$


Наконец, инерциальный эквивалент массы $m_{\arg} = E_0 / c^2$ равен:


$$
m_{\arg} = \frac{\kappa\,E_P}{c^2} = \kappa\,m_P = \frac{m_P}{\sqrt{2}}.
$$

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
