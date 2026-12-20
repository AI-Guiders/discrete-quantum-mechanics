# Тождественное сокращение масштаба этажа K в геометрии O_2(3), кванте действия и операторе ворот

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `147/166` · **Язык:** `ru-RU`

## Предпосылки

- [Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](07b-cuboctahedron-spheres-and-surface.md)
- [Естественная система единиц от одной ступени действия A_0](18a-natural-units-ladder.md)

При масштабировании шага длины в $K \in \mathbb{N}_+$ раз ($h_L(K) = K\,dh$, $\Delta p(K) = p_0 / K$, $(\mu, \Sigma_\mu) \mapsto (K\mu, K\Sigma_\mu)$) масштабный множитель $K$ тождественно сокращается во всех четырёх инвариантах этажа:


$$
\kappa(K) = \frac{R_{\mathrm{in}}(K)}{R_{\mathrm{out}}(K)} \equiv \frac{1}{\sqrt{2}}, \qquad
\delta_{\mathrm{pack}}(K) \equiv \frac{1}{24}, \qquad
s_{\mathrm{floor}}(K) = \left(\frac{p_0}{K}\right)(K\,dh) \equiv \mathcal{A}_0 = \frac{\hbar}{2},
$$


$$
z_{\mathrm{drive}}^{(K)} \cdot D^{(1)} \equiv z_{\mathrm{drive}}^{(1)} \cdot D^{(K)}.
$$

## Доказательство (`Machine`): [Формальная верификация сокращения масштаба K в операторе ворот в Lean 4](../proofs/scale-invariance-action-and-cuboctahedron-lean4.md)

*Lean 4:* [`lean/MtCarrier/MendeleevPeriodicTable.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MendeleevPeriodicTable.lean) · `scale_invariance_of_holonomy_and_gate_operators`

## Доказательство (`Text`): [Вывод тождественного сокращения масштаба этажа K](../proofs/scale-invariance-action-and-cuboctahedron-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch06.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch06.md)

1.  Радиусы вписанной и описанной сфер кубооктаэдра $O_2(3)$ ([07b](../claims/07b-cuboctahedron-spheres-and-surface.md "")) однородны первой степени по шагу длины $K\,dh$, откуда $\kappa(K) = \frac{\kappa\,K\,dh}{K\,dh} = \kappa = 1/\sqrt{2}$ и $\delta_{\mathrm{pack}}(K) = \kappa(K)^2 / |O_2(3)| = 1/24$.
2.  При растяжении шага координаты $h_L(K) = K\,dh$ сопряжённый шаг импульса сжимается как $\Delta p(K) = p_0/K$, поэтому $s_{\mathrm{floor}}(K) = (p_0/K)(K\,dh) = p_0\,dh = \mathcal{A}_0 = \hbar/2$ ([18a](../claims/18a-natural-units-ladder.md "")).
3.  При $(\mu, \Sigma_\mu) \mapsto (K\mu, K\Sigma_\mu)$ числитель $z_{\mathrm{drive}}^{(K)}$ и знаменатель $D^{(K)}$ однородны второй степени по $K$, откуда $z_{\mathrm{drive}}^{(K)} D^{(1)} \equiv z_{\mathrm{drive}}^{(1)} D^{(K)}$.

## Доказательство (`Computational`): [CE-M-05: побитовая инвариантность траекторий на 5 этажах масштаба K](../proofs/scale-invariance-vacuum-boil-experimental.md)

*Источник:* [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

*План эксперимента:* [План CE-M-05: проверка расхождений DQM и CQM на границах регистра](../plans/ce-m-05-cqm-boundaries-plan.md)

*Параметры:* сид `VACUUM_BOIL` · параметры `python verify_principles.py --suite qm; K in [1, 8.97e26]`

В сьюте `qm` (`python verify_principles.py --suite qm`) подтверждено побитовое совпадение траекторий автомата $\mathbb{Z}_{512}[i]^2$ и равенство $s_{\mathrm{floor}}(K) = s_0$ на всех пяти этажах масштаба (`planck`, `star_2`, `compton`, `bohr`, `lyman`) при $K \in [1,\, 8{,}97 \times 10^{26}]$ (`PASS`).

## Следствия

- [Билинейные операторы многочастичного окружения](multibody-holonomy-bilinear-operators.md)
- [Самоподобие ячеек Вороного на ГЦК и целая размерность Хаусдорфа D_H = 3](voronoi-self-similarity-and-hausdorff-dimension.md)

*[CQM]: Непрерывная квантовая механика (Continuous Quantum Mechanics)
*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
