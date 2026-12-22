# Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `17/187` · **Язык:** `ru-RU`

## Предпосылки

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Вакуумный квант сдвига mu_vac = 1](04b-vacuum-quantum-mu-vac.md)
- [Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128](04c-square-face-l1-identity.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)

## Утверждение

На квадратной грани со стороной квадранта $Q_\square = 128$ $512$ фаз кольца $\mathbb{Z}_{512}$ не схлопываются в ноль тогда и только тогда, когда амплитуда удовлетворяет условию вакуумного пола $\mu \ge 1$ ($A_5$).

## Доказательство (`Machine`): [Машинное доказательство A5 в Lean 4 (PolarVerletParabola.lean)](../proofs/09a-a5-vacuum-floor-lean4.md)

*Lean 4:* [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean) · `a5_vacuum_floor_from_ring_visibility_and_iv263`

## Доказательство (`Text`): [Доказательство вакуумного пола A5 (mu >= 1)](../proofs/09a-a5-vacuum-floor-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1.  Для произвольной фазы $\varphi \in \mathbb{Z}_{512}$ и целочисленной амплитуды $\mu \in \mathbb{Z}_{\ge 0}$ вектор проекций состояния на квадратной грани $O_2(3)$ равен $\bigl(\mu\,C(\varphi),\; \mu\,S(\varphi)\bigr)$.

2.  По лемме [04c](../claims/04c-square-face-l1-identity.md) выполняется точное $\ell_1$-тождество $|C(\varphi)| + |S(\varphi)| = 128$, поэтому $\ell_1$-норма вектора грани не зависит от фазы $\varphi$ и равна:
    
    $$
    \bigl\|\bigl(\mu\,C(\varphi),\; \mu\,S(\varphi)\bigr)\bigr\|_1 = \mu\,\bigl(|C(\varphi)| + |S(\varphi)|\bigr) = 128\,\mu.
    $$

3.  При $\mu \in \mathbb{Z}_{\ge 0}$ величина $128\,\mu$ отлична от нуля тогда и только тогда, когда $\mu \ge 1$. Тем самым ни одна из $512$ фаз кольца не схлопывается в ноль именно при условии вакуумного пола $\mu \ge 1$.

## Следствия

- [Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](09b-a3-unitarity.md)
- [Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)
- [Гравитация как упругая деформация океана и дискретный тензор Эйнштейна](20a-gravity-elastic-regge-einstein.md)
- [Второе и третье начала термодинамики при обратимой микродинамике](21e-second-and-third-laws-of-thermodynamics.md)
- [Тепловая смерть M-слоя невозможна](heat-death-impossible-m-layer.md)
- [Запрет калибровочно-стерильных частиц тёмной материи (D_dark = 0)](no-sterile-dark-matter-particles.md)
- [Тождественный нуль вакуумной кривизны в сорте M (Lambda_M = 0)](vacuum-curvature-cancellation-lambda-m.md)
- [Оператор упругой деформации и дискретной кривизны Редже–Эйнштейна](../operators/regge-einstein-strain-operator.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
