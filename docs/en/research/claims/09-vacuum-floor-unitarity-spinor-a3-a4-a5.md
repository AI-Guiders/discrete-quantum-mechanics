# 09. Теоремы A5, A3, A4: вакуумный пол, унитарность и спинорная когерентность

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [04. Девятибитный регистр Z_512 и вакуумный квант mu_vac = 1](../claims/04-z512-phase-ring.md)
- [06. Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../claims/06-cuboctahedron-o2-3.md)

## Утверждение

Из структуры 9-битного кольца $\mathbb{Z}_{512}$ и грани кубооктаэдра следуют третье начало / вакуумный пол ($A_5$), унитарность ($A_3$) и $U(1) \times SU(2)$ спинорная когерентность ($A_4$).

## Доказательство (`TextProof`)

1. **Вакуумный пол ($A_5$, `a5_vacuum_floor_from_ring_visibility_and_iv263`):** на квадратной грани со стороной квадранта $Q_\square = 128$ выполняется $\ell_1$-тождество $|C(\varphi)| + |S(\varphi)| = 128$. Поэтому норма вектора грани $\mu\bigl(|C(\varphi)| + |S(\varphi)|\bigr) = 128\mu$ строго положительна (512 фаз не схлопываются в ноль) тогда и только тогда, когда:

    $$
    \mu \ge 1.
    $$

2. **Унитарность ($A_3$) и спинорная когерентность ($A_4$, `a3_a4_from_single_9bit_catalan_word_action`):** по замку Каталана $1 + 2^3 = 3^2 = 9$ динамический канал ячейки за один такт переносит одно 9-битное слово $\Phi \in \mathbb{Z}_{512}$. Действие одного группового элемента $\Phi \in \mathbb{Z}_{512}$ на состояние ячейки автоматически сохраняет квадратичную норму ($A_3$) и спинорную пропорцию с разностью фаз ($A_4$):

    $$
    \mu_0'^2 + \mu_1'^2 = \mu_0^2 + \mu_1^2, \qquad \mu_0' \mu_1 = \mu_1' \mu_0, \qquad \varphi_1' - \varphi_0' \equiv \varphi_1 - \varphi_0 \pmod{512}.
    $$

    Обратно, в $\mathbb{Z}^4$ при $\mu_c, \mu_c' \ge 1$ эта система однозначно фиксирует полярный шаг без амплитудного дрейфа ($\mu_0'=\mu_0,\ \mu_1'=\mu_1,\ \Delta\varphi_0 \equiv \Delta\varphi_1 \equiv \Phi \pmod{512}$).

## Следствия (где используется)

- [10. Теорема A13: единственность двухшагового симплектического закона Верле](../claims/10-symplectic-verlet-a13.md)
- [11. Теоремы A6, A7, A8, A14, A16: потолки кольца, затвор 41, симметрии и запрет Паули](../claims/11-ceilings-symmetry-pauli-a6-a7-a8-a14-a16.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [08. Теоремы A1, A2, A15: каузальность, локальность и начальный вектор IV(3) = 263](../claims/08-causal-lattice-a1-a2-a15.md) | [10. Теорема A13: единственность двухшагового симплектического закона Верле](../claims/10-symplectic-verlet-a13.md) →
