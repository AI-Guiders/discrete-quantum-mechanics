# Гравитация как упругая деформация океана и дискретный тензор Эйнштейна

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `gravity` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `51/175` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](09a-a5-vacuum-floor.md)
- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)](18b-planck-si-bridge.md)
- [Оператор упругой деформации и дискретной кривизны Редже–Эйнштейна](../operators/regge-einstein-strain-operator.md)
- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)

## Утверждение

В сорте $\mathcal{M}$ гравитация не является самостоятельным пятым квантовым полем: она представляет собой макроскопическую упругую деформацию $\varepsilon_e = (\rho_e - \rho_{\mathrm{vac}})/\rho_{\mathrm{vac}}$ плотности кипящего океана ($A_5$, [09a](09a-a5-vacuum-floor.md "")) вокруг массивных узлов с $G = \ell_P c^2 / m_P = \kappa\,dh\,c^2 / m_{\arg}$. На треугольных гранях $K_3$ малая деформация рёбер $\ell_a = \ell_P(1 + \varepsilon_a)$ задаёт угловой шаблон Редже:


$$
\theta_f^{(c)} = \frac{\pi}{d} + \frac{\kappa^2}{\kappa_{\mathrm{hex}}}\bigl(2\varepsilon_c - \varepsilon_a - \varepsilon_b\bigr) + O(\varepsilon^2),
$$


где дефицит угла $\delta_c = 2\pi - \sum_{f \ni c} \theta_f^{(c)}$ в сорте $\mathcal{T}$ порождает дискретный тензор Эйнштейна $G_{\mu\nu} = 8\pi\ell_P^2 T_{\mu\nu}$.

## Доказательство (`Text`): [Текстовый вывод упругой деформации океана и шаблона Редже](../proofs/20a-gravity-elastic-regge-einstein-text.md)

*Источник:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1.  В сорте $\mathcal{M}$ локальная плотность океана в окрестности узла с вакуумным полом $\rho_{\mathrm{vac}} > 0$ ([09a](../claims/09a-a5-vacuum-floor.md "")) испытывает вокруг массивных кластеров упругую относительную деформацию $\varepsilon_e = (\rho_e - \rho_{\mathrm{vac}}) / \rho_{\mathrm{vac}}$, меняющую эффективную длину ребра как $\ell_e = \ell_P(1 + \varepsilon_e)$.
2.  Линейная поправка к внутреннему углу $\theta_f^{(c)}$ равносторонней грани $K_3$ ($\theta_0 = \pi/3$) найдена в задаче [линейной поправки к углу треугольника Редже](../problems/regge-triangle-angle-perturbation.md ""):
   
       $$
       \theta_f^{(c)} = \frac{\pi}{d} + \frac{\kappa^2}{\kappa_{\mathrm{hex}}}\bigl(2\varepsilon_c - \varepsilon_a - \varepsilon_b\bigr) + O(\varepsilon^2).
       $$
3.  Суммирование угловых дефицитов $\delta_c = 2\pi - \sum_{f \ni c} \theta_f^{(c)}$ по всем треугольным граням $K_3$ вокруг ребра $c$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md "")) задаёт дискретное действие Редже. При макроскопическом осреднении $\mathcal{B}_N$ в сшивке [18b](../claims/18b-planck-si-bridge.md "") с $G = \ell_P c^2 / m_P = \kappa\,dh\,c^2 / m_{\arg}$ вариация действия по длинам рёбер воспроизводит уравнения Эйнштейна $G_{\mu\nu} = 8\pi\ell_P^2 T_{\mu\nu}$ без введения пятого квантового поля в сорте $\mathcal{M}$.

## Следствия

- [Лемма: нулевой след безмассовой упругой волны Tr(h^wave) = 0](20-incompressible-traceless-wave-lemma.md)
- [Равенство gamma_PPN = 1 и отклонение света из тензорного тождества O_2(3)](20b-gravity-ppn-gamma-1-light-deflection.md)
- [Лемма: поперечность упругой волны k_j A_ij = 0 из сохранения импульса](20e-transverse-wave-momentum-lemma.md)
- [Лемма: симметрия тензора деформации h_ij и 6 степеней свободы](20f-symmetric-strain-tensor-dof-lemma.md)
- [Горизонтная кривизна каузального пузыря Lambda_bubble](causal-bubble-horizon-lambda.md)
- [Голономное гало вакуума и отношение Omega_halo / Omega_b = 16/3](holonomic-halo-ratio-16-3.md)
- [Поляризационный базис гравитационной волны (e^+, e^×)](../definitions/gw-polarizations-plus-cross.md)
- [2026-12-20: Гравитация Редже, две поляризации (+, x) и гало 16/3 без тёмной материи](../diary/2026-12-20-10-gravity-gw-polarizations-and-halo.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)
- [Общая теория относительности (уравнения Эйнштейна)](../theories/general-relativity.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
