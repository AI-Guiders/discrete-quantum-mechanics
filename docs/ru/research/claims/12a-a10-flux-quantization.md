# Теорема A10: целочисленное квантование потока и заряда

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `26/187` · **Язык:** `ru-RU`

## Предпосылки

- [Отсутствие внешнего наблюдателя (замкнутость природы по взаимодействиям)](01-no-external-observer.md)
- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Калибровочная связность (сорт M)](../definitions/gauge-connection-m.md)
- [Число намотки (сорт M)](../definitions/winding-number-m.md)
- [Оператор евклидова расщепления голономии (ветвь k_e и остаток A_e)](../operators/holonomy-branch-split-operator.md)

## Утверждение

Деление с остатком на $N_{\mathrm{ring}} = 512$ квантует поток через грань и задаёт дискретный закон Гаусса сохранения целочисленного заряда ($A_{10}$).

## Доказательство (`Machine`): [Машинное доказательство A10 (HolonomyMaxwell.lean)](../proofs/12a-a10-flux-quantization-lean4.md)

*Lean 4:* [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean) · `plaquette_flux_eq_512_mul_winding, discrete_gauss_cube_divergence_zero`

## Доказательство (`Text`): [Доказательство квантования потока и дискретного закона Гаусса A10](../proofs/12a-a10-flux-quantization-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1.  **Расщепление кограницы $(d_0\varphi)_e$:** для каждого ориентированного ребра $e = (x \to y)$ сдвинутое евклидово деление $(d_0\varphi)_e = \varphi(y) - \varphi(x)$ на $512$ даёт:
    
    $$
    (d_0\varphi)_e = 512\,k_e + A_e, \qquad k_e = \left\lfloor \frac{(d_0\varphi)_e + 255}{512} \right\rfloor \in \mathbb{Z}, \qquad A_e \in (-256, +256],
    $$
    
    где при обратном обходе ребра полагаются $k_{-e} := -k_e$ и $A_{-e} := -A_e$ ([связность](../definitions/gauge-connection-m.md)).

2.  **Точность $d_1 \circ d_0 = 0$ и квантование потока:** для любого ориентированного $4$-рёберного плакета $f$ с вершинами $(v_0, v_1, v_2, v_3)$ сумма разностей фаз телескопически сокращается:
    
    $$
    \bigl(d_1(d_0\varphi)\bigr)_f = (\varphi(v_1) - \varphi(v_0)) + (\varphi(v_2) - \varphi(v_1)) + (\varphi(v_3) - \varphi(v_2)) + (\varphi(v_0) - \varphi(v_3)) = 0.
    $$
    
    Подставляя $A_e = (d_0\varphi)_e - 512\,k_e$ в $(d_1 A)_f = \sum_{e \in \partial f} A_e$, получаем:
    
    $$
    B_f := (d_1 A)_f = \bigl(d_1(d_0\varphi)\bigr)_f - 512\,(d_1 k)_f = 512\,n_f, \qquad n_f := -(d_1 k)_f \in \mathbb{Z}.
    $$
    
    Поскольку $k_e \in \mathbb{Z}$, [число намотки](../definitions/winding-number-m.md) $n_f$ принимает строго целые значения.

3.  **Дискретный закон Гаусса $d_2 B \equiv 0$:** на границе любого элементарного $3$-клеточного объёма (куба или $14$-гранной оболочки кубооктаэдра $8\triangle \cup 6\square$) каждое ребро $e$ инцидентно ровно двум смежным граням $f_+, f_-$ с противоположными ориентациями обхода ($+e$ и $-e$). В сумме $(d_2 B)_{\mathrm{cube}} = \sum_{f \in \partial\mathrm{cube}} (d_1 A)_f$ вклады каждого ребра $A_e + A_{-e} = A_e - A_e = 0$ попарно сокращаются, откуда $(d_2 B)_{\mathrm{cube}} = 512\operatorname{div}_{\mathrm{cube}} n_f \equiv 0$.

## Следствия

- [Теорема A11: топологическая устойчивость вихрей](12b-a11-vortex-stability.md)
- [Теорема A9: дискретные условия Коши–Римана и пифагоров ротатор](12c-a9-discrete-cauchy-riemann.md)
- [Дискретный закон Фарадея на гранях решётки](12e-discrete-faraday-law.md)
- [Вторая пара Максвелла как тождество скачков ветви k_e и n_f](12f-discrete-ampere-gauss-electric.md)
- [Точная коммутативность оператора измерения B_N при конечном N >= 1](14-measurement-commutativity-bn.md)
- [Дискретная теорема Нётер на решётке O_2(3) x Z_512](21d-discrete-noether-theorem.md)
- [Следствие: рождение 86 вихревых плакетов из сида IV(3) = 263 на такте t = 2](23a-iv263-t2-86-vortex-plaquettes.md)
- [Киральный фазовый храповик целочисленного округления и контраст просветления барьера (25, 587, 833)](chiral-floor-phase-ratchet-and-plaquette-accumulator.md)
- [Полное квантование фазового пространства и всех наблюдаемых в сорте M](complete-quantization-phase-space-and-observables.md)
- [Двудольный перенос голономии между квадратными и треугольными гранями кубооктаэдра O_2(3) и точный потолок |Q_top| <= 6](cuboctahedron-bipartite-holonomy-transfer-and-ceiling-6.md)
- [Фазовое геодинамо и инверсии магнитного поля на полупороге плотности Паули](planetary-phase-geodynamo-pauli-flip.md)
- [Квантование электрического заряда кварков и барионов на клике K_3](quark-and-baryon-charge-quantization.md)
- [Вихрь (сорт M)](../definitions/vortex-m.md)
- [2026-12-19: Деление на 512, рождение 86 плакетов из IV(3)=263 и Lean 4](../diary/2026-12-19-04-quotient-remainder-512-and-lean4.md)
- [Конструктивная теория меры Жордана — Лебега как 2D-потенциал Стокса на произведении деревьев Штерна — Броко](../next-steps/constructive-jordan-lebesgue-stokes-measure.md)
- [Механизм переброса фазовой ветви на O_2(3) при касании барионных клик K_3 и сверка с бенчмарком КХД-инстантонов ATLAS](../next-steps/qcd-instanton-branch-flip.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)
- [Квантовая теория поля и Стандартная модель (КТП / QFT)](../theories/quantum-field-theory.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
