# 12d. Теорема A12: макроизотропия дискретного лапласиана

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M|T` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [07. Изотропия второго момента и сцепление четвёртого момента на O_2(3)](07-cuboctahedron-laplacian-isotropy.md)
- [12c. Теорема A9: дискретные условия Коши–Римана и пифагоров ротатор](12c-a9-discrete-cauchy-riemann.md)

## Утверждение

Дискретный лапласиан $\Delta_{O_2}$ на координационной оболочке $O_2(3)$ изотропен в макропределе и свободен от кубической анизотропии ($A_{12}$).

## Доказательство (`Machine`): [Машинное доказательство A12 (ContinuumPhysics.lean)](../proofs/12d-a12-macro-isotropy-lean4.md)

*Lean 4:* [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean) · `cuboctahedron_second_moment_isotropy_tensor`

Формальная верификация изотропии тензора второго момента кубооктаэдра $O_2(d)$ по `CatalanLaw`.

## Доказательство (`Text`): [Текстовое доказательство макроизотропии дискретного лапласиана A12](../proofs/12d-a12-macro-isotropy-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. **Разложение Тейлора на оболочке $O_2(3)$:** пусть $\{\hat e\}_{e \in O_2(3)}$ — $12$ единичных направлений кубооктаэдра $O_2(3) = \{(\pm 1, \pm 1, 0), (\pm 1, 0, \pm 1), (0, \pm 1, \pm 1)\} / \sqrt{2}$ с шагом решётки $h_L$. Для гладкой функции $f$ в окрестности узла $x$:

    $$
    f(x + h_L \hat e) - f(x) = h_L \hat e_i \partial_i f(x) + \frac{h_L^2}{2}\hat e_i \hat e_j \partial_i \partial_j f(x) + \frac{h_L^3}{6}\hat e_i \hat e_j \hat e_k \partial_i \partial_j \partial_k f(x) + \frac{h_L^4}{24}\hat e_i \hat e_j \hat e_k \hat e_l \partial_i \partial_j \partial_k \partial_l f(x) + O(h_L^5).
    $$

2. **Зануление нечётных моментов:** оболочка $O_2(3)$ центрально-симметрична ($\hat e \in O_2(3) \iff -\hat e \in O_2(3)$), поэтому все нечётные суммы $\sum \hat e_i = 0$ и $\sum \hat e_i \hat e_j \hat e_k = 0$ тождественно обращаются в нуль.
3. **Изотропия второго момента и точность на квадратичных формах:** по [07](../claims/07-cuboctahedron-laplacian-isotropy.md) тензор второго момента строго изотропен: $\sum_{e \in O_2(3)} \hat e_i \hat e_j = 4\,\delta_{ij}$. Поэтому нормированный разностный оператор

    $$
    \Delta_{O_2} f(x) := \frac{1}{2 h_L^2}\sum_{e \in O_2(3)} \bigl(f(x + h_L \hat e) - f(x)\bigr) = \nabla^2 f(x) + O(h_L^2)
    $$

    воспроизводит $\mathrm{SO}(3)$-инвариантный лапласиан $\nabla^2 f$ с точностью до $O(h_L^2)$. На любой квадратичной форме $f(x) = \frac{1}{2} x^T Q x$ старшие производные порядка $\ge 3$ равны нулю, и $\Delta_{O_2} f \equiv \operatorname{Tr}(Q)$ не зависит от ориентации осей.
4. **Сцепление ортогональных осей в четвёртом моменте:** в порядке $O(h_L^2)$ сумма $\sum_{e \in O_2(3)} \hat e_i \hat e_j \hat e_k \hat e_l$ по [07](../claims/07-cuboctahedron-laplacian-isotropy.md) имеет ненулевые смешанные компоненты $\sum \hat e_i^2 \hat e_j^2 = 1$ ($i \ne j$) при $\sum \hat e_i^4 = 2$, что даёт перекрёстное сцепление $\partial_x^2 \partial_y^2 + \partial_y^2 \partial_z^2 + \partial_z^2 \partial_x^2$ и исключает расщепление динамики вдоль выделенных кубических осей.

## Следствия (где используется)

- [21c. Закон сохранения момента импульса](21c-conservation-of-angular-momentum.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [12c. Теорема A9: дискретные условия Коши–Римана и пифагоров ротатор](12c-a9-discrete-cauchy-riemann.md) | [12e. Дискретный закон Фарадея на гранях решётки](12e-discrete-faraday-law.md) →
