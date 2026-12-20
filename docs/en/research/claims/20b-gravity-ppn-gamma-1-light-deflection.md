# 20b. Равенство gamma_PPN = 1 и отклонение света из тензорного тождества O_2(3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `gravity` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [20a. Гравитация как упругая деформация океана и дискретный тензор Эйнштейна](20a-gravity-elastic-regge-einstein.md)
- [07. Изотропия второго момента и сцепление четвёртого момента на O_2(3)](07-cuboctahedron-laplacian-isotropy.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)

## Утверждение

В статическом поле упругой деформации $\varepsilon(R)$ ([20a](20a-gravity-elastic-regge-einstein.md)) пространственная деформация $h_{ij}^{(\mathrm{static})}(R)$ в точности равна по модулю временно́й задержке такта $h_{00}(R) = -2\varepsilon(R)$, откуда постньютоновский параметр равен $\gamma_{\mathrm{PPN}} = 1$, а полный угол гравитационного отклонения света равен:

$$
\theta_{\mathrm{def}} = (1 + \gamma_{\mathrm{PPN}})\,\frac{2GM}{c^2 b} = \frac{d_{\mathrm{in}}(\square)\,GM}{c^2 b} = \frac{4GM}{c^2 b}.
$$

## Доказательство (`Text`): [Текстовое доказательство gamma_PPN = 1 и отклонения света](../proofs/20b-gravity-ppn-gamma-1-light-deflection-text.md)

*Источник:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

Двенадцать единичных направлений оболочки $O_2(3)$ распадаются на три четвёрки вида $(\pm 1, \pm 1, 0)/\sqrt{2}$, $(\pm 1, 0, \pm 1)/\sqrt{2}$, $(0, \pm 1, \pm 1)/\sqrt{2}$. Для диагональных компонент ($i = j$) ненулевой вклад вносят $8$ векторов с $\hat e_i^2 = 1/2$, а для недиагональных ($i \ne j$) суммы знаков попарно сокращаются, что даёт точное тензорное тождество:

$$
\sum_{e \in O_2(3)} (\hat e)_i(\hat e)_j = 4\,\delta_{ij} = \frac{|O_2(3)|}{d}\,\delta_{ij} = d_{\mathrm{in}}(\square)\,\delta_{ij}.
$$

Для статического сферически-симметричного профиля деформации $\varepsilon_e = \varepsilon(R) = GM / (c^2 R)$ усреднённый по звезде пространственный тензор метрического возмущения равен:

$$
h_{ij}^{(\mathrm{static})}(R) = \frac{2d}{|O_2(3)|}\sum_{e \in O_2(3)} \varepsilon_e\,(\hat e)_i(\hat e)_j = \frac{6}{12}\cdot 4\,\varepsilon(R)\,\delta_{ij} = +2\varepsilon(R)\,\delta_{ij}.
$$

Сравнивая радиальную компоненту $h_{rr}(R) = +2\varepsilon(R)$ с временно́й задержкой такта $h_{00}(R) = -2\varepsilon(R)$, получаем $\gamma_{\mathrm{PPN}} = h_{rr} / |h_{00}| = 1$.

Полный угол отклонения нулевого луча в полученной изотропной слабой метрике вычислен в задаче [эйконального интеграла отклонения света](../problems/eikonal-light-deflection-integral.md) и при $\gamma_{\mathrm{PPN}} = 1$ даёт точное эйнштейновское значение:

$$
\theta_{\mathrm{def}} = (1 + \gamma_{\mathrm{PPN}})\,\frac{2GM}{c^2 b} = \frac{d_{\mathrm{in}}(\square)\,GM}{c^2 b} = \frac{4GM}{c^2 b}.
$$

## Следствия (где используется)

- [2026-12-20: Гравитация Редже, две поляризации (+, x) и гало 16/3 без тёмной материи](../diary/2026-12-20-10-gravity-gw-polarizations-and-halo.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [20. Лемма: нулевой след безмассовой упругой волны Tr(h^wave) = 0](20-incompressible-traceless-wave-lemma.md) | [20d. Отсутствие вакуумной катастрофы (Lambda_M = 0) и горизонтная кривизна пузыря](20d-vacuum-catastrophe-cancellation-and-horizon-lambda.md) →
