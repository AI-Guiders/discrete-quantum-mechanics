# Спинор (сорт T)

!!! info "OKF / OSN Passport"
    - **Type:** `Definition` (`Definition`) · **Domain:** `quantum-dynamics` · **Sort:** `T` · **Status:** `stable` · **Language:** `ru-RU`
    - **File:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Entity:** [Спинор](../entities/spinor.md)
    - **Paired sort (M):** [Спинор (сорт M)](spinor-m.md)
    - **Wikidata / References:** [спинор (`Q604907`)](https://www.wikidata.org/wiki/Q604907) · [MathWorld](https://mathworld.wolfram.com/Spinor.html) · [EoM](https://encyclopediaofmath.org/wiki/Spinor)

## Prerequisites

- [Спинор (сорт M)](spinor-m.md)
- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](two-sorted-maltsev-model.md)
- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)

**Спинор в сорте $\mathcal{T}$** — элемент пространства фундаментального двузначного представления группы $\mathrm{Spin}(3) \cong \mathrm{SU}(2)$, дважды накрывающей $\mathrm{SO}(3)$ (меняющий знак при повороте на $2\pi$ и возвращающийся к исходному при $4\pi$).


При проекции $\pi_{\mathcal{M}\to\mathcal{T}}$ пара полярных дорожек $\psi_{\mathcal{M}}$ отображается в двухкомпонентный комплексный спинор Паули:


$$
\psi_{\mathcal{T}} = \begin{pmatrix} \psi_0 \\ \psi_1 \end{pmatrix} \in \mathbb{C}^2, \qquad \psi_c = \mu_c \exp\!\left(i\,\frac{2\pi \varphi_c}{512}\right),
$$


с сохранением квадратичной нормы $\|\psi_{\mathcal{T}}\|_2^2 = \mu_0^2 + \mu_1^2$ и относительной фазы.


Прообраз в дискретном сорте $\mathcal{M}$: [Спинор (сорт $\mathcal{M}$)](spinor-m.md "").

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
