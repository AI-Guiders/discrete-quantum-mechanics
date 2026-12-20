# Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Lemma`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `9/189` · **Язык:** `ru-RU`

## Предпосылки

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)

## Утверждение

На $9$-битном фазовом кольце $\mathbb{Z}_{512}$ ([04a](04a-z512-phase-ring.md "")) со стороной квадранта $Q_\square = 128$ для свёрнутого в $(-256, +256]$ представителя $\mathrm{wrap}_{512}(A) := 256 - ((256 - A) \bmod 512)$ и проекций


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


1.  **$a \in [0, 128]$:** $C(a) = 128 - a \ge 0$, $a - 128 \in [-128, 0] \subset (-256, 256] \implies S(a) = 128 - (128 - a) = a \ge 0$, откуда $|C(a)| + |S(a)| = (128 - a) + a = 128$.
2.  **$a \in (128, 256]$:** $C(a) = 128 - a < 0$ ($|C| = a - 128$), $a - 128 \in (0, 128] \implies S(a) = 128 - (a - 128) = 256 - a \ge 0$, откуда $|C(a)| + |S(a)| = (a - 128) + (256 - a) = 128$.
3.  **$a \in (-128, 0)$:** $C(a) = 128 + a > 0$, $a - 128 \in (-256, -128) \subset (-256, 256] \implies S(a) = 128 - (128 - a) = a < 0$ ($|S| = -a$), откуда $|C(a)| + |S(a)| = (128 + a) + (-a) = 128$.
4.  **$a \in (-256, -128]$:** $C(a) = 128 + a \le 0$ ($|C| = -a - 128$). При $a = -128$ имеем $\mathrm{wrap}_{512}(-256) = 256 \implies S(-128) = -128$ ($0 + 128 = 128$). При $a < -128$ имеем $a - 128 \in (-384, -256) \implies \mathrm{wrap}_{512}(a - 128) = a + 384 \in (128, 256) \implies S(a) = 128 - (a + 384) = -256 - a < 0$ ($|S| = 256 + a$), откуда $|C(a)| + |S(a)| = (-a - 128) + (256 + a) = 128$.


Во всех случаях $|C(A)| + |S(A)| = 128$.

## Следствия

- [Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](09a-a5-vacuum-floor.md)
- [Теорема A9: дискретные условия Коши–Римана и пифагоров ротатор](12c-a9-discrete-cauchy-riemann.md)
- [Когерентное схлопывание барьера реакции на угле A_coh = 139](22e-coherent-barrier-collapse-139.md)
- [Постоянный разностный вронскиан на Z_4Q и формула Ньютона–Лейбница](26a-constant-wronskian-and-newton-leibniz.md)
- [Синглетная корреляция Белла–Вернама на кольце Z/512Z](bell-vernam-singlet-correlation.md)
- [L1-закон сохранения химической связи и седло переходного состояния |A^‡| = 128](chemical-bond-l1-and-saddle-128.md)
- [Куперовский 2e-ротатор на фазовом кольце Z/512Z](cooper-pair-2e-rotator.md)
- [Неупругое внутреннее трение и предел прочности Q_□ = 128](inelastic-friction-and-uts-peak-128.md)
- [Запрет калибровочно-стерильных частиц тёмной материи (D_dark = 0)](no-sterile-dark-matter-particles.md)
- [Функциональная полнота Поста на Z/512Z, редукция 3-SAT и ветвление 7^T](post-completeness-and-3sat-channel-branching.md)
- [Нагрузочная прямая, реактивная ортогональность, выпрямитель Гретца и диагонализация 12 катушек на Z/512Z](rotator-electrical-load-line-and-graetz-rectifier.md)
- [Ряд сферического сжатия Гаусса–Грина, межсферная ёмкость ГЦК и стенка отскока Паули](shell-compression-gauss-flux-and-pauli-rebound.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
