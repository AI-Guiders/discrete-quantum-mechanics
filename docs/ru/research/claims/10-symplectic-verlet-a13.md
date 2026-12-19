# 10. Теорема A13: единственность двухшагового симплектического закона Верле

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [02. Отсутствие внешней памяти у природы и конечность регистра ячейки](../claims/02-no-external-memory-and-finite-register.md)
- [04. Девятибитный регистр Z_512 и вакуумный квант mu_vac = 1](../claims/04-z512-phase-ring.md)
- [09. Теоремы A5, A3, A4: вакуумный пол, унитарность и спинорная когерентность](../claims/09-vacuum-floor-unitarity-spinor-a3-a4-a5.md)

## Утверждение

Двухтактовая рекурсия $(q, p) \mapsto (\alpha q + \beta p + \Phi, q)$ на $\mathbb{Z}_{512}^2$ обратима и сохраняет фазовый объём тогда и только тогда, когда $(\alpha, \beta) = (2, -1)$ ($A_{13}$).

## Доказательство (`TextProof`)

1. В силу [02](02-no-external-memory-and-finite-register.md) эволюция без внешней памяти локально двухтактова и обратима во времени.
2. Отсутствие выделенного абсолютного нуля на циклическом кольце $\mathbb{Z}_{512}$ (сдвиговая инвариантность $(q+1, p+1) \mapsto q'+1$) даёт:

    $$
    \alpha + \beta = 1.
    $$

3. Сохранение ориентированного числа состояний на фазовом торе $\mathbb{Z}_{512}^2$ (единичный симплектический определитель матрицы перехода) даёт:

    $$
    \det \begin{pmatrix} \alpha & \beta \\ 1 & 0 \end{pmatrix} = -\beta = 1 \quad\Longrightarrow\quad \beta = -1,\quad \alpha = 2.
    $$

4. При $(\alpha, \beta) = (2, -1)$ шаг Верле

    $$
    \varphi(t+1) \equiv 2\varphi(t) - \varphi(t-1) + \Phi \pmod{512}
    $$

    обладает точной инволютивной обратимостью (`a13_verlet_from_clock_shift_and_unit_symplectic_det`).

## Следствия (где используется)

- [11. Теоремы A6, A7, A8, A14, A16: потолки кольца, затвор 41, симметрии и запрет Паули](../claims/11-ceilings-symmetry-pauli-a6-a7-a8-a14-a16.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [09. Теоремы A5, A3, A4: вакуумный пол, унитарность и спинорная когерентность](../claims/09-vacuum-floor-unitarity-spinor-a3-a4-a5.md) | [11. Теоремы A6, A7, A8, A14, A16: потолки кольца, затвор 41, симметрии и запрет Паули](../claims/11-ceilings-symmetry-pauli-a6-a7-a8-a14-a16.md) →
