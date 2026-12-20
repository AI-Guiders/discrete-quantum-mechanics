# Четырёхканальный нильпотентный каскадный оператор M_chan = I_4 + N_nil

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Operator` (`Operator`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Сигнатура:** `Q^4 -> Q^4 (N_nil^3 = 0)`
    - **Файлы:** [`lean/MtCarrier/HardwarePhotovoltaics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HardwarePhotovoltaics.lean) · [`lean/Constructive/LogicCohomology.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/LogicCohomology.lean)

## Предпосылки

- [Гранецентрированная кубическая решётка Lambda_FCC](../definitions/fcc-lattice.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)

**Каскадный оператор межсферного переноса $M_{\mathrm{chan}}$** отображает вектор заселённостей четырёх симметрийных каналов $\mathbf{n}_k = (n_V, n_E, n_\square, n_\triangle)$ на $k$-й координационной сфере $S_k$ решётки $\Lambda_{\mathrm{FCC}}$ ([определение $O_2(3)$](../definitions/cuboctahedron-o2-3.md "")) в вектор $\mathbf{n}_{k+1} = \mathbf{n}_k M_{\mathrm{chan}}$ на сфере $S_{k+1}$.


## Нильпотентное разложение и точное обращение

1.  **Строго верхнетреугольный генератор $N_{\mathrm{nil}} := M_{\mathrm{chan}} - I_4$:** нормировка целочисленной матрицы ветвления $T_{\mathrm{cascade}}$ на входные степени $d_{\mathrm{in}} = (1, 2, 4, 3)$ ($\det T_{\mathrm{cascade}} = 24$) выделяет нильпотентную матрицу индекса $d = 3$ с правилом запрета прямого перехода $V \to \triangle$ ($(N_{\mathrm{nil}})_{V,\triangle} = 0$):
   
       $$
       N_{\mathrm{nil}} =
       \begin{pmatrix}
       0 & 2 & \tfrac{1}{2} & 0 \\
       0 & 0 & \tfrac{1}{2} & \tfrac{1}{3} \\
       0 & 0 & 0 & 0 \\
       0 & 0 & 0 & 0
       \end{pmatrix}, \qquad
       N_{\mathrm{nil}}^2 =
       \begin{pmatrix}
       0 & 0 & 1 & \tfrac{2}{3} \\
       0 & 0 & 0 & 0 \\
       0 & 0 & 0 & 0 \\
       0 & 0 & 0 & 0
       \end{pmatrix}, \qquad
       N_{\mathrm{nil}}^3 = 0.
       $$
2.  **Точная прямая и обратная эволюция на $m$ сфер:** обрыв биномиального ряда на квадратичном слагаемом даёт замкнутые полиномиальные формулы прямого переноса и томографического восстановления источника (`nilpotentTomographInverse24xOp`) без численного обращения матриц:
   
       $$
       M_{\mathrm{chan}}^{m} = I_4 + m\,N_{\mathrm{nil}} + \frac{m(m - 1)}{2}\,N_{\mathrm{nil}}^2, \qquad
       M_{\mathrm{chan}}^{-m} = I_4 - m\,N_{\mathrm{nil}} + \frac{m(m + 1)}{2}\,N_{\mathrm{nil}}^2.
       $$

## Следствия

- [Матричный комплекс когомологий де Рама и обращение нильпотентных матриц](../claims/26g-de-rham-cohomology-and-nilpotent-inversion.md)
- [Четыре канала кубооктаэдра на сферах S_k ГЦК и правила отбора](../claims/fcc-four-channels-and-selection-rules.md)

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
