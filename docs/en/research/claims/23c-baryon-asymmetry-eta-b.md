# Барион-фотонное отношение Вселенной eta_B = (45/208) alpha_fs^4

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Hypothesis`) · **Domain:** `cosmology` · **Sort:** `M->T` · **Status:** `draft` · **DAG order:** `64/190` · **Language:** `ru-RU`

## Prerequisites

- [Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](15b-fine-structure-alpha-q-sqrt2.md)
- [Барионная клика K_3, моменты нуклонов и матрица CKM из M_hat = 4^2 + 9^2](17c-baryon-clique-k3-and-ckm.md)
- [Следствие: рождение 86 вихревых плакетов из сида IV(3) = 263 на такте t = 2](23a-iv263-t2-86-vortex-plaquettes.md)

Барион-фотонное отношение наблюдаемой Вселенной записывается через CP-нечётную мнимую часть вершины треугольника унитарности $\bar\eta = 9/26$ ([17c](17c-baryon-clique-k3-and-ckm.md "")), отношение $d_{\mathrm{out}}(E) / |\triangle| = 5/8$ и четвёртую степень постоянной тонкой структуры ([15b](15b-fine-structure-alpha-q-sqrt2.md "")):


$$
\eta_B = \bar\eta \cdot \frac{d_{\mathrm{out}}(E)}{|\triangle|}\,\alpha_{\mathrm{fs}}^4 = \frac{m \cdot d_{\mathrm{out}}(E)}{2\,N_\varphi\,|\triangle|}\,\alpha_{\mathrm{fs}}^4 = \frac{45}{208}\,\alpha_{\mathrm{fs}}^4 \approx 6{,}135 \times 10^{-10}.
$$


## Открытый шаг и результаты 3D-проверки с контрольными абляциями (причина статуса `draft`)

Прямой 3D-прогон на ГЦК-решётке (`universe_iv_carrier_3d`, $36^3$ при $r=6$ и $48^3$ при $r=12$) для единственного физического начального вектора $\mathrm{IV}(3) = 263 = 256 + 7$ ([08c](08c-a15-iv263-seed.md "")) в сравнении с тремя искусственными контрольными абляциями в симуляторе (отключение старшего бита Паули $263 \to 7$, отключение трёхоктантной стенки $263 \to 511$ и обращение знака всех фаз $\varphi \mapsto -\varphi \pmod{512}$) установил три факта:


1.  **Оба слагаемых единственного вектора $\mathrm{IV}(3) = 256 + 7$ необходимы для конденсации ядер $|w| = 3$:** при искусственном удалении трёхоктантной границы ($511 = \texttt{0b1\_11111111}$, коразмерность $0$) суммарный заряд $w_{\mathrm{net}} = 0$ на большинстве срезов и ядра с $|w| \ge 2$ вообще не рождаются ($|w_{\max}| \le 1{,}000$ на $48^3$); при искусственном сбросе старшего бита Паули ($7 = \texttt{0b0\_00000111}$ на том же фоне $+41x \pmod{512}$) намотка на $48^3$ ($r=12$) ограничивается $|w_{\max}| = 2{,}000$, и только полный вектор $\mathrm{IV}(3) = 263$ рождает трёхквантовые барионные ядра $|w_{\max}| = 3{,}000$ ($t = 64, 128, 256$). Одновременное обращение знака всех фаз сида и фона ($\varphi \mapsto -\varphi \pmod{512}$) меняет знак $w_{\mathrm{net}}(t=64)$ с $+4{,}00$ (`+4/-1`) на $-4{,}00$ (`+0/-4`) с точностью до храповика округления вниз ($76 + (-77) = -1$) и антиподальных рёбер $\Delta\varphi \equiv 256 \pmod{512}$.
2.  **Тождественное зануление глобального 2D-потока Стокса на $\mathbb{T}^3$:** при канонической ориентации 1-коцепи $A_{-e} := -A_{+e}$ сумма плакетных чисел намотки по любому замкнутому сечению $\mathbb{T}^2 \subset \mathbb{T}^3$ тождественно равна нулю ($\sum_f (d_1 A)_f \equiv 0$, напр. `+290 / -290` при $t=128$ на $36^3$), а кажущийся избыток при неориентированном суммировании целиком порождается антиподальными рёбрами Паули $\Delta\varphi \equiv 256 \pmod{512}$ (`signed_from_mod(+256) = signed_from_mod(-256) = +256`).
3.  **Масштабный барьер прямого счёта $\eta_B \sim 10^{-10}$:** в ящиках $36^3\text{–}48^3$ число фотонных квантов составляет $N_\gamma \approx 3{,}7 \times 10^3\text{–}2{,}5 \times 10^4$ (откуда $w_{\mathrm{net}}/N_\gamma \sim \pm 10^{-3}$ осциллирует на замкнутом торе $\mathbb{T}^3$), тогда как прямое разрешение $\Delta B = 1$ при $\eta_B \approx 6{,}135 \times 10^{-10}$ требовало бы $N_\gamma \ge 1/\eta_B \approx 1{,}63 \times 10^9$ квантов ($\gtrsim 1500^3$ узлов). Поэтому вывод коэффициента $45/208$ и фактора $\alpha_{\mathrm{fs}}^4$ требует аналитической кинетической теории неравновесного бариогенеза Сахарова для 3D-клик $K_3$ на расширяющемся фронте пузыря (вне периодического тора $\mathbb{T}^3$).

## Proof (`Machine`): [Формальная верификация барион-фотонного отношения в Lean 4](../proofs/23c-baryon-asymmetry-eta-b-lean4.md)

*Lean 4:* [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean) · `sm_and_cosmology_closed_rational_operators`

## Proof (`Text`): [Вывод барион-фотонного отношения eta_B = (45/208) alpha_fs^4](../proofs/23c-baryon-asymmetry-eta-b-text.md)

*Source:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

По [17c](../claims/17c-baryon-clique-k3-and-ckm.md "") мнимая (CP-нарушающая) координата вершины треугольника унитарности CKM равна $\bar\eta = \frac{m}{2N_\varphi} = \frac{9}{26}$.


Умножение на отношение внешнего рёберного ветвления к числу треугольных граней $\frac{d_{\mathrm{out}}(E)}{|\triangle|} = \frac{5}{8}$ и четвёртую степень постоянной тонкой структуры $\alpha_{\mathrm{fs}} \approx 1 / 137{,}035999$ ([15b](../claims/15b-fine-structure-alpha-q-sqrt2.md "")) даёт:


$$
\eta_B = \frac{9}{26} \cdot \frac{5}{8}\,\alpha_{\mathrm{fs}}^4 = \frac{45}{208}\,\alpha_{\mathrm{fs}}^4 \approx 6{,}135 \times 10^{-10} \quad (\text{Planck 2018: } 6{,}12 \times 10^{-10}).
$$

*[DAG]: Directed Acyclic Graph
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
