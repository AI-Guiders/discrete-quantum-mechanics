# Вывод закона сохранения момента импульса из изотропии O_2(3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Закон сохранения момента импульса](../claims/21c-conservation-of-angular-momentum.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/05-matter.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/05-matter.tex)

На микроуровне $\mathcal{M}$ дискретная геометрия $O_2(3)$ инвариантна относительно конечной группы октаэдра $O_h$, а внутренний спинорный регистр ([16a](../claims/16a-floor0-energy-ladder-ne.md "")) несёт представление $\mathrm{SU}(2)$ с полуцелым собственным моментом $S_z = \pm\frac{1}{2}\hbar$. Для замкнутого вращения вокруг оси симметрии оболочки проекция орбитального момента на дискретном шаге квантуется кратно естественному масштабу $L_0$:


$$
L_z \in L_0\cdot\mathbb{Z}.
$$


В макропределе сорта $\mathcal{T}$ ($\chi \ll 1$) изотропия второго момента оболочки $O_2(3)$ ([07](../claims/07-cuboctahedron-laplacian-isotropy.md ""), [12d](../claims/12d-a12-macro-isotropy.md "")) делает макроскопический тензор напряжений $\sigma_{ij}$ симметричным:


$$
\sigma_{ij} = \sigma_{ji}.
$$


Умножая уравнение баланса импульса $\partial_t \pi_j + \partial_k \sigma_{jk} = 0$ ([21b](../claims/21b-conservation-of-momentum.md "")) на антисимметричный тензор Леви-Чивиты $\varepsilon_{ijk} x_j$ и интегрируя по замкнутому объёму $V$ без потоков на границе, получаем:


$$
\frac{\mathrm{d}}{\mathrm{d}t}\int_V \varepsilon_{ijk} x_j \pi_k\,\mathrm{d}^3 x = \int_V \varepsilon_{ijk}\,\sigma_{jk}\,\mathrm{d}^3 x = 0,
$$


поскольку свёртка антисимметричного $\varepsilon_{ijk}$ с симметричным $\sigma_{jk}$ тождественно равна нулю. С учётом спиновой плотности $\mathbf{s}$ полный момент $\mathbf{J}$ сохраняется.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
