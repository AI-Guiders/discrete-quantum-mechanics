# Световой конус

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Definition` (`Definition`) · **Домен:** `quantum-dynamics` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Wikidata / Справочники:** [световой конус (`Q1137903`)](https://www.wikidata.org/wiki/Q1137903) · [MathWorld](https://mathworld.wolfram.com/LightCone.html) · [nLab](https://ncatlab.org/nlab/show/light%20cone)

## Предпосылки (сгенерировано из `depends_on`)

- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](two-sorted-maltsev-model.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](cuboctahedron-o2-3.md)

Физический объект один — область причинного влияния события $(x, t_0)$ на остальные события. В двусортной математической модели $\mathfrak{A} = \langle \mathcal{M},\ \mathcal{T};\ \pi_{\mathcal{M}\to\mathcal{T}},\ \iota_{\mathcal{T}\to\mathcal{M}} \rangle$ ([02a](../definitions/two-sorted-maltsev-model.md)) он представляется в двух сортах:

## 1. В дискретном сорте $\mathcal{M}$

Для шага эволюции по координационной оболочке $O_2(3)$ ([06](../definitions/cuboctahedron-o2-3.md)) за $t \ge 0$ тактов множество узлов $y$, достижимых из $x$, задаётся графовой метрикой $d_{\mathrm{FCC}}$:

$$
\mathcal{C}_{\mathcal{M}}(x, t) = \bigl\{\, y \in \Lambda_{\mathrm{FCC}} \;\big|\; d_{\mathrm{FCC}}(x, y) \le t \,\bigr\}.
$$

Здесь $d_{\mathrm{FCC}}(x, y)$ — минимальное число двухосевых рёбер $\mathbf{e} \in O_2(3)$ между $x$ и $y$; фронт распространяется со скоростью $1\text{ ребро/такт}$.

## 2. В сорте макроприбора $\mathcal{T}$

При рациональной проекции $\pi_{\mathcal{M}\to\mathcal{T}}$ на шкалу макроприбора с характерной скоростью сигнала $c_0 = \Delta x / \Delta t$ дискретная оболочка переходит в классический световой конус:

$$
\mathcal{C}_{\mathcal{T}}(\mathbf{x}, t) = \bigl\{\, \mathbf{y} \in \mathcal{T} \;\big|\; \|\mathbf{y} - \mathbf{x}\|_2 \le c_0\, t \,\bigr\}.
$$

Различие между $d_{\mathrm{FCC}}(x, y) \le t$ и $\|\mathbf{y} - \mathbf{x}\|_2 \le c_0 t$ — не два разных физических явления, а микро- и макроописание одного и того же причинного конуса в $\langle \mathcal{M}, \mathcal{T} \rangle$.

## Следствия (где используется)

- [08a. Теорема A1: каузальность одношаговой эволюции на O_2(3)](../claims/08a-a1-causality.md)
