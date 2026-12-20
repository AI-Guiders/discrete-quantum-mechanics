# 12c. Теорема A9: дискретные условия Коши–Римана и пифагоров ротатор

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M|T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [условия Коши — Римана (`Q622741`)](https://www.wikidata.org/wiki/Q622741) · [MathWorld](https://mathworld.wolfram.com/Cauchy-RiemannEquations.html) · [EoM](https://encyclopediaofmath.org/wiki/Cauchy-Riemann_equations) · [ProofWiki](https://proofwiki.org/wiki/Cauchy-Riemann_Equations)

## Предпосылки (сгенерировано из `depends_on`)

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [04c. Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128](04c-square-face-l1-identity.md)
- [12a. Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md)

## Утверждение

На квадратной грани оболочки $O_2(3)$ со стороной квадранта $Q_\square = 128$ выполняются дискретные соотношения Коши–Римана в виде точного целочисленного ротатора ($A_9$).

## Доказательство (`Machine`): [Машинное доказательство A9 (FaceAlgebra.lean)](../proofs/12c-a9-discrete-cauchy-riemann-lean4.md)

*Lean 4:* [`lean/MtCarrier/FaceAlgebra.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/FaceAlgebra.lean) · `l1_face_identity_all_512, pythagorean_rotator_identity_all_512`

Исчерпывающая формальная проверка $\ell_1$-тождества и пифагорова ротатора на всех $512$ позициях кольца $\mathbb{Z}_{512}$.

## Доказательство (`Text`): [Вывод тождеств квадратной грани C(A), S(A) и пифагорова ротатора](../proofs/12c-a9-discrete-cauchy-riemann-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. **Закрытые формулы проекций грани ($Q_\square = 128$):** пусть $\mathrm{wrap}_{512}(A) := 256 - ((256 - A) \bmod 512) \in (-256, +256]$ — канонический представитель фазы $A \in \mathbb{Z}$. Определим чётную и нечётную проекции:

    $$
    C(A) := 128 - |\mathrm{wrap}_{512}(A)|, \qquad S(A) := C(A - 128).
    $$

2. **Доказательство $\ell_1$-тождества $|C(A)| + |S(A)| = 128$ по четырём квадрантам:** в силу $512$-периодичности достаточно проверить $\mathrm{wrap}_{512}(A) = a \in (-256, 256]$:
    - $a \in [0, 128]$: $C(a) = 128 - a \ge 0$, $a - 128 \in [-128, 0] \implies S(a) = 128 - (128 - a) = a \ge 0$, сумма $(128 - a) + a = 128$;
    - $a \in (128, 256]$: $C(a) = 128 - a < 0$ ($|C| = a - 128$), $a - 128 \in (0, 128] \implies S(a) = 256 - a \ge 0$, сумма $(a - 128) + (256 - a) = 128$;
    - $a \in (-128, 0)$: $C(a) = 128 + a > 0$, $a - 128 \in (-256, -128) \subset (-256, 256] \implies S(a) = 128 - (128 - a) = a < 0$ ($|S| = -a$), сумма $(128 + a) + (-a) = 128$;
    - $a \in (-256, -128]$: $C(a) = 128 + a \le 0$ ($|C| = -a - 128$), при $a = -128$ имеем $\mathrm{wrap}_{512}(-256) = 256 \implies S(-128) = -128$, а при $a < -128$ имеем $\mathrm{wrap}_{512}(a - 128) = a + 384 \in (128, 256) \implies S(a) = 128 - (a + 384) = -256 - a < 0$ ($|S| = 256 + a$), сумма $(-a - 128) + (256 + a) = 128$.

    Во всех четырёх квадрантах тождественно $|C(A)| + |S(A)| = 128$.

3. **Точный пифагоров ротатор:** полагая $P_x(A) = \sigma(C(A))\bigl(128^2 - S(A)^2\bigr)$ (где $\sigma(x) \in \{-1, 0, +1\}$ — знак $x$), $P_y(A) = 2 \cdot 128 \cdot S(A)$ и $P_r(A) = 128^2 + S(A)^2$, при $C(A) \ne 0$ по алгебраическому тождеству Евклида $(u^2 - v^2)^2 + (2uv)^2 = (u^2 + v^2)^2$ имеем:

    $$
    P_x(A)^2 + P_y(A)^2 = \bigl(128^2 - S(A)^2\bigr)^2 + \bigl(2 \cdot 128 \cdot S(A)\bigr)^2 = \bigl(128^2 + S(A)^2\bigr)^2 = P_r(A)^2,
    $$

    а при $C(A) = 0$ (то есть $|a| = 128 \implies |S(A)| = 128$) получаем $P_x = 0$, $P_y = \pm 2\cdot 128^2$, $P_r = 2\cdot 128^2$, так что $P_x^2 + P_y^2 = P_r^2$ выполняется для всех $A \in \mathbb{Z}$.

## Следствия (где используется)

- [12d. Теорема A12: макроизотропия дискретного лапласиана](12d-a12-macro-isotropy.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [12b. Теорема A11: топологическая устойчивость вихрей](12b-a11-vortex-stability.md) | [12d. Теорема A12: макроизотропия дискретного лапласиана](12d-a12-macro-isotropy.md) →
