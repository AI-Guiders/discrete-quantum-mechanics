# 11d. Теорема A14: калибровочная U(1)-инвариантность и C/P/T-симметрия

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [CPT-инвариантность (`Q260060`)](https://www.wikidata.org/wiki/Q260060) · [nLab](https://ncatlab.org/nlab/show/PCT%20theorem) · [БРЭ](https://bigenc.ru/c/cpt-teorema-5d14fd)

## Предпосылки (сгенерировано из `depends_on`)

- [09c. Теорема A4: спинорная когерентность U(1) x SU(2)](09c-a4-spinor-coherence.md)
- [10. Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)

## Утверждение

Динамика на $O_2(3) \times \mathbb{Z}_{512}$ обладает глобальной калибровочной $U(1)$-инвариантностью и дискретной $C/P/T$-симметрией ($A_{14}$).

## Доказательство (`Machine`): [Машинное доказательство A14 в Lean 4 (WorldTrajectory.lean / FaceAlgebra.lean)](../proofs/11d-a14-u1-cpt-symmetry-lean4.md)

*Lean 4:* [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean) · `a14_u1_global_phase_shift_invariance`

- `a14_u1_global_phase_shift_invariance` (`lean/MtCarrier/WorldTrajectory.lean`) — строгая инвариантность разностей фаз при глобальном сдвиге $\varphi \mapsto \varphi + c$.
- `projC_even_projS_odd_interior` (`lean/MtCarrier/FaceAlgebra.lean`) — чётность $C(-a) = C(a)$ и нечётность $S(-a) = -S(a)$ на квадратной грани.

## Доказательство (`Text`): [Текстовое доказательство U(1)-инвариантности и C/P/T-симметрии A14](../proofs/11d-a14-u1-cpt-symmetry-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

Глобальный калибровочный сдвиг всех фаз на константу $c \in \mathbb{Z}_{512}$ ($\varphi(x) \mapsto \varphi(x) + c \pmod{512}$) оставляет инвариантными все рёберные разности фаз:

$$
(d_0(\varphi + c))_e = (\varphi(y) + c) - (\varphi(x) + c) = (d_0\varphi)_e,
$$

что обеспечивает точную глобальную $\mathrm{U}(1)$-симметрию динамики.

Дискретные симметрии $C$, $P$ и $T$ реализуются на структуре $O_2(3) \times \mathbb{Z}_{512}$ раздельно:

1. зарядовое сопряжение $C$ ($a \mapsto -a$ на $\mathbb{Z}_{512}$) сохраняет косинусную проекцию грани и меняет знак синусной:

    $$
    C(-a) = 128 - |-a| = C(a), \qquad S(-a) = -S(a) \quad (a \ne 0, 256);
    $$

2. пространственная инверсия $P$ ($x \mapsto -x$) сохраняет координационную оболочку по [08b](../claims/08b-a2-locality.md) ($-O_2(3) = O_2(3)$);
3. обращение времени $T$ задаётся точной инволюцией симплектического шага Верле ([10](../claims/10-symplectic-verlet-a13.md)): замена $(q', p') \leftrightarrow (q, p)$ переводит прямой шаг $q' \equiv 2q - p + \Phi$ в обратный $p \equiv 2p' - q' + \Phi \pmod{512}$.

## Следствия (где используется)

- [19b. Макропредел Гинзбурга–Ландау и нелинейное уравнение Шрёдингера](19b-ginzburg-landau-and-nlse.md)
- [21d. Дискретная теорема Нётер на решётке O_2(3) x Z_512](21d-discrete-noether-theorem.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [11c. Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md) | [11e. Теорема A16: стационарность фермионного запрета Паули](11e-a16-pauli-exclusion.md) →
