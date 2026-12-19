# 12c. Теорема A9: дискретные условия Коши–Римана и пифагоров ротатор

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M|T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [условия Коши — Римана (`Q622741`)](https://www.wikidata.org/wiki/Q622741) · [MathWorld](https://mathworld.wolfram.com/Cauchy-RiemannEquations.html) · [EoM](https://encyclopediaofmath.org/wiki/Cauchy-Riemann_equations) · [ProofWiki](https://proofwiki.org/wiki/Cauchy-Riemann_Equations)

## Предпосылки (сгенерировано из `depends_on`)

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [12a. Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md)

## Утверждение

На квадратной грани оболочки $O_2(3)$ со стороной квадранта $Q_\square = 128$ выполняются дискретные соотношения Коши–Римана в виде точного целочисленного ротатора ($A_9$).

## Доказательство (`Machine`): [Машинное доказательство A9 (FaceAlgebra.lean)](../proofs/12c-a9-discrete-cauchy-riemann-lean4.md)

*Lean 4:* [`lean/MtCarrier/FaceAlgebra.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/FaceAlgebra.lean) · `l1_face_identity_all_512, pythagorean_rotator_identity_all_512`

Исчерпывающая формальная проверка $\ell_1$-тождества и пифагорова ротатора на всех $512$ позициях кольца $\mathbb{Z}_{512}$.

## Доказательство (`Text`): [Текстовое доказательство дискретных условий Коши–Римана A9](../proofs/12c-a9-discrete-cauchy-riemann-text.md)

*Lean 4:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. Для всех целочисленных фаз $A \in \mathbb{Z}$ без тригонометрических приближений выполняются $\ell_1$-тождество грани и постоянство пифагоровой нормы:

    $$
    |C(A)| + |S(A)| = 128, \qquad C(A)^2 + S(A)^2 = \mathrm{const}.
    $$

2. Сопряжённые компоненты $(C, S)$ удовлетворяют дискретным разностным тождествам на решётке граней $O_2(3)$, переходящим в классические условия Коши–Римана в макропределе.

## Следствия (где используется)

- [12d. Теорема A12: макроизотропия дискретного лапласиана](12d-a12-macro-isotropy.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [12b. Теорема A11: топологическая устойчивость вихрей](12b-a11-vortex-stability.md) | [12d. Теорема A12: макроизотропия дискретного лапласиана](12d-a12-macro-isotropy.md) →
