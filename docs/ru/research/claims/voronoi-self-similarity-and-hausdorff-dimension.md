# Самоподобие ячеек Вороного на ГЦК и целая размерность Хаусдорфа D_H = 3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `179/190` · **Язык:** `ru-RU`

## Предпосылки

- [Гранецентрированная кубическая решётка Lambda_FCC](../definitions/fcc-lattice.md)
- [Тождественное сокращение масштаба этажа K в геометрии O_2(3), кванте действия и операторе ворот](scale-invariance-action-and-cuboctahedron.md)

Для ромбододекаэдрической ячейки Вигнера–Зейтца (Вороного) на ГЦК-решётке $\Lambda_{\mathrm{FCC}}$ число элементарных ячеек на когерентном этаже масштаба $K \in \mathbb{N}_+$ удовлетворяет закону мультипликативного самоподобия с целой объёмной размерностью Хаусдорфа $D_H^{(\mathrm{bulk})} = 3$:


$$
N_{\mathrm{pack}}(d, K) = K^d, \qquad
N_{\mathrm{pack}}(d, K_1 K_2) = N_{\mathrm{pack}}(d, K_1)\,N_{\mathrm{pack}}(d, K_2), \qquad
D_H^{(\mathrm{bulk})} = \frac{\ln(K^3)}{\ln K} = 3.
$$

## Доказательство (`Machine`): [Формальная верификация самоподобия ячеек Вороного и D_H в Lean 4](../proofs/voronoi-self-similarity-and-hausdorff-dimension-lean4.md)

*Lean 4:* [`lean/MtCarrier/MendeleevPeriodicTable.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MendeleevPeriodicTable.lean) · `scale_cancellation_voronoi_hausdorff_and_fractal_subcascades`

## Доказательство (`Text`): [Вывод самоподобия ячеек Вороного и размерности Хаусдорфа D_H = 3](../proofs/voronoi-self-similarity-and-hausdorff-dimension-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch04.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch04.md)

Объём ромбододекаэдрической ячейки Вигнера–Зейтца (Вороного) на $\Lambda_{\mathrm{FCC}}$ равен $\kappa\,(K\,dh)^3 = K^3\,(\kappa\,dh^3)$, откуда число элементарных ячеек в макро-ячейке этажа $K$ равно $N_{\mathrm{pack}}(3, K) = K^3$, удовлетворяет $N_{\mathrm{pack}}(3, K_1 K_2) = (K_1 K_2)^3 = K_1^3 K_2^3$ и даёт объёмную размерность Хаусдорфа $D_H^{(\mathrm{bulk})} = \frac{\ln(K^3)}{\ln K} = 3$.

*[DAG]: Ориентированный ациклический граф
*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
