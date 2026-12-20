# Горизонтная кривизна каузального пузыря Lambda_bubble

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `gravity` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `177/190` · **Язык:** `ru-RU`

## Предпосылки

- [Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](07b-cuboctahedron-spheres-and-surface.md)
- [Гравитация как упругая деформация океана и дискретный тензор Эйнштейна](20a-gravity-elastic-regge-einstein.md)
- [Тождественный нуль вакуумной кривизны в сорте M (Lambda_M = 0)](vacuum-curvature-cancellation-lambda-m.md)

В конечном каузальном пузыре радиуса $R_H = \kappa\,N_{\mathrm{today}}\,\ell_P$ ($N_{\mathrm{today}} \approx 1{,}141 \times 10^{61}$ тактов) наблюдаемая эффективная космологическая постоянная определяется отношением площади вписанной сферы к площади граней кубооктаэдра $\eta_{\mathrm{surf}} = \pi / (d + \sqrt{d})$:


$$
\Lambda_{\mathrm{bubble}}\,\ell_P^2 = \eta_{\mathrm{surf}}\,\frac{|\square|}{N_{\mathrm{today}}^2} = \frac{3 - \sqrt{3}}{2}\,\frac{2\pi}{N_{\mathrm{today}}^2} \approx 3{,}06 \times 10^{-122}.
$$

## Доказательство (`Text`): [Вывод горизонтной кривизны каузального пузыря Lambda_bubble](../proofs/causal-bubble-horizon-lambda-text.md)

*Источник:* [`docs/ru/making-of/vol2-floors/ch02.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol2-floors/ch02.md)

При конечном каузальном горизонте $R_H = \kappa\,N_{\mathrm{today}}\,\ell_P$ ([07b](../claims/07b-cuboctahedron-spheres-and-surface.md ""), [20a](../claims/20a-gravity-elastic-regge-einstein.md "")) с фактором поверхности $\eta_{\mathrm{surf}} = \pi/(3 + \sqrt{3})$ и $|\square| = 6$ граничная кривизна пузыря равна $\Lambda_{\mathrm{bubble}}\,\ell_P^2 = \eta_{\mathrm{surf}}\,|\square|/N_{\mathrm{today}}^2 = \frac{3 - \sqrt{3}}{2}\frac{2\pi}{N_{\mathrm{today}}^2} \approx 3{,}06 \times 10^{-122}$.

## Следствия

- [2026-12-20: Гравитация Редже, две поляризации (+, x) и гало 16/3 без тёмной материи](../diary/2026-12-20-10-gravity-gw-polarizations-and-halo.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)
- [Общая теория относительности (уравнения Эйнштейна)](../theories/general-relativity.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
