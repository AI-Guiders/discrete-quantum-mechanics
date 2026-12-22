# Четыре канала кубооктаэдра на сферах S_k ГЦК и правила отбора

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `109/187` · **Язык:** `ru-RU`

## Предпосылки

- [Гранецентрированная кубическая решётка Lambda_FCC](../definitions/fcc-lattice.md)
- [Теорема A1: каузальность одношаговой эволюции на O_2(3)](08a-a1-causality.md)
- [Четырёхканальный нильпотентный каскадный оператор M_chan = I_4 + N_nil](../operators/four-channel-nilpotent-cascade-operator.md)

На $k$-й координационной сфере $S_k$ ($k \ge 1$) ГЦК-решётки $\Lambda_{\mathrm{FCC}}$ с графовым расстоянием $k = \max\bigl(a, \frac{a+b+c}{2}\bigr)$:

1.  все $N_{\mathrm{shell}}(k) = 10k^2 + 2$ узлов исчерпываются ровно четырьмя классами $(d_{\mathrm{in}}, d_{\mathrm{same}}, d_{\mathrm{out}})$ ($d_{\mathrm{in}} + d_{\mathrm{same}} + d_{\mathrm{out}} = 12$):
    
    - вершинный $V = (1, 4, 7)$, $n_V(k) = 12$;
    - рёберный $E = (2, 5, 5)$, $n_E(k) = 24(k - 1)$;
    - квадратно-граневой $\square = (4, 4, 4)$, $n_\square(k) = 6(k - 1)^2$;
    - треугольно-граневой $\triangle = (3, 6, 3)$, $n_\triangle(k) = 4(k - 1)(k - 2)$;

2.  при переходе $k - 1 \to k$ внешние связи $d_{\mathrm{out}}$ образуют верхнетреугольную каскадную матрицу отбора с запретом прямого однотактового перехода $V \to \triangle$ ($d_{V \to \triangle} = 0$):

$$
V \to 1V + 4E + 2\square, \quad
E \to 2E + 2\square + 1\triangle, \quad
\square \to 4\square, \quad
\triangle \to 3\triangle.
$$

## Доказательство (`Text`): [Вывод четырёх каналов кубооктаэдра на сферах S_k и матрицы отбора](../proofs/fcc-four-channels-and-selection-rules-text.md)

*Источник:* [`docs/ru/making-of/vol2-floors/ch03.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol2-floors/ch03.md)

1.  Для узла $(a, b, c) \in \Lambda_{\mathrm{FCC}}$ ($a \ge b \ge c \ge 0$, $a + b + c \equiv 0 \pmod 2$) на сфере $k = \max(a, (a+b+c)/2)$ возможны ровно $4$ граничных типа: $a = b = k, c = 0$ ($V$, $12$ узлов), $a = k, b + c = k, c > 0$ ($E$, $24(k-1)$), $a = k, b + c < k$ ($\square$, $6(k-1)^2$) и $a < k, a + b + c = 2k$ ($\triangle$, $4(k-1)(k-2)$), их сумма равна $10k^2 + 2 = N_{\mathrm{shell}}(k)$.
2.  Перебор $12$ сдвигов $\pm\mathbf{e}_i \pm \mathbf{e}_j \in O_2(3)$ для каждого из $4$ типов даёт значения $(d_{\mathrm{in}}, d_{\mathrm{same}}, d_{\mathrm{out}})$ и распределение $d_{\mathrm{out}}$ по типам сферы $k$, где для типа $V$ все $7$ внешних рёбер имеют $a' = k+1$ ($1V + 4E + 2\square$) и ни одно не попадает в $\triangle$.

## Следствия

- [Геометрическая фрустрация K₄ и масштабный закон 5:6:7 трёх типов жизни](bio-frustration-567-three-life-types.md)
- [Канальный потолок времени удержания возбуждений на Этаже 1](floor1-excitation-channel-lifetime-ceiling.md)
- [Четырёхканальная голономная томография сред и обращение 4D-нильпотентного томографа без деления](four-channel-nilpotent-holonomy-tomography.md)
- [Ко-трансляционная укладка белка за линейное время O(L) и геометрия вторичных структур Полинга–Кори](../next-steps/cotranslational-linear-protein-folding-and-pauling-corey.md)

*[DAG]: Ориентированный ациклический граф
*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
