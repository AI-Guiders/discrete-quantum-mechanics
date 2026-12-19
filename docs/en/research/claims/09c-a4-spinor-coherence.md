# 09c. Теорема A4: спинорная когерентность U(1) x SU(2)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [09b. Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](09b-a3-unitarity.md)
- [Спинор (сорт M)](../definitions/spinor-m.md)

## Утверждение

Эволюция одним $9$-битным словом $\Phi \in \mathbb{Z}_{512}$ сохраняет пропорцию амплитуд и разность фаз между компонентами [спинора](../definitions/spinor-m.md) ($A_4$).

## Доказательство (`Machine`): [Машинное доказательство спинорной когерентности A4 в Lean 4 (PolarVerletParabola.lean)](../proofs/09c-a4-spinor-coherence-lean4.md)

*Lean 4:* [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean)

В `lean/MtCarrier/PolarVerletParabola.lean` теорема `a3_a4_from_single_9bit_catalan_word_action` доказывает эквивалентность сохранения пропорции $\mu_0'\mu_1 = \mu_1'\mu_0$, разности фаз $\Delta\varphi$ и общего сдвига на одно слово $\Phi \in \mathbb{Z}_{512}$.

## Доказательство (`Text`): [Текстовое доказательство спинорной когерентности A4](../proofs/09c-a4-spinor-coherence-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. В [09b](../claims/09b-a3-unitarity.md) обе компоненты полярного регистра сдвигаются одним и тем же элементом $\Phi \in \mathbb{Z}_{512}$, что даёт:

    $$
    \mu_0' \mu_1 = \mu_1' \mu_0, \qquad \varphi_1' - \varphi_0' \equiv \varphi_1 - \varphi_0 \pmod{512}.
    $$

2. Обратно, в $\mathbb{Z}^4$ при $\mu_c, \mu_c' \ge 1$ система из [09b](../claims/09b-a3-unitarity.md) и этих двух равенств однозначно фиксирует полярный шаг без амплитудного дрейфа ($\mu_0'=\mu_0,\ \mu_1'=\mu_1,\ \Delta\varphi_0 \equiv \Delta\varphi_1 \equiv \Phi \pmod{512}$).

## Следствия (где используется)

- [10. Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)
- [11d. Теорема A14: калибровочная U(1)-инвариантность и C/P/T-симметрия](11d-a14-u1-cpt-symmetry.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [09b. Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](09b-a3-unitarity.md) | [10. Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md) →
