# Задача: линейная поправка к углу треугольника Редже K_3

!!! info "OKF / OSN Passport"
    - **Type:** `Problem` (`Problem`) · **Domain:** `gravity` · **Sort:** `M->T` · **Status:** `stable` · **Language:** `ru-RU`

Рассмотрим почти равносторонний треугольник с длинами сторон $\ell_a = \ell_P(1 + \varepsilon_a)$, $\ell_b = \ell_P(1 + \varepsilon_b)$, $\ell_c = \ell_P(1 + \varepsilon_c)$ при малых деформациях $|\varepsilon_i| \ll 1$.


Найти линейную часть разложения угла $\theta_f^{(c)}$ напротив ребра $c$ по степеням $(\varepsilon_a, \varepsilon_b, \varepsilon_c)$.

## Solution (`Text`): [Вывод угловой поправки Редже из теоремы косинусов](../solutions/regge-triangle-angle-perturbation-text.md)

По теореме косинусов для угла $\theta_f^{(c)}$ напротив ребра $c$:


$$
\cos\theta_f^{(c)} = \frac{\ell_a^2 + \ell_b^2 - \ell_c^2}{2\ell_a\ell_b}.
$$


Подставляя $\ell_i^2 = \ell_P^2(1 + 2\varepsilon_i + O(\varepsilon^2))$ и $\ell_a\ell_b = \ell_P^2(1 + \varepsilon_a + \varepsilon_b + O(\varepsilon^2))$, получаем:


$$
\cos\theta_f^{(c)} = \frac{1 + 2(\varepsilon_a + \varepsilon_b - \varepsilon_c)}{2(1 + \varepsilon_a + \varepsilon_b)} + O(\varepsilon^2) = \frac{1}{2} + \frac{\varepsilon_a + \varepsilon_b - 2\varepsilon_c}{2} + O(\varepsilon^2).
$$


С другой стороны, разложение $\cos\bigl(\frac{\pi}{3} + \delta\theta\bigr)$ в окрестности $\theta_0 = \frac{\pi}{3}$ даёт:


$$
\cos\left(\frac{\pi}{3} + \delta\theta\right) = \frac{1}{2} - \frac{\sqrt{3}}{2}\,\delta\theta + O(\delta\theta^2).
$$


Приравнивая линейные по $\varepsilon$ слагаемые и учитывая $\kappa^2 / \kappa_{\mathrm{hex}} = (1/2)/(\sqrt{3}/2) = 1/\sqrt{3}$, получаем:


$$
\theta_f^{(c)} = \frac{\pi}{3} + \frac{1}{\sqrt{3}}\bigl(2\varepsilon_c - \varepsilon_a - \varepsilon_b\bigr) + O(\varepsilon^2) = \frac{\pi}{d} + \frac{\kappa^2}{\kappa_{\mathrm{hex}}}\bigl(2\varepsilon_c - \varepsilon_a - \varepsilon_b\bigr) + O(\varepsilon^2).
$$

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
