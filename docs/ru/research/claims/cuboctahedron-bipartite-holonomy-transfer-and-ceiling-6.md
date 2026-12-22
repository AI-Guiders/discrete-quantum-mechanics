# Двудольный перенос голономии между квадратными и треугольными гранями кубооктаэдра O_2(3) и точный потолок |Q_top| <= 6

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `101/187` · **Язык:** `ru-RU`

## Предпосылки

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md)
- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [Оператор евклидова расщепления голономии (ветвь k_e и остаток A_e)](../operators/holonomy-branch-split-operator.md)

На $12$-вершинной оболочке кубооктаэдра $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md)) с $24$ поверхностными рёбрами, $6$ попарно не смежными по рёбрам квадратными гранями ($6\square$) и $8$ попарно не смежными по рёбрам треугольными гранями $K_3$ ($8\triangle$, [17a](17a-c13-clique-atlas-k4-k5.md)) при канонической антисимметричной ориентации рёберных частных $k_{-e} = -k_e$ ([оператор расщепления голономии](../operators/holonomy-branch-split-operator.md), $N_{\mathrm{ring}} = 512$, $\Phi_{\mathrm{Pauli}} = 256$) для **любого** целочисленного поля фаз $\varphi \in \mathbb{Z}^{12}$ выполняются тождество двудольного переноса и точная оценка потолка:

$$
\sum_{r=1}^{6} n_{\square_r}(\varphi) + \sum_{t=1}^{8} n_{\triangle_t}(\varphi) = 0, \qquad
Q_{\mathrm{top}}(\varphi) := \sum_{r=1}^{6} n_{\square_r}(\varphi) = -\sum_{t=1}^{8} n_{\triangle_t}(\varphi) \in \{-6, -5, \dots, +5, +6\},
$$

причём обе экстремальные границы $\pm |\square(3)| = \pm 6$ достигаются на $\mathbb{Z}_{512}^{12}$, а всякий элементарный скачок ветви $\Delta_t k_e = \pm 1$ на ребре $e = \square(e) \cap \triangle(e)$ одновременно перебрасывает противоположные целочисленные кванты между квадратным и треугольным секторами ($\Delta_t n_{\square(e)} = -\Delta_t n_{\triangle(e)} = \mp 1$).

## Доказательство (`Machine`): [Машинное доказательство двудольного переноса голономии на O_2(3) и точного потолка |Q_top| <= 6 (HolonomyMaxwell.lean)](../proofs/cuboctahedron-bipartite-holonomy-transfer-and-ceiling-6-lean4.md)

*Lean 4:* [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean) · `cuboctahedron_bipartite_holonomy_stokes_zero, alternating_square_winding_unit_bound, cuboctahedron_topological_transfer_ceiling_6, cuboctahedron_topological_transfer_ceiling_6_sharp`

## Доказательство (`Text`): [Доказательство двудольного переноса голономии на O_2(3) и точного потолка |Q_top| <= 6](../proofs/cuboctahedron-bipartite-holonomy-transfer-and-ceiling-6-text.md)

*Lean 4:* [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean)

1.  **Двудольное рёберное разбиение оболочки $O_2(3)$:** занумеруем $12$ вершин кубооктаэдра $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md)) индексами $0, \dots, 11$ для векторов $(\pm 1, \pm 1, 0)$, $(\pm 1, 0, \pm 1)$ и $(0, \pm 1, \pm 1)$. Двойственный к $O_2(3)$ многогранник (ромбический додекаэдр Вороного) строго двудолен: все $6$ квадратных граней ($z = \pm 1$, $y = \pm 1$, $x = \pm 1$) попарно не имеют общих рёбер ($6 \times 4 = 24$), все $8$ октантных треугольных граней $K_3$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md)) также попарно не имеют общих рёбер ($8 \times 3 = 24$), и каждое из $24$ неориентированных рёбер $O_2(3)$ обходится во внешней ориентации ровно один раз в $\bigsqcup_{r=1}^6 \partial\square_r$ и ровно один раз в обратном направлении в $\bigsqcup_{t=1}^8 \partial\triangle_t$.

2.  **Тождество двудольного переноса и закон элементарного переброса $\Delta_t k_e = \pm 1$:** назначим каждому ребру $e = \{i, j\}$ ($i < j$) каноническую ориентацию $i \to j$ с частным $k_{i \to j} = \lfloor (\varphi_j - \varphi_i + 255) / 512 \rfloor$ и остатком $A_{i \to j} = (\varphi_j - \varphi_i) - 512\,k_{i \to j} \in [-255, +256]$ ([оператор расщепления](../operators/holonomy-branch-split-operator.md)), полагая на обратном обходе $k_{j \to i} := -k_{i \to j}$ и $A_{j \to i} := -A_{i \to j} \in [-256, +255]$. При суммировании чисел намотки $n_f = -\sum_{e \in \partial f} k_e$ ([12a](../claims/12a-a10-flux-quantization.md)) по всем $14$ граням вклад каждого из $24$ рёбер входит с противоположными знаками в единственный квадрат $\square(e)$ и единственный треугольник $\triangle(e)$, откуда для любого $\varphi \in \mathbb{Z}^{12}$:
    
    $$
    \sum_{r=1}^{6} n_{\square_r}(\varphi) + \sum_{t=1}^{8} n_{\triangle_t}(\varphi) = 0, \qquad
    \Delta_t n_{\square(e)} = -\Delta_t n_{\triangle(e)} = \mp \Delta_t k_e.
    $$

3.  **Единичная оценка квадратной грани и потолок $|Q_{\mathrm{top}}(\varphi)| \le 6$:** в установленной нумерации вершин каждый из $6$ ориентированных квадратов имеет чередующийся порядок индексов $i_0 < j_0 > i_1 < j_1 > i_0$ (два прямых ребра с $A \in [-255, +256]$ и два обратных ребра с $-A \in [-256, +255]$):
    
    - $+z$: $[0, 4, 1, 5]$, $-z$: $[2, 7, 3, 6]$,
    - $+y$: $[0, 9, 2, 8]$, $-y$: $[1, 10, 3, 11]$,
    - $+x$: $[8, 6, 10, 4]$, $-x$: $[11, 7, 9, 5]$.
    
    Поскольку сумма разностей $\varphi$ вдоль замкнутого $4$-цикла равна нулю, поток остатков на каждом квадрате удовлетворяет строгим неравенствам:
    
    $$
    -1022 = -2\cdot 255 - 2\cdot 256 \le 512\,n_{\square_r}(\varphi) \le 2\cdot 256 + 2\cdot 255 = +1022.
    $$
    
    Так как $n_{\square_r}(\varphi) \in \mathbb{Z}$ и $|512\,n_{\square_r}(\varphi)| \le 1022 < 1024 = 2 \cdot 512$, для каждого из $6$ квадратов выполняется $n_{\square_r}(\varphi) \in \{-1, 0, +1\}$. Суммирование по $r = 1, \dots, 6$ даёт универсальную границу $|Q_{\mathrm{top}}(\varphi)| = |\sum_{r=1}^6 n_{\square_r}(\varphi)| = |\sum_{t=1}^8 n_{\triangle_t}(\varphi)| \le |\square(3)| = 6 < |\triangle(3)| = 8$.

4.  **Точность оценки $\pm 6$ на $\mathbb{Z}_{512}^{12}$:** прямая подстановка векторов фаз $\varphi_+ = (309, 254, 0, 307, 511, 308, 308, 203, 54, 459, 52, 0)$ и $\varphi_- = (255, 256, 511, 257, 0, 257, 255, 256, 511, 1, 1, 2)$ даёт соответственно $n_{\square} = (+1, +1, +1, +1, +1, +1)$ ($Q_{\mathrm{top}}(\varphi_+) = +6$, $\sum_{8\triangle} n_{\triangle_t}(\varphi_+) = -6$) и $n_{\square} = (-1, -1, -1, -1, -1, -1)$ ($Q_{\mathrm{top}}(\varphi_-) = -6$, $\sum_{8\triangle} n_{\triangle_t}(\varphi_-) = +6$).

## Следствия

- [Механизм переброса фазовой ветви на O_2(3) при касании барионных клик K_3 и сверка с бенчмарком КХД-инстантонов ATLAS](../next-steps/qcd-instanton-branch-flip.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
