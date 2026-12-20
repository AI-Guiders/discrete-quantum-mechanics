# Дискретная функция Грина и самосопряжённость графового оператора Дирака на ГЦК

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `102/187` · **Язык:** `ru-RU`

## Предпосылки

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Гранецентрированная кубическая решётка Lambda_FCC](../definitions/fcc-lattice.md)
- [Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](15b-fine-structure-alpha-q-sqrt2.md)
- [Графовый оператор Дирака H_Dirac^FCC(Z) на координационных сферах ГЦК](../operators/fcc-graph-dirac-operator.md)

На координационных сферах $S_k$ ГЦК-решётки ($N_{\mathrm{shell}}(0) = 1$, $N_{\mathrm{shell}}(k) = 10k^2 + 2$ при $k \ge 1$) с числом межсферных рёбер $E(k-1 \leftrightarrow k) = 12(3k^2 - 3k + 1)$:


$$
G_{\mathrm{FCC}}(k) = \sum_{m=k+1}^{\infty} \frac{3}{3m^2 - 3m + 1}, \qquad G_{\mathrm{FCC}}(0) = 3 + G_{\mathrm{FCC}}(1) < \infty,
$$


и двухкомпонентный графовый оператор Дирака $\mathcal{H}_{\mathrm{Dirac}}^{\mathrm{FCC}}(Z)$ самосопряжён со строго вещественным спектром при всех $Z \in \mathbb{N}$.

## Доказательство (`Text`): [Вывод конечности дискретной функции Грина и самосопряжённости графового оператора Дирака](../proofs/fcc-dirac-green-function-text.md)

*Источник:* [`docs/ru/making-of/vol5-chemistry/ch01.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol5-chemistry/ch01.md)

1.  На $k$-й координационной сфере ГЦК-решётки $N_{\mathrm{shell}}(k) = 10k^2 + 2$ ($k \ge 1$) число межсферных рёбер равно $E(k-1 \leftrightarrow k) = 12(3k^2 - 3k + 1)$. По дискретной теореме Гаусса поток единичного источника из $k=0$ через каждую оболочку постоянен и равен $36$, откуда разность потенциалов между соседними сферами равна $3 / (3k^2 - 3k + 1)$.
2.  Ряд $G_{\mathrm{FCC}}(k) = \sum_{m=k+1}^{\infty} \frac{3}{3m^2 - 3m + 1}$ сходится как $\sum m^{-2}$, поэтому $G_{\mathrm{FCC}}(1) \approx 0{,}9158425 < \infty$, а в центре ядра скачок равен размерности $d = 3$: $G_{\mathrm{FCC}}(0) = 3 + G_{\mathrm{FCC}}(1) \approx 3{,}9158425 < \infty$.
3.  Матричный графовый оператор $\mathcal{H}_{\mathrm{Dirac}}^{\mathrm{FCC}}(Z) = \begin{pmatrix} I - Z\alpha_{\mathrm{fs}}G_{\mathrm{FCC}} & D^\dagger \\ D & -I - Z\alpha_{\mathrm{fs}}\overline{G}_{\mathrm{FCC}} \end{pmatrix}$ симметричен и ограничен на каждом узле при конечном $G_{\mathrm{FCC}}(0)$, следовательно самосопряжён со строго вещественным спектром при всех $Z \in \mathbb{N}$.

## Следствия

- [Длины периодов таблицы Менделеева и пороги восьмого периода](madelung-periods-and-eighth-period-thresholds.md)
- [Ряд сферического сжатия Гаусса–Грина, межсферная ёмкость ГЦК и стенка отскока Паули](shell-compression-gauss-flux-and-pauli-rebound.md)

*[DAG]: Ориентированный ациклический граф
*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
