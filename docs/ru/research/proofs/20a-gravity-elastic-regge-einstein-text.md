# Текстовый вывод упругой деформации океана и шаблона Редже

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `gravity` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Гравитация как упругая деформация океана и дискретный тензор Эйнштейна](../claims/20a-gravity-elastic-regge-einstein.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1.  В сорте $\mathcal{M}$ локальная плотность океана в окрестности узла с вакуумным полом $\rho_{\mathrm{vac}} > 0$ ([09a](../claims/09a-a5-vacuum-floor.md "")) испытывает вокруг массивных кластеров упругую относительную деформацию $\varepsilon_e = (\rho_e - \rho_{\mathrm{vac}}) / \rho_{\mathrm{vac}}$, меняющую эффективную длину ребра как $\ell_e = \ell_P(1 + \varepsilon_e)$.
2.  Линейная поправка к внутреннему углу $\theta_f^{(c)}$ равносторонней грани $K_3$ ($\theta_0 = \pi/3$) найдена в задаче [линейной поправки к углу треугольника Редже](../problems/regge-triangle-angle-perturbation.md ""):
   
       $$
       \theta_f^{(c)} = \frac{\pi}{d} + \frac{\kappa^2}{\kappa_{\mathrm{hex}}}\bigl(2\varepsilon_c - \varepsilon_a - \varepsilon_b\bigr) + O(\varepsilon^2).
       $$
3.  Суммирование угловых дефицитов $\delta_c = 2\pi - \sum_{f \ni c} \theta_f^{(c)}$ по всем треугольным граням $K_3$ вокруг ребра $c$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md "")) задаёт дискретное действие Редже. При макроскопическом осреднении $\mathcal{B}_N$ в сшивке [18b](../claims/18b-planck-si-bridge.md "") с $G = \ell_P c^2 / m_P = \kappa\,dh\,c^2 / m_{\arg}$ вариация действия по длинам рёбер воспроизводит уравнения Эйнштейна $G_{\mu\nu} = 8\pi\ell_P^2 T_{\mu\nu}$ без введения пятого квантового поля в сорте $\mathcal{M}$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
