# 04c. Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Lemma`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [04a. Следствие: мощность фазового кольца N_ring = 512 (Z_512)](04a-z512-phase-ring.md)

## Утверждение

На $9$-битном фазовом кольце $\mathbb{Z}_{512}$ ([04a](04a-z512-phase-ring.md)) со стороной квадранта $Q_\square = 128$ для свёрнутого в $(-256, +256]$ представителя $\mathrm{wrap}_{512}(A) := 256 - ((256 - A) \bmod 512)$ и проекций

$$
C(A) := 128 - |\mathrm{wrap}_{512}(A)|, \qquad S(A) := C(A - 128)
$$

для всякого целого $A \in \mathbb{Z}$ выполняется точное $\ell_1$-тождество:

$$
|C(A)| + |S(A)| = 128.
$$

## Доказательство (`Machine`): [Верификация l_1-тождества грани в Lean 4 (FaceAlgebra.lean)](../proofs/04c-square-face-l1-identity-lean4.md)

*Lean 4:* [`lean/MtCarrier/FaceAlgebra.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/FaceAlgebra.lean) · `l1_face_identity_int`



## Доказательство (`Text`): [Поквадрантный вывод |C(A)| + |S(A)| = 128 на Z_512](../proofs/04c-square-face-l1-identity-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

В силу $512$-периодичности $\mathrm{wrap}_{512}(A)$ достаточно рассмотреть главный интервал $a := \mathrm{wrap}_{512}(A) \in (-256, 256]$ по четырём квадрантам:

1. **$a \in [0, 128]$:** $C(a) = 128 - a \ge 0$, $a - 128 \in [-128, 0] \subset (-256, 256] \implies S(a) = 128 - (128 - a) = a \ge 0$, откуда $|C(a)| + |S(a)| = (128 - a) + a = 128$.
2. **$a \in (128, 256]$:** $C(a) = 128 - a < 0$ ($|C| = a - 128$), $a - 128 \in (0, 128] \implies S(a) = 128 - (a - 128) = 256 - a \ge 0$, откуда $|C(a)| + |S(a)| = (a - 128) + (256 - a) = 128$.
3. **$a \in (-128, 0)$:** $C(a) = 128 + a > 0$, $a - 128 \in (-256, -128) \subset (-256, 256] \implies S(a) = 128 - (128 - a) = a < 0$ ($|S| = -a$), откуда $|C(a)| + |S(a)| = (128 + a) + (-a) = 128$.
4. **$a \in (-256, -128]$:** $C(a) = 128 + a \le 0$ ($|C| = -a - 128$). При $a = -128$ имеем $\mathrm{wrap}_{512}(-256) = 256 \implies S(-128) = -128$ ($0 + 128 = 128$). При $a < -128$ имеем $a - 128 \in (-384, -256) \implies \mathrm{wrap}_{512}(a - 128) = a + 384 \in (128, 256) \implies S(a) = 128 - (a + 384) = -256 - a < 0$ ($|S| = 256 + a$), откуда $|C(a)| + |S(a)| = (-a - 128) + (256 + a) = 128$.

Во всех случаях $|C(A)| + |S(A)| = 128$.

## Следствия (где используется)

- [09a. Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](09a-a5-vacuum-floor.md)
- [12c. Теорема A9: дискретные условия Коши–Римана и пифагоров ротатор](12c-a9-discrete-cauchy-riemann.md)
- [22d. Химическая связь, седло переходного состояния |A^‡| = 128 и закон Гесса](22d-chemical-bond-saddle-128-and-hess-law.md)
- [22e. Когерентное схлопывание барьера реакции на угле A_coh = 139](22e-coherent-barrier-collapse-139.md)
- [23b. Запрет частиц тёмной материи (D_dark = 0) и голономное гало 16/3](23b-no-dark-matter-and-halo-16-3.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [04b. Вакуумный квант сдвига mu_vac = 1](04b-vacuum-quantum-mu-vac.md) | [05. Шаг эволюции строго по ближайшему двухосевому ребру](05-nearest-edge-step.md) →
