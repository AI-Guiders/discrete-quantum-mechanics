# Тождественный нуль вакуумной кривизны в сорте M (Lambda_M = 0)

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Proposition`) · **Domain:** `gravity` · **Sort:** `M` · **Status:** `stable` · **DAG order:** `186/202` · **Language:** `ru-RU`

## Prerequisites

- [Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](09a-a5-vacuum-floor.md)

В однородном кипящем океане с плотностью вакуумного пола $\rho_e = \rho_{\mathrm{vac}}$ ($A_5$, [вакуумный пол](09a-a5-vacuum-floor.md)) относительная деформация $\varepsilon_e = 0$ и дефицит угла Редже на каждой грани тождественно равны нулю, откуда собственная космологическая постоянная сорта $\mathcal{M}$ строго равна нулю:

$$
\Lambda_{\mathcal{M}} \equiv 0.
$$

## Proof (`Text`): [Вывод нулевой вакуумной кривизны Lambda_M = 0](../proofs/vacuum-curvature-cancellation-lambda-m-text.md)

*Source:* [`docs/ru/making-of/vol2-floors/ch02.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol2-floors/ch02.md)

1.  **Однородный фон (пола $A_5$):** в отсутствие возбуждений и градиентов плотности все рёбра решётки $O_2(3)$ несут одну и ту же вакуумную плотность $\rho_e \equiv \rho_{\mathrm{vac}} > 0$.

2.  **Зануление относительной деформации:** эффективная относительная деформация каждого ребра определяется отклонением от вакуумного фона:
    $$\varepsilon_e = \frac{\rho_e - \rho_{\mathrm{vac}}}{\rho_{\mathrm{vac}}} = \frac{\rho_{\mathrm{vac}} - \rho_{\mathrm{vac}}}{\rho_{\mathrm{vac}}} = 0.$$

3.  **Зануление дефицита угла Редже:** при $\varepsilon_e \equiv 0$ все эффективные длины рёбер равны базовому шагу $a$, поэтому локальная симметрия плоского замощения не нарушена: сумма двугранных углов вокруг каждого ребра/вершины (шарнира $c$) в точности равна полному углу $2\pi$, т. е.
    $$\delta_c = 2\pi - \sum_{f \ni c} \theta_{c, f} = 0.$$

4.  **Следствие:** поскольку дискретный вклад космологической постоянной $\Lambda_{\mathcal{M}}$ пропорционален плотности дефицита угла $\delta_c$, ненулевой однородный вакуумный пол $\rho_{\mathrm{vac}}$ не порождает кривизны и даёт $\Lambda_{\mathcal{M}} \equiv 0$ (гравитируют только *отклонения* от фона $\rho_e - \rho_{\mathrm{vac}}$).

## Dependents

- [Горизонтная кривизна каузального пузыря Lambda_bubble](causal-bubble-horizon-lambda.md)
- [2026-12-20: Гравитация Редже, две поляризации (+, x) и гало 16/3 без тёмной материи](../diary/2026-12-20-10-gravity-gw-polarizations-and-halo.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)
- [Общая теория относительности (уравнения Эйнштейна)](../theories/general-relativity.md)

*[DAG]: Directed Acyclic Graph
*[DQM]: Discrete Quantum Mechanics
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
