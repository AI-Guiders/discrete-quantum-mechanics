# Спектральная необратимость B_N и пятичастная классификация обратного оператора

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `model-theory` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `35/202` · **Язык:** `ru-RU`

## Предпосылки

- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)
- [Точная коммутативность оператора измерения B_N при конечном N >= 1](14-measurement-commutativity-bn.md)
- [Сохранение информации, периодичность и возврат Пуанкаре](13-bijection-and-poincare-recurrence.md)

## Утверждение

Оператор макроизмерения $\mathcal{B}_N = \mathcal{K}^{2N}$ ([оператор $\mathcal{B}_N$](../operators/measurement-operator-bn.md)) на координационной оболочке $O_2(3)$ имеет в Фурье-представлении символ

$$
\hat{K}(k) = \frac{\cos k_x \cos k_y + \cos k_y \cos k_z + \cos k_z \cos k_x}{3} \in \left[-\tfrac{1}{3},\, 1\right], \qquad \widehat{W}_N(k) = \hat{K}(k)^{2N} \in [0, 1].
$$

При любом конечном разрешении $N \ge 1$ выполняются:

1.  **Самосопряжённое сжатие и полугруппа:** $0 \le \widehat{W}_N(k) \le 1$, $\mathcal{B}_N^* = \mathcal{B}_N$ и $\mathcal{B}_{N+M} = \mathcal{B}_M \circ \mathcal{B}_N$.

2.  **Инвариантность точного ядра:** $\ker \mathcal{B}_N = \ker \mathcal{K}$ не зависит от $N \ge 1$ и содержит всю нулевую линию $k = (\pi/2, \pi/2, k_z)$ (на кубической сетке $\mathbb{Z}^3$ мода $(\pi,\pi,\pi)$ также даёт $\hat{K} = +1$ из-за развязки чётной и нечётной подрешёток).

3.  **Пять неэквивалентных смыслов «обратного к $\mathcal{B}_N$»:**
    
    - **Точный обратный $\mathcal{B}_N^{-1}$** не существует ни при каком $N \ge 1$ ($\ker \mathcal{K} \ne \{0\}$).
    - **Сопряжённый $\mathcal{B}_N^*$** совпадает с $\mathcal{B}_N$ (симметричное ядро), т. е. снова сглаживает.
    - **Псевдообратный Мура–Пенроуза $\mathcal{B}_N^+$** на точных данных даёт ортогональное расщепление энергии $\|P_{\mathrm{vis}} F\|^2 + \|P_{\ker} F\|^2 = \|F\|^2$, но на угловой моде $k = (\pi, 0, 0)$ ($\hat{K} = -1/3$) усиливает погрешность ровно в $9^N$ раз.
    - **Регуляризованный обратный (Тихонова / Винера)** $\mathcal{R}_{\lambda,N} = (\mathcal{B}_N^2 + \lambda I)^{-1}\mathcal{B}_N$ ($\lambda = \lambda_n / \lambda_d > 0$) равномерно устойчив по AM–GM ($4 A B \le (A + B)^2$ для $A = \lambda_d w^2, B = \lambda_n d^2$) без взрыва при любых $N$ и $w$.
    - **Проектор потери** $\Pi_{\lambda,N} = I - \mathcal{R}_{\lambda,N}\mathcal{B}_N$ образует точное разбиение единицы с разрешённой долей, равен $1$ на $\ker \mathcal{K}$ и монотонно растёт при ослаблении моды ($w_1 \le w_2 \implies \Pi(w_2) \le \Pi(w_1)$).

4.  **Относительная деконволюция (лестница масштабов):** переход от $\mathcal{B}_{N+M}$ к $\mathcal{B}_N$ обращает только $\mathcal{B}_M$, и при $N \ge 1$ выполняется $9^M < 9^{N+M}$.

*(Область формализации в Lean 4: точные целочисленные числители/знаменатели символа $\hat{K}$ и $\widehat{W}_N$, дискретный куб $\{-1,0,1\}^3$, конечный спектр мод; переход к непрерывному $\mathbb{R}$-интегралу и $\Delta S_{\mathcal{T}} \ge 0$ остаётся на уровне текстового и численного обоснования.)*

## Доказательство (`Lean4`): [Машинное доказательство необратимости и пяти смыслов обращения B_N (MeasurementInverseBN.lean)](../proofs/14b-measurement-bn-inverse-decomposition-lean4.md)

*Lean 4:* [`lean/MtCarrier/MeasurementInverseBN.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MeasurementInverseBN.lean)

Файл: `lean/MtCarrier/MeasurementInverseBN.lean` (зарегистрирован в `lean/MtCarrier.lean`, чистый контур 1B: `0 Mathlib`, `0 Classical.choice`, `0 sorryAx`).

Проверка сборкой: `lake -d lean build MtCarrier.MeasurementInverseBN` — **`Build completed successfully (3 jobs)`**, 0 предупреждений.

## Доказанные теоремы и аксиомный аудит

| Теорема | Что доказывает | Аксиомы |
| --- | --- | --- |
| `kNum_bounds_discrete` | $-1 \le c_x c_y + c_y c_z + c_z c_x \le 3$ на $\{-1,0,1\}^3$ | — |
| `bn_psd_contraction` | $0 \le s^{2N} \le 9^N$ при $-1 \le s \le 3$ | `[propext, Quot.sound]` |
| `bn_semigroup` | $s^{2(N+M)} = s^{2N} s^{2M}$ и $9^{N+M} = 9^N 9^M$ | `[propext]` |
| `bn_kernel_invariance` | $s^{2N} = 0 \iff s = 0$ для всех $N \ge 1$ | `[propext, Quot.sound]` |
| `bn_nodal_line_annihilated` | $k = (\pi/2, \pi/2, k_z)$ зануляется при любом $N \ge 1$ | `[propext, Quot.sound]` |
| `bn_checkerboard_sublattice_invariant` | $k = (\pi,\pi,\pi)$ даёт $\widehat{W}_N = 1$ на $\mathbb{Z}^3$ | `[propext, Quot.sound]` |
| `bn_self_adjoint` | $\langle \mathcal{B}_N f, g \rangle = \langle f, \mathcal{B}_N g \rangle$ | `[propext]` |
| `bn_moore_penrose_energy_split` | $\|P_{\mathrm{vis}} F\|^2 + \|P_{\ker} F\|^2 = \|F\|^2$ | `[propext, Quot.sound]` |
| `bn_corner_amplification_exact` | в углу $(\pi,0,0)$ числитель $1$, знаменатель $9^N$ | `[propext]` |
| `bn_relative_deconvolution_strictly_easier` | $9^M < 9^{N+M}$ при $N \ge 1$ | `[propext, Quot.sound]` |
| `tikhonov_partition_and_kernel` | $R\cdot(w/d) + \Pi = 1$; при $w=0$: $R=0, \Pi=1$ | `[propext, Quot.sound]` |
| `tikhonov_uniform_stability_amgm` | $4AB \le (A+B)^2$ (равномерная оценка Тихонова) | `[propext, Quot.sound]` |
| `tikhonov_loss_monotone_in_damping` | $0 \le w_1 \le w_2 \implies \Pi(w_2) \le \Pi(w_1)$ | `[propext, Quot.sound]` |

## Доказательство (`Text`): [Текстовое доказательство спектральной необратимости и пяти смыслов обращения B_N](../proofs/14b-measurement-bn-inverse-decomposition-text.md)

1.  **Явный символ $\mathcal{B}_N = \mathcal{K}^{2N}$:** одношаговое усреднение по 12 векторам $O_2(3) = \{(\pm 1, \pm 1, 0), (\pm 1, 0, \pm 1), (0, \pm 1, \pm 1)\}$ имеет символ
    
    $$
    \hat{K}(k) = \frac{1}{12} \sum_{e \in O_2(3)} e^{-i k \cdot e} = \frac{\cos k_x \cos k_y + \cos k_y \cos k_z + \cos k_z \cos k_x}{3}.
    $$
    
    Так как функция $s(c_x, c_y, c_z) = c_x c_y + c_y c_z + c_z c_x$ полилинейна по каждой координате на кубе $[-1, 1]^3$, её экстремумы достигаются в вершинах $\{-1, 1\}^3$: в $(1,1,1)$ и $(-1,-1,-1)$ значение равно $+3$, а в остальных шести вершинах — $-1$. Следовательно, $-1 \le s \le 3$, т. е. $\hat{K}(k) \in [-1/3, 1]$.

2.  **Неотрицательность и сжимающее свойство:** при $2N$ шагах $\widehat{W}_N(k) = (s/3)^{2N} = (s^2)^N / 9^N$. Поскольку $0 \le s^2 \le 9$, по индукции по $N$ получаем $0 \le s^{2N} \le 9^N$, т. е. $0 \le \widehat{W}_N(k) \le 1$.

3.  **Полугруппа и инвариантность ядра:**
    
    - $(s^{2(N+M)}, 9^{N+M}) = (s^{2N}\cdot s^{2M}, 9^N \cdot 9^M)$, откуда $\mathcal{B}_{N+M} = \mathcal{B}_M \circ \mathcal{B}_N$.
    - В целочисленном кольце $\mathbb{Z}$ (без делителей нуля) $s^{2N} = 0 \iff s = 0$ при любом $N \ge 1$, поэтому $\ker \mathcal{B}_N = \ker \mathcal{K}$.

4.  **Несуществование $\mathcal{B}_N^{-1}$ и вырожденность подрешёток:**
    
    - Для любой точки линии $k = (\pi/2, \pi/2, k_z)$ имеем $c_x = c_y = 0$, откуда $s = 0$ и $\widehat{W}_N(k) = 0$. Значит, $\ker \mathcal{B}_N \ne \{0\}$ и точного обратного $\mathcal{B}_N^{-1}$ не существует.
    - При $k = (\pi, \pi, \pi)$ имеем $c_x = c_y = c_z = -1$, $s = 3 = s(1,1,1)$ и $\widehat{W}_N = 1$, поскольку каждый вектор $O_2(3)$ сохраняет чётность $x+y+z$.

5.  **Самосопряжённость и ортогональное расщепление $\mathcal{B}_N^+$:**
    
    - Так как $\widehat{W}_N(k) \in \mathbb{R}$, для любого конечного списка мод $\sum (w_i f_i) g_i = \sum f_i (w_i g_i)$, т. е. $\mathcal{B}_N^* = \mathcal{B}_N$.
    - На точных данных проекторы на видимую ($s \ne 0$) и нулевую ($s = 0$) части ортогональны и дают $\sum_{s \ne 0} a_s^2 + \sum_{s = 0} a_s^2 = \sum a_s^2$.
    - В углу $k = (\pi, 0, 0)$ имеем $c_x = -1, c_y = c_z = 1$, $s = -1$, $\widehat{W}_N = 1/9^N$, поэтому несвязанный с регуляризацией $\mathcal{B}_N^+$ усиливает погрешность ровно в $9^N$ раз.

6.  **Относительная деконволюция (лестница масштабов):** из $9^{N+M} = 9^N \cdot 9^M$ и $9^N > 1$ при $N \ge 1$ следует $9^M < 9^{N+M}$.

7.  **Регуляризованный обратный $\mathcal{R}_{\lambda,N}$ и проектор потери $\Pi_{\lambda,N}$:** для $\lambda = \lambda_n / \lambda_d > 0$ и собственного значения $w/d \in [0, 1]$:
    
    - Разрешённая доля $\frac{\lambda_d w^2}{\lambda_d w^2 + \lambda_n d^2}$ и доля потери $\frac{\lambda_n d^2}{\lambda_d w^2 + \lambda_n d^2}$ в сумме строго дают $1$, а при $w = 0$ обратный множитель равен $0$ и потеря равна $1$.
    - Устойчивость следует из тождества $(A+B)^2 - 4AB = (A-B)^2 \ge 0$ при $A = \lambda_d w^2, B = \lambda_n d^2$.
    - При $0 \le w_1 \le w_2$ имеем $w_1^2 \le w_2^2$, следовательно $\lambda_d w_1^2 + \lambda_n d^2 \le \lambda_d w_2^2 + \lambda_n d^2$ и $\Pi(w_2) \le \Pi(w_1)$.

## Следствия

- [Дискретные изопроцессы на M, полиномиальные идеалы и мост к Ходжу и Фробениусу](../next-steps/discrete-isoprocesses-ideals-and-hodge-bridge.md)
- [Теория измерений (двусортная: прибор B_N в M и классический предел в T)](../theories/measurement-theory.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
