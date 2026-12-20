# Световой конус (сорт M)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Definition` (`Definition`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Файл:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Сущность:** [Световой конус](../entities/light-cone.md)
    - **Парный сорт (T):** [Световой конус (сорт T)](light-cone-t.md)

## Предпосылки

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](cuboctahedron-o2-3.md)

**Световой конус в сорте $\mathcal{M}$** — множество событий дискретного пространства-времени $\Lambda_{\mathrm{FCC}} \times \mathbb{Z}$, причинно достижимых из $(x_0, t_0)$ при элементарном шаге в $1$ ребро координационной оболочки $O_2(3)$ ([определение](cuboctahedron-o2-3.md "")) за такт:


$$
\mathcal{C}^\pm_{\mathcal{M}}(x_0, t_0) = \bigl\{\, (x, t) \in \Lambda_{\mathrm{FCC}} \times \mathbb{Z} \;\big|\; \pm(t - t_0) \ge 0,\;\; d_{\mathrm{FCC}}(x_0, x) \le |t - t_0| \,\bigr\},
$$


где $d_{\mathrm{FCC}}$ — метрика Кэли на ГЦК-решётке с порождающим множеством $O_2(3)$:


$$
d_{\mathrm{FCC}}(x_0, x) = \max\!\left(\|x - x_0\|_\infty,\; \frac{1}{2}\|x - x_0\|_1\right).
$$


Замкнутый шар радиуса $t$ в этой метрике — кубооктаэдр размера $t$, а граница $d_{\mathrm{FCC}}(x_0, x) = |t - t_0|$ задаёт фронт сигнала ($c_0 = 1\text{ ребро/такт}$).


Проекция в сорт макроприбора: [Световой конус (сорт $\mathcal{T}$)](light-cone-t.md "").

## Следствия

- [Теорема A1: каузальность одношаговой эволюции на O_2(3)](../claims/08a-a1-causality.md)
- [Световой конус (сорт T)](light-cone-t.md)
- [Мировая линия (сорт M)](world-line-m.md)

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
