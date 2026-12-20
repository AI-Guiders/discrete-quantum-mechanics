# Уравнения Максвелла

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Entity` (`Equation`) · **Домен:** `electrodynamics` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Представление в сорте M:** [Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)](../operators/coboundary-operators.md)
    - **Представление в сорте T:** [Вторая пара Максвелла как тождество скачков ветви k_e и n_f](../claims/12f-discrete-ampere-gauss-electric.md)
    - **Wikidata / Справочники:** [уравнения Максвелла (`Q51501`)](https://www.wikidata.org/wiki/Q51501) · [MathWorld](https://mathworld.wolfram.com/MaxwellsEquations.html) · [EoM](https://encyclopediaofmath.org/wiki/Maxwell_equations) · [ProofWiki](https://proofwiki.org/wiki/Maxwell's_Equations) · [nLab](<https://ncatlab.org/nlab/show/Maxwell's equations>) · [БРЭ](https://old.bigenc.ru/text/uravneniia-maksvella-b11784)

## Предпосылки

- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](../definitions/two-sorted-maltsev-model.md)

**Уравнения Максвелла** — фундаментальные уравнения электромагнитного поля, которые в сорте $\mathcal{M}$ реализуются как точные тождества коцепного комплекса де Рама ($d_1 d_0 = 0$, $d_2 d_1 = 0$) на $\Lambda_{\mathrm{FCC}}$ со сдвинутым делением на $512$ ([закон Фарадея](../claims/12e-discrete-faraday-law.md ""), [вторая пара](../claims/12f-discrete-ampere-gauss-electric.md "")), а в сорте $\mathcal{T}$ проецируются в непрерывные уравнения $\nabla\cdot\mathbf{B}=0$, $\nabla\times\mathbf{E}=-\partial_t\mathbf{B}$ и уравнения Ампера–Гаусса.

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
