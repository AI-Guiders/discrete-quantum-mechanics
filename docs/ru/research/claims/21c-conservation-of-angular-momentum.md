# Закон сохранения момента импульса

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `59/188` · **Язык:** `ru-RU`

## Предпосылки

- [Изотропия второго момента и сцепление четвёртого момента на O_2(3)](07-cuboctahedron-laplacian-isotropy.md)
- [Теорема A12: макроизотропия дискретного лапласиана](12d-a12-macro-isotropy.md)
- [Два внутренних регистра занятой ячейки (b = 1) и лестница энергии n_E = floor(|Phi| / 41)](16a-floor0-energy-ladder-ne.md)
- [Закон сохранения импульса](21b-conservation-of-momentum.md)

## Утверждение

Из $O_h$-симметрии оболочки $O_2(3)$, $\mathrm{SO}(3)$-изотропии её второго момента ([07](07-cuboctahedron-laplacian-isotropy.md ""), [12d](12d-a12-macro-isotropy.md "")) и наличия внутреннего спинорного регистра $\mathrm{SU}(2)$ ([16a](16a-floor0-energy-ladder-ne.md "")) следует сохранение полного момента импульса $\mathbf{J} = \mathbf{L} + \mathbf{S}$:


1.  в сорте $\mathcal{M}$ проекция дискретного момента квантуется на естественном масштабе $L_0$:
   
       $$
       L_z \in L_0\cdot\mathbb{Z} \quad (\text{с полуцелым вкладом } S_z = \pm\tfrac{1}{2}\hbar\text{ на }\mathrm{SU}(2)\text{-регистре});
       $$
2.  в макропределе сорта $\mathcal{T}$ для замкнутой системы симметрия тензора напряжений ($\sigma_{ij} = \sigma_{ji}$) обеспечивает точное сохранение полного момента импульса:
   
       $$
       \frac{\mathrm{d}}{\mathrm{d}t}\int_V \bigl(\mathbf{r} \times \boldsymbol{\pi} + \mathbf{s}\bigr)\,\mathrm{d}^3 x = \mathbf{0}.
       $$

## Доказательство (`Text`): [Вывод закона сохранения момента импульса из изотропии O_2(3)](../proofs/21c-conservation-of-angular-momentum-text.md)

*Источник:* [`book/sources/chapters/05-matter.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/05-matter.tex)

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

## Следствия

- [Дискретная теорема Нётер на решётке O_2(3) x Z_512](21d-discrete-noether-theorem.md)
- [Классическая (ньютоновская) механика](../theories/classical-mechanics-newton.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
