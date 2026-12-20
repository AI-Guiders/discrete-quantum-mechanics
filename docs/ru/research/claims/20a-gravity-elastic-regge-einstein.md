# 20a. Гравитация как упругая деформация океана и дискретный тензор Эйнштейна

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `gravity` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [09a. Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](09a-a5-vacuum-floor.md)
- [17a. Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [18b. Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)](18b-planck-si-bridge.md)
- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)

## Утверждение

В сорте $\mathcal{M}$ гравитация не является самостоятельным пятым квантовым полем: она представляет собой макроскопическую упругую деформацию $\varepsilon_e = (\rho_e - \rho_{\mathrm{vac}})/\rho_{\mathrm{vac}}$ плотности кипящего океана ($A_5$, [09a](09a-a5-vacuum-floor.md)) вокруг массивных узлов с $G = \ell_P c^2 / m_P = \kappa\,dh\,c^2 / m_{\arg}$. На треугольных гранях $K_3$ малая деформация рёбер $\ell_a = \ell_P(1 + \varepsilon_a)$ задаёт угловой шаблон Редже:

$$
\theta_f^{(c)} = \frac{\pi}{d} + \frac{\kappa^2}{\kappa_{\mathrm{hex}}}\bigl(2\varepsilon_c - \varepsilon_a - \varepsilon_b\bigr) + O(\varepsilon^2),
$$

где дефицит угла $\delta_c = 2\pi - \sum_{f \ni c} \theta_f^{(c)}$ в сорте $\mathcal{T}$ порождает дискретный тензор Эйнштейна $G_{\mu\nu} = 8\pi\ell_P^2 T_{\mu\nu}$.

## Доказательство (`Text`): [Текстовый вывод упругой деформации океана и шаблона Редже](../proofs/20a-gravity-elastic-regge-einstein-text.md)

*Источник:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1. В $d = 3$ невозмущённая равносторонняя грань $K_3$ кубооктаэдра $O_2(3)$ имеет внутренний угол $\pi/3 = \pi/d$.
2. Линейное варьирование длин рёбер $\ell_a = \ell_P(1 + \varepsilon_a)$ по закону косинусов даёт угловую поправку $\frac{\kappa^2}{\kappa_{\mathrm{hex}}}(2\varepsilon_c - \varepsilon_a - \varepsilon_b)$, где $\kappa^2/\kappa_{\mathrm{hex}} = \frac{1/2}{\sqrt{3}/2} = \frac{1}{\sqrt{3}}$.
3. Суммирование дефицитов угла $\delta_c = 2\pi - \sum_{f \ni c}\theta_f^{(c)}$ по всем граням, сходящимся на ребре $c$, воспроизводит дискретную кривизну Редже и уравнения Эйнштейна при макроосреднении $\mathcal{B}_N$ ([18b](../claims/18b-planck-si-bridge.md)).

## Следствия (где используется)

- [20. Лемма: нулевой след безмассовой упругой волны Tr(h^wave) = 0](20-incompressible-traceless-wave-lemma.md)
- [20b. Равенство gamma_PPN = 1 и отклонение света из тензорного тождества O_2(3)](20b-gravity-ppn-gamma-1-light-deflection.md)
- [20d. Отсутствие вакуумной катастрофы (Lambda_M = 0) и горизонтная кривизна пузыря](20d-vacuum-catastrophe-cancellation-and-horizon-lambda.md)
- [20e. Лемма: поперечность упругой волны k_j A_ij = 0 из сохранения импульса](20e-transverse-wave-momentum-lemma.md)
- [20f. Лемма: симметрия тензора деформации h_ij и 6 степеней свободы](20f-symmetric-strain-tensor-dof-lemma.md)
- [Поляризационный базис гравитационной волны (e^+, e^×)](../definitions/gw-polarizations-plus-cross.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [19c. Туннелирование на решётке и пороговое происхождение правила Борна](19c-lattice-tunneling-and-born-rule.md) | [20. Лемма: нулевой след безмассовой упругой волны Tr(h^wave) = 0](20-incompressible-traceless-wave-lemma.md) →
