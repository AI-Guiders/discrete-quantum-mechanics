# Дискретный оператор Лапласа Delta_{O_2}

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Operator` (`Operator`) · **Домен:** `lattice-geometry` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Сигнатура:** `F(Lambda_FCC) -> F(Lambda_FCC)`
    - **Lean 4:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Wikidata / Справочники:** [дискретный оператор Лапласа (`Q451881`)](https://www.wikidata.org/wiki/Q451881)

## Предпосылки (сгенерировано из `depends_on`)

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [07. Изотропия второго момента и сцепление четвёртого момента на O_2(3)](../claims/07-cuboctahedron-laplacian-isotropy.md)
- [Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)](coboundary-operators.md)

**Дискретный оператор Лапласа $\Delta_{O_2}$** — линейный самосопряжённый разностный оператор второго порядка на функциях $f : \Lambda_{\mathrm{FCC}} \to \mathbb{Z}$, усредняющий приращения по всем $12$ направлениям координационной оболочки $O_2(3)$:

$$
(\Delta_{O_2} f)(x) = \frac{1}{|O_2(3)|} \sum_{\mathbf{e} \in O_2(3)} \bigl(f(x + \mathbf{e}) - f(x)\bigr) = \frac{1}{12} \sum_{\mathbf{e} \in O_2(3)} (d_0 f)_{x,\,x+\mathbf{e}}.
$$

В силу изотропии второго момента оболочки $O_2(3)$ ([07](../claims/07-cuboctahedron-laplacian-isotropy.md)) в сорте макроприбора $\mathcal{T}$ оператор $\Delta_{O_2}$ переходит в изотропный оператор Лапласа $\nabla^2 = \partial_x^2 + \partial_y^2 + \partial_z^2$ без кубической анизотропии.
