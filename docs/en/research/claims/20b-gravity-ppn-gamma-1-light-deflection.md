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

1. На единичных направлениях $\hat e$ $12$-вершинной оболочки кубооктаэдра $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md), [07](../claims/07-cuboctahedron-laplacian-isotropy.md)) выполняется точное изотропное тензорное тождество:

    $$
    \sum_{e \in O_2(3)} (\hat e)_i(\hat e)_j = \frac{|O_2(3)|}{d}\,\delta_{ij} = \frac{12}{3}\,\delta_{ij} = d_{\mathrm{in}}(\square)\,\delta_{ij} = 4\,\delta_{ij}.
    $$

2. Подстановка статического изотропного профиля $\varepsilon_e = \varepsilon(R)$ в усреднённый по звезде тензор деформации даёт:

    $$
    h_{ij}^{(\mathrm{static})}(R) = \frac{2d}{|O_2(3)|}\sum_{e \in O_2(3)} \varepsilon_e\,(\hat e)_i(\hat e)_j = \frac{6}{12}\cdot 4\,\varepsilon(R)\,\delta_{ij} = +2\varepsilon(R)\,\delta_{ij}.
    $$

3. Поскольку временно́е замедление такта равно $h_{00}(R) = -2\varepsilon(R)$, их отношение даёт $\gamma_{\mathrm{PPN}} = h_{rr}/|h_{00}| = 1$, а множитель $(1 + \gamma_{\mathrm{PPN}}) \cdot 2 = 4 = d_{\mathrm{in}}(\square)$ даёт точный эйнштейновский угол отклонения $4GM/(c^2 b)$.

## Следствия (где используется)

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [20a. Гравитация как упругая деформация океана и дискретный тензор Эйнштейна](20a-gravity-elastic-regge-einstein.md) | [20c. Две поперечные поляризации гравитационных волн (+, x)](20c-gravitational-waves-two-polarizations.md) →
