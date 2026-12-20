# Сопряжённые кограничные операторы d_0^dagger, d_1^dagger (кодифференциалы)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Operator` (`Operator`) · **Домен:** `electrodynamics` · **Сорт:** `M|T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Сигнатура:** `C^{k+1} -> C^k (k = 0, 1)`
    - **Файлы:** [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean) · [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки

- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](../definitions/two-sorted-maltsev-model.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)](coboundary-operators.md)

**Сопряжённые кограничные операторы (кодифференциалы) $d_k^\dagger : C^{k+1}(\Lambda_{\mathrm{FCC}}) \to C^k(\Lambda_{\mathrm{FCC}})$** — линейные целочисленные операторы, формально сопряжённые к кограницам $d_0, d_1$ ([операторы $d_k$](coboundary-operators.md "")) относительно стандартного $\ell^2$-скалярного произведения коцепей на решётке $\Lambda_{\mathrm{FCC}}$.


## Определение по размерностям

1.  **$d_0^\dagger : C^1 \to C^0$ (дискретная минус-дивергенция по звезде узла):** для $1$-коцепи $E_e$ на ориентированных рёбрах и вершины $x \in \Lambda_{\mathrm{FCC}}$:
   
       $$
       (d_0^\dagger E)_x = -\operatorname{div}_{\mathrm{disc}}(E)_x = \sum_{e=(y \to x)} E_e - \sum_{e=(x \to y)} E_e.
       $$
2.  **$d_1^\dagger : C^2 \to C^1$ (дискретный сопряжённый ротор по когранице ребра):** для $2$-коцепи потока $B_f$ на плакетах и ориентированного ребра $e$:
   
       $$
       (d_1^\dagger B)_e = \operatorname{curl}_{\mathrm{disc}}(B)_e = \sum_{f \,:\, e \in \partial f} \sigma(f, e)\, B_f,
       $$
   
       где $\sigma(f, e) \in \{-1, +1\}$ — индекс согласования ориентации ребра $e$ с границей плакета $\partial f$.
3.  **Тождественная нильпотентность:** двойственность к $d_1 \circ d_0 = 0$ порождает точное тождество сохранения заряда на любой конфигурации без дополнительных уравнений связи:
   
       $$
       d_0^\dagger \circ d_1^\dagger = 0.
       $$


В сорте макроприбора $\mathcal{T}$ ([двусортная модель](../definitions/two-sorted-maltsev-model.md "")) пара $(d_0^\dagger, d_1^\dagger)$ переходит в континуальные операторы $(-\nabla\cdot, \nabla\times)$ второй пары уравнений Максвелла.

## Следствия

- [Вторая пара Максвелла как тождество скачков ветви k_e и n_f](../claims/12f-discrete-ampere-gauss-electric.md)
- [Тождественное сохранение вихревого заряда без внешних источников](../claims/12g-discrete-charge-conservation.md)

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
