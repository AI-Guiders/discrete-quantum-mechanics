# Гранецентрированная кубическая решётка Lambda_FCC

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Definition` (`Definition`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Файл:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)
    - **Wikidata / Справочники:** [гранецентрированная кубическая решётка (`Q3006714`)](https://www.wikidata.org/wiki/Q3006714)

## Предпосылки

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](cuboctahedron-o2-3.md)

Гранецентрированная кубическая решётка (ГЦК) $\Lambda_{\mathrm{FCC}} \subset \mathbb{Z}^3$ определяется как аддитивная подрешётка, порождённая множеством шагов кубооктаэдра $O_2(3)$:


$$
\Lambda_{\mathrm{FCC}} := \bigl\{\, (x_1, x_2, x_3) \in \mathbb{Z}^3 \;\big|\; x_1 + x_2 + x_3 \equiv 0 \pmod 2 \,\bigr\} = \mathrm{span}_{\mathbb{Z}}\bigl(O_2(3)\bigr).
$$


1.  **Рёбра и метрика Кэли:** ориентированный граф $\Gamma_{\mathrm{FCC}} = (\Lambda_{\mathrm{FCC}}, E_{\mathrm{FCC}})$ имеет рёбра $(x, y) \in E_{\mathrm{FCC}} \iff y - x \in O_2(3)$ и расстояние Кэли


$$
d_{\mathrm{FCC}}(x, y) = \max\!\left(\|x - y\|_\infty,\; \frac{1}{2}\|x - y\|_1\right).
$$


2.  **Координационные сферы $S_k := \{x \in \Lambda_{\mathrm{FCC}} \mid d_{\mathrm{FCC}}(0, x) = k\}$:** число узлов на сфере $S_k$ и число межсферных рёбер между $S_{k-1}$ и $S_k$ равны


$$
N_{\mathrm{shell}}(0) = 1, \qquad
N_{\mathrm{shell}}(k) = 10k^2 + 2 \quad (k \ge 1), \qquad
E(k - 1 \leftrightarrow k) = 12(3k^2 - 3k + 1).
$$

## Следствия

- [Трёхсферный шар кубооктаэдра B_3(3) = 147 и нуклеосома хроматина](../claims/chromatin-nucleosome-ball-147.md)
- [Дискретная функция Грина и самосопряжённость графового оператора Дирака на ГЦК](../claims/fcc-dirac-green-function.md)
- [Четыре канала кубооктаэдра на сферах S_k ГЦК и правила отбора](../claims/fcc-four-channels-and-selection-rules.md)
- [Остров стабильности N_island = 184 из двухсферного уранового переноса](../claims/island-of-stability-184.md)
- [Эвтектики планетных ядер и глубинных карбонатов на второй сфере](../claims/planetary-eutectic-s2-42.md)
- [Самоподобие ячеек Вороного на ГЦК и целая размерность Хаусдорфа D_H = 3](../claims/voronoi-self-similarity-and-hausdorff-dimension.md)
- [Полевые плотности Лагранжиана и Гамильтониана на решётке FCC](../claims/world-field-lagrangian-hamiltonian.md)
- [Графовый оператор Дирака H_Dirac^FCC(Z) на координационных сферах ГЦК](../operators/fcc-graph-dirac-operator.md)
- [Четырёхканальный нильпотентный каскадный оператор M_chan = I_4 + N_nil](../operators/four-channel-nilpotent-cascade-operator.md)
- [Симплектический шаг Верле и полевые операторы Лагранжа и Гамильтона (L_world, H_world)](../operators/verlet-lagrangian-hamiltonian-operators.md)

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
