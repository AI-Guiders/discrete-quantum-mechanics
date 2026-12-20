# Барион-фотонное отношение Вселенной eta_B = (45/208) alpha_fs^4

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Hypothesis`) · **Домен:** `cosmology` · **Сорт:** `M->T` · **Статус:** `draft` · **Порядок в DAG:** `64/183` · **Язык:** `ru-RU`

## Предпосылки

- [Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](15b-fine-structure-alpha-q-sqrt2.md)
- [Барионная клика K_3, моменты нуклонов и матрица CKM из M_hat = 4^2 + 9^2](17c-baryon-clique-k3-and-ckm.md)
- [Следствие: рождение 86 вихревых плакетов из сида IV(3) = 263 на такте t = 2](23a-iv263-t2-86-vortex-plaquettes.md)

## Утверждение

Барион-фотонное отношение наблюдаемой Вселенной выражается без свободных параметров через CP-нечётную мнимую часть вершины треугольника унитарности $\bar\eta = 9/26$ ([17c](17c-baryon-clique-k3-and-ckm.md "")), отношение $d_{\mathrm{out}}(E) / |\triangle| = 5/8$ и четвёртую степень постоянной тонкой структуры ([15b](15b-fine-structure-alpha-q-sqrt2.md "")):


$$
\eta_B = \bar\eta \cdot \frac{d_{\mathrm{out}}(E)}{|\triangle|}\,\alpha_{\mathrm{fs}}^4 = \frac{m \cdot d_{\mathrm{out}}(E)}{2\,N_\varphi\,|\triangle|}\,\alpha_{\mathrm{fs}}^4 = \frac{45}{208}\,\alpha_{\mathrm{fs}}^4 \approx 6{,}135 \times 10^{-10}.
$$


*Открытый шаг:* требуется кинетический вывод коэффициента $45/208$ из эволюции 3D-автомата $g$ (бариогенеза на вихревых плакетах), а не только совпадение дроби.

## Доказательство (`Machine`): [Формальная верификация барион-фотонного отношения в Lean 4](../proofs/23c-baryon-asymmetry-eta-b-lean4.md)

*Lean 4:* [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean) · `sm_and_cosmology_closed_rational_operators`

## Доказательство (`Text`): [Вывод барион-фотонного отношения eta_B = (45/208) alpha_fs^4](../proofs/23c-baryon-asymmetry-eta-b-text.md)

*Источник:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

По [17c](../claims/17c-baryon-clique-k3-and-ckm.md "") мнимая (CP-нарушающая) координата вершины треугольника унитарности CKM равна $\bar\eta = \frac{m}{2N_\varphi} = \frac{9}{26}$.


Умножение на отношение внешнего рёберного ветвления к числу треугольных граней $\frac{d_{\mathrm{out}}(E)}{|\triangle|} = \frac{5}{8}$ и четвёртую степень постоянной тонкой структуры $\alpha_{\mathrm{fs}} \approx 1 / 137{,}035999$ ([15b](../claims/15b-fine-structure-alpha-q-sqrt2.md "")) даёт:


$$
\eta_B = \frac{9}{26} \cdot \frac{5}{8}\,\alpha_{\mathrm{fs}}^4 = \frac{45}{208}\,\alpha_{\mathrm{fs}}^4 \approx 6{,}135 \times 10^{-10} \quad (\text{Planck 2018: } 6{,}12 \times 10^{-10}).
$$

## Следствия

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
