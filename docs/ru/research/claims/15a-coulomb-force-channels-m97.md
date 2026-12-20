# Теорема M_hat = 97: полное число каналов кулоновской силы

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `35/166` · **Язык:** `ru-RU`

## Предпосылки

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Постоянная тонкой структуры α_fs (сорт M)](../definitions/fine-structure-constant-m.md)

## Утверждение

Полное число независимых каналов распределения силового импульса в однотактовом кластере решётки $\Lambda_{\mathrm{FCC}}$ определяется координационным числом кубооктаэдра $z = |O_2(3)|$ и отношением сфер $\kappa = R_{\mathrm{in}}/R_{\mathrm{out}}$ ($\kappa^{-6} = |\triangle| = \mathrm{mod\_bits} - 1$):


$$
\hat M = 1 + z\,(\mathrm{mod\_bits} - 1) = 1 + z\,|\triangle| = 1 + \frac{z}{\kappa^6}.
$$


В $d = 3$ ($z = 12$, $\kappa = 1/\sqrt{2}$, $|\triangle| = 8$) это даёт $\hat M = 1 + 12 \times 8 = 97$.

## Доказательство (`Machine`): [Машинное доказательство M_hat = 97 (Spec.lean)](../proofs/15a-coulomb-force-channels-m97-lean4.md)

*Lean 4:* [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean) · `mHat_d3_gaussian_factorization`

## Доказательство (`Text`): [Текстовое доказательство числа каналов силы M_hat = 97](../proofs/15a-coulomb-force-channels-m97-text.md)

*Источник:* [`book/sources/chapters/07-alpha.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/07-alpha.tex)

1.  **Геометрический подсчёт $\hat M = 97$:** на однотактовом кубооктаэдре $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md "")) число лучей звезды равно $z = |O_2(3)| = 12$, а по лемме [07b](../claims/07b-cuboctahedron-spheres-and-surface.md "") отношение вписанной и описанной сфер равно $\kappa = 1/\sqrt{2}$, откуда объёмный фактор равен $\kappa^{-6} = (\sqrt{2})^6 = 8$. Тогда геометрическое число каналов силы равно:
   
       $$
       \hat M = 1 + \frac{z}{\kappa^6} = 1 + 12 \cdot 8 = 97.
       $$
2.  **Битовая интерпретация ($1 + 96 = 97$):** в $9$-битном регистре фазы $\mathbb{Z}_{512}$ ([04a](../claims/04a-z512-phase-ring.md "")) один старший бит занят индикатором топологического ядра ($b = 1$, [определение занятости](../definitions/binary-occupancy.md "")), что даёт $1$ центральное место удержания импульса, а оставшиеся $\mathrm{mod\_bits} - 1 = 8$ иерархических битов передают поток по $z = 12$ рёбрам $O_2(3)$, давая $12 \times 8 = 96$ периферийных каналов.
3.  **Закон $1/N^2$ и нулевое приближение $\alpha_0$:** при изотропном сферическом разведении потока от точечного заряда на шаге $N \in \mathbb{N}$ полная сила распределяется по $\hat M$ каналам пропорционально площади сферы, давая $F = F_{\mathrm{prim}} / (\hat M\,N^2)$, а отношение вписанной и описанной сфер $\kappa = 1/\sqrt{2}$ фиксирует сферическое приближение $\alpha_0 = \kappa / \hat M = 1 / (97\sqrt{2})$, откуда $\alpha_0^{-1} = 97\sqrt{2} \approx 137{,}179$.

## Следствия

- [Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](15b-fine-structure-alpha-q-sqrt2.md)
- [Барионная клика K_3, моменты нуклонов и матрица CKM из M_hat = 4^2 + 9^2](17c-baryon-clique-k3-and-ckm.md)
- [Следствие: фиксация изотопа золота 197_79 Au_118 тождествами Безу на Z_512](22c-gold-197-bezout-lock.md)
- [Лестница масс шести ароматов кварков (u, d, s, c, b, t)](quark-mass-ladder-six-flavors.md)
- [2026-12-19: Счёт каналов M_hat = 97, мягкая грань d_soft = 7 и ловушка знаков](../diary/2026-12-19-06-alpha-m97-dsoft7-and-digit-trap.md)
- [Задача: приведение alpha_fs^-1 к Q(sqrt(2)) и оценка целой части](../problems/alpha-fs-q-sqrt2-reduction.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
