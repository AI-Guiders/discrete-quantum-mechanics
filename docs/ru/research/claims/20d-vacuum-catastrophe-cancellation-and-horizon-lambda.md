# 20d. Отсутствие вакуумной катастрофы (Lambda_M = 0) и горизонтная кривизна пузыря

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `gravity` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [07b. Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](07b-cuboctahedron-spheres-and-surface.md)
- [20a. Гравитация как упругая деформация океана и дискретный тензор Эйнштейна](20a-gravity-elastic-regge-einstein.md)
- [09a. Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](09a-a5-vacuum-floor.md)

## Утверждение

1. **Тождественный ноль вакуумной кривизны в $\mathcal{M}$:** однородная фоновая плотность кипящего океана ($A_5$, [09a](09a-a5-vacuum-floor.md)) создаёт строго нулевую космологическую постоянную $\Lambda_{\mathcal{M}} \equiv 0$ (проблема $10^{122}$-кратной вакуумной катастрофы отсутствует).
2. **Горизонтная кривизна каузального пузыря:** наблюдаемая малая кривизна определяется конечным радиусом горизонта $R_H = \kappa\,N_{\mathrm{today}}\,\ell_P$ ($N_{\mathrm{today}} \approx 1{,}141 \times 10^{61}$ тактов) и отношением площади вписанной сферы к площади граней кубооктаэдра $\eta_{\mathrm{surf}} = \pi / (d + \sqrt{d})$:

    $$
    \Lambda_{\mathrm{bubble}}\,\ell_P^2 = \eta_{\mathrm{surf}}\,\frac{|\square|}{N_{\mathrm{today}}^2} = \frac{3 - \sqrt{3}}{2}\,\frac{2\pi}{N_{\mathrm{today}}^2} \approx 3{,}06 \times 10^{-122}.
    $$

## Доказательство (`Text`): [Текстовое доказательство обнуления Lambda_M и оценки кривизны пузыря](../proofs/20d-vacuum-catastrophe-cancellation-and-horizon-lambda-text.md)

*Источник:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1. **Отсутствие вакуумной катастрофы ($\Lambda_{\mathcal{M}} \equiv 0$):** в упругой модели гравитации ([20a](../claims/20a-gravity-elastic-regge-einstein.md)) источником кривизны служит не абсолютная фоновая плотность $\rho_{\mathrm{vac}} > 0$ ($A_5$, [09a](../claims/09a-a5-vacuum-floor.md)), а относительное отклонение плотности от фона $\varepsilon_e = (\rho_e - \rho_{\mathrm{vac}}) / \rho_{\mathrm{vac}}$. В пространственно-однородном кипящем океане $\rho_e \equiv \rho_{\mathrm{vac}}$ для всех рёбер $e$, откуда $\varepsilon_e \equiv 0$. Подстановка в угловой шаблон Редже оставляет треугольные грани неискажёнными ($\theta_f^{(c)} = \pi / 3$), угловой дефицит вокруг каждого ребра равен $\delta_c \equiv 0$, и тензор Эйнштейна–Редже тождественно зануляется: $\Lambda_{\mathcal{M}} \equiv 0$.
2. **Горизонтная кривизна каузального пузыря:** для конечного каузального пузыря возраста $N_{\mathrm{today}} \approx 1{,}141 \times 10^{61}$ тактов фактор поверхности по лемме [07b](../claims/07b-cuboctahedron-spheres-and-surface.md) равен $\eta_{\mathrm{surf}} = \frac{\pi}{3 + \sqrt{3}} = \frac{(3 - \sqrt{3})\pi}{6}$. При числе квадратных граней $|\square| = 6$ и $N_{\mathrm{today}}^2 \approx 1{,}3019 \times 10^{122}$ получаем:

    $$
    \Lambda_{\mathrm{bubble}}\,\ell_P^2 = \eta_{\mathrm{surf}}\,\frac{|\square|}{N_{\mathrm{today}}^2} = \frac{3 - \sqrt{3}}{2}\,\frac{2\pi}{N_{\mathrm{today}}^2} \approx \frac{3{,}983}{1{,}3019 \times 10^{122}} \approx 3{,}06 \times 10^{-122},
    $$

    что по порядку и коэффициенту согласуется с наблюдаемым значением Planck 2018 ($\Lambda_{\mathrm{obs}}\,\ell_P^2 \approx 2{,}89 \times 10^{-122}$).

## Следствия (где используется)

- [2026-12-20: Гравитация Редже, две поляризации (+, x) и гало 16/3 без тёмной материи](../diary/2026-12-20-10-gravity-gw-polarizations-and-halo.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [20b. Равенство gamma_PPN = 1 и отклонение света из тензорного тождества O_2(3)](20b-gravity-ppn-gamma-1-light-deflection.md) | [20f. Лемма: симметрия тензора деформации h_ij и 6 степеней свободы](20f-symmetric-strain-tensor-dof-lemma.md) →
