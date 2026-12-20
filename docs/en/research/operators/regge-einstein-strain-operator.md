# Оператор упругой деформации и дискретной кривизны Редже–Эйнштейна

!!! info "OKF / OSN Passport"
    - **Type:** `Operator` (`Operator`) · **Domain:** `gravity` · **Sort:** `M|T` · **Status:** `stable` · **Language:** `ru-RU`
    - **Signature:** `C^1(Lambda_FCC) -> Sym^2(R^3) x C^2(K_3)`
    - **Files:** [`lean/MtCarrier/MechanicsElasticity.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MechanicsElasticity.lean) · [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

## Prerequisites

- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](../definitions/two-sorted-maltsev-model.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](../claims/09a-a5-vacuum-floor.md)
- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](../claims/17a-c13-clique-atlas-k4-k5.md)

**Оператор упругой деформации и дискретной кривизны Редже–Эйнштейна** переводит поле относительной рёберной деформации плотности океана $\varepsilon_e = (\rho_e - \rho_{\mathrm{vac}})/\rho_{\mathrm{vac}}$ ([09a](../claims/09a-a5-vacuum-floor.md "")) на звезде $O_2(3)$ и треугольных кликах $K_3$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md "")) в симметричный тензор деформации и угловой дефицит кривизны.


## Двухступенчатое действие в сорте $\mathcal{M}$ и предел $\mathcal{T}$

1.  **Звёздный тензор упругой деформации $h_{ij}$ на $O_2(3)$:** по $12$ направлениям $\mathbf{e} \in O_2(3)$ формирует симметричный $3 \times 3$ тензор ($h_{ij} = h_{ji}$, $6 = |\square|$ компонент):
   
       $$
       h_{ij}(x) := \frac{1}{4} \sum_{\mathbf{e} \in O_2(3)} \varepsilon_{x,\,x+\mathbf{e}}\, e_i e_j.
       $$
2.  **Оператор углового дефицита Редже на кликах $K_3$:** линейная вариация внутренних углов треугольной грани $f = (a, b, c) \in K_3$ с длинами рёбер $\ell_e = \ell_P(1 + \varepsilon_e)$ задаёт дефицит угла $\delta_c$ вокруг ребра $c$:
   
       $$
       \Delta\theta_f^{(c)}(\varepsilon) = \frac{\kappa^2}{\kappa_{\mathrm{hex}}}\bigl(2\varepsilon_c - \varepsilon_a - \varepsilon_b\bigr), \qquad
       \delta_c(\varepsilon) = 2\pi - \sum_{f \ni c} \left(\frac{\pi}{3} + \Delta\theta_f^{(c)}(\varepsilon)\right).
       $$
3.  **Проекция в сорт $\mathcal{T}$:** под действием макроосреднения вариация суммы $\sum_c \ell_c \delta_c$ по деформациям рёбер переходит в дифференциальный оператор Эйнштейна $G_{\mu\nu} = R_{\mu\nu} - \frac{1}{2} R g_{\mu\nu}$.

## Dependents

- [Гравитация как упругая деформация океана и дискретный тензор Эйнштейна](../claims/20a-gravity-elastic-regge-einstein.md)

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
