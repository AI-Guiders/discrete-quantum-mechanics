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

1. **Тензорное тождество кубооктаэдра $O_2(3)$:** $12$ единичных направлений оболочки $O_2(3)$ распадаются на три четвёрки вида $(\pm 1, \pm 1, 0)/\sqrt{2}$, $(\pm 1, 0, \pm 1)/\sqrt{2}$, $(0, \pm 1, \pm 1)/\sqrt{2}$. Для диагональных компонент ($i = j$) ненулевой вклад вносят $8$ векторов с $\hat e_i^2 = 1/2$, а для недиагональных ($i \ne j$) $4$ вектора дают знаки $(+1, -1, -1, +1)/2$, сумма которых равна $0$:

    $$
    \sum_{e \in O_2(3)} (\hat e)_i(\hat e)_j = 4\,\delta_{ij} = \frac{|O_2(3)|}{d}\,\delta_{ij} = d_{\mathrm{in}}(\square)\,\delta_{ij}.
    $$

2. **Равенство пространственной деформации и задержки такта ($\gamma_{\mathrm{PPN}} = 1$):** для статического сферически-симметричного профиля продольной деформации $\varepsilon_e = \varepsilon(R) = GM / (c^2 R)$ усреднённый по звезде пространственный тензор метрического возмущения равен:

    $$
    h_{ij}^{(\mathrm{static})}(R) = \frac{2d}{|O_2(3)|}\sum_{e \in O_2(3)} \varepsilon_e\,(\hat e)_i(\hat e)_j = \frac{6}{12}\cdot 4\,\varepsilon(R)\,\delta_{ij} = +2\varepsilon(R)\,\delta_{ij}.
    $$

    Сравнивая радиальную компоненту $h_{rr}(R) = +2\varepsilon(R)$ с временно́й задержкой такта $h_{00}(R) = -2\varepsilon(R)$ в метрике $\mathrm{d}s^2 = -(1 + h_{00})c^2\mathrm{d}t^2 + (1 + h_{rr})\mathrm{d}\mathbf{x}^2$, получаем постньютоновский параметр $\gamma_{\mathrm{PPN}} = h_{rr} / |h_{00}| = 1$.
3. **Интеграл отклонения света:** в изотропной слабой метрике эффективный показатель преломления для нулевого луча ($\mathrm{d}s^2 = 0$) равен

    $$
    n(r) = \sqrt{\frac{1 + h_{rr}(r)}{1 + h_{00}(r)}} \simeq 1 + \frac{1}{2}\bigl(h_{rr}(r) - h_{00}(r)\bigr) = 1 + (1 + \gamma_{\mathrm{PPN}})\,\frac{GM}{c^2 r}.
    $$

    Интегрирование поперечного градиента $\partial n / \partial b$ вдоль прямого прицельного луча $r(z) = \sqrt{b^2 + z^2}$ даёт угол отклонения:

    $$
    \theta_{\mathrm{def}} = \int_{-\infty}^{+\infty} \frac{\partial n}{\partial b}\,\mathrm{d}z = (1 + \gamma_{\mathrm{PPN}})\,\frac{GM}{c^2}\int_{-\infty}^{+\infty} \frac{b\,\mathrm{d}z}{(b^2 + z^2)^{3/2}} = (1 + \gamma_{\mathrm{PPN}})\,\frac{2GM}{c^2 b} = \frac{d_{\mathrm{in}}(\square)\,GM}{c^2 b} = \frac{4GM}{c^2 b}.
    $$

## Следствия (где используется)

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [20. Лемма: нулевой след безмассовой упругой волны Tr(h^wave) = 0](20-incompressible-traceless-wave-lemma.md) | [20d. Отсутствие вакуумной катастрофы (Lambda_M = 0) и горизонтная кривизна пузыря](20d-vacuum-catastrophe-cancellation-and-horizon-lambda.md) →
