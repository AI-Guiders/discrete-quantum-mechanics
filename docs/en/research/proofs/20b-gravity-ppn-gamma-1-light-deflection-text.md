# Текстовое доказательство gamma_PPN = 1 и отклонения света

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `gravity` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [20b. Равенство gamma_PPN = 1 и отклонение света из тензорного тождества O_2(3)](../claims/20b-gravity-ppn-gamma-1-light-deflection.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1. На единичных направлениях $\hat e$ $12$-вершинной оболочки кубооктаэдра $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md), [07](../claims/07-cuboctahedron-laplacian-isotropy.md)) выполняется точное изотропное тензорное тождество:

    $$
    \sum_{e \in O_2(3)} (\hat e)_i(\hat e)_j = \frac{|O_2(3)|}{d}\,\delta_{ij} = \frac{12}{3}\,\delta_{ij} = d_{\mathrm{in}}(\square)\,\delta_{ij} = 4\,\delta_{ij}.
    $$

2. Подстановка статического изотропного профиля $\varepsilon_e = \varepsilon(R)$ в усреднённый по звезде тензор деформации даёт:

    $$
    h_{ij}^{(\mathrm{static})}(R) = \frac{2d}{|O_2(3)|}\sum_{e \in O_2(3)} \varepsilon_e\,(\hat e)_i(\hat e)_j = \frac{6}{12}\cdot 4\,\varepsilon(R)\,\delta_{ij} = +2\varepsilon(R)\,\delta_{ij}.
    $$

3. Поскольку временно́е замедление такта равно $h_{00}(R) = -2\varepsilon(R)$, их отношение даёт $\gamma_{\mathrm{PPN}} = h_{rr}/|h_{00}| = 1$, а множитель $(1 + \gamma_{\mathrm{PPN}}) \cdot 2 = 4 = d_{\mathrm{in}}(\square)$ даёт точный эйнштейновский угол отклонения $4GM/(c^2 b)$.
