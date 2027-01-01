# Вывод нулевой вакуумной кривизны Lambda_M = 0

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `gravity` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Тождественный нуль вакуумной кривизны в сорте M (Lambda_M = 0)](../claims/vacuum-curvature-cancellation-lambda-m.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/making-of/vol2-floors/ch02.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol2-floors/ch02.md)

1.  **Однородный фон (пола $A_5$):** в отсутствие возбуждений и градиентов плотности все рёбра решётки $O_2(3)$ несут одну и ту же вакуумную плотность $\rho_e \equiv \rho_{\mathrm{vac}} > 0$.

2.  **Зануление относительной деформации:** эффективная относительная деформация каждого ребра определяется отклонением от вакуумного фона:
    $$\varepsilon_e = \frac{\rho_e - \rho_{\mathrm{vac}}}{\rho_{\mathrm{vac}}} = \frac{\rho_{\mathrm{vac}} - \rho_{\mathrm{vac}}}{\rho_{\mathrm{vac}}} = 0.$$

3.  **Зануление дефицита угла Редже:** при $\varepsilon_e \equiv 0$ все эффективные длины рёбер равны базовому шагу $a$, поэтому локальная симметрия плоского замощения не нарушена: сумма двугранных углов вокруг каждого ребра/вершины (шарнира $c$) в точности равна полному углу $2\pi$, т. е.
    $$\delta_c = 2\pi - \sum_{f \ni c} \theta_{c, f} = 0.$$

4.  **Следствие:** поскольку дискретный вклад космологической постоянной $\Lambda_{\mathcal{M}}$ пропорционален плотности дефицита угла $\delta_c$, ненулевой однородный вакуумный пол $\rho_{\mathrm{vac}}$ не порождает кривизны и даёт $\Lambda_{\mathcal{M}} \equiv 0$ (гравитируют только *отклонения* от фона $\rho_e - \rho_{\mathrm{vac}}$).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
