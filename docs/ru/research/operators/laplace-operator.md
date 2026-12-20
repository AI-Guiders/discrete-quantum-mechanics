# Оператор Лапласа (Delta_{O_2} / nabla^2)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Operator` (`Operator`) · **Домен:** `lattice-geometry` · **Сорт:** `M|T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Сигнатура:** `F -> F`
    - **Файлы:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean) · [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Wikidata / Справочники:** [оператор Лапласа (`Q203484`)](https://www.wikidata.org/wiki/Q203484) · [MathWorld](https://mathworld.wolfram.com/Laplacian.html) · [EoM](https://encyclopediaofmath.org/wiki/Laplace_operator) · [ProofWiki](https://proofwiki.org/wiki/Definition:Laplacian) · [nLab](<https://ncatlab.org/nlab/show/Laplace operator>) · [БРЭ](https://old.bigenc.ru/text/operator-laplasa-8b92b1)

## Предпосылки

- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](../definitions/two-sorted-maltsev-model.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Изотропия второго момента и сцепление четвёртого момента на O_2(3)](../claims/07-cuboctahedron-laplacian-isotropy.md)
- [Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)](coboundary-operators.md)

**Оператор Лапласа** — линейный самосопряжённый изотропный оператор второго порядка (дивергенция градиента $\operatorname{div}\operatorname{grad}$), измеряющий отклонение значения скалярного поля в точке от его среднего по малой изотропной окрестности.


В двусортной математической модели $\langle \mathcal{M}, \mathcal{T} \rangle$ ([определение](../definitions/two-sorted-maltsev-model.md "")) это один и тот же оператор, имеющий две формы записи в зависимости от сорта:


## 1. В дискретном сорте $\mathcal{M}$

На ГЦК-решётке $\Lambda_{\mathrm{FCC}}$ по $12$ направлениям координационной оболочки $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md "")):


$$
(\Delta_{O_2} f)(x) = \frac{1}{|O_2(3)|} \sum_{\mathbf{e} \in O_2(3)} \bigl(f(x + \mathbf{e}) - f(x)\bigr) = \frac{1}{12} \sum_{\mathbf{e} \in O_2(3)} (d_0 f)_{x,\,x+\mathbf{e}}.
$$


## 2. В сорте макроприбора $\mathcal{T}$

В силу изотропии второго момента оболочки $O_2(3)$ ([07](../claims/07-cuboctahedron-laplacian-isotropy.md "")) при проекции $\pi_{\mathcal{M}\to\mathcal{T}}$ оператор принимает стандартную континуальную форму записи без кубической анизотропии:


$$
\nabla^2 f(\mathbf{x}) = \Delta f(\mathbf{x}) = \frac{\partial^2 f}{\partial x_1^2} + \frac{\partial^2 f}{\partial x_2^2} + \frac{\partial^2 f}{\partial x_3^2}.
$$

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
