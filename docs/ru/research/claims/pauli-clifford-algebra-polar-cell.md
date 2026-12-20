# Алгебра Клиффорда–Паули на полярной ячейке

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `117/136` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](09b-a3-unitarity.md)
- [Теорема A4: спинорная когерентность U(1) x SU(2)](09c-a4-spinor-coherence.md)
- [Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md)

На нормированной полярной ячейке $(\mu_0, \varphi_0, \mu_1, \varphi_1)$ операторы перестановки компонент $\sigma_1$, фазового сдвига $\sigma_3$ и полуоборота $R_\pi$ удовлетворяют:


$$
\sigma_1^2 = I, \qquad \sigma_3^2 = I, \qquad R_\pi^2 = I, \qquad \sigma_1 \sigma_3 = R_\pi \sigma_3 \sigma_1,
$$


а также сохраняют квадратичную норму $\mu_0^2 + \mu_1^2$ и инвариантность ограничения четверть-диска $A_7$.

## Доказательство (`Machine`): [Формальная верификация алгебры Клиффорда–Паули на полярной ячейке в Lean 4](../proofs/pauli-clifford-algebra-polar-cell-lean4.md)

*Lean 4:* [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean) · `pauli_clifford_algebra_on_polar_cell`

## Доказательство (`Text`): [Вывод алгебры Клиффорда–Паули на полярной ячейке](../proofs/pauli-clifford-algebra-polar-cell-text.md)

*Lean 4:* [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean)

На нормированной полярной ячейке $(\mu_0, \varphi_0, \mu_1, \varphi_1)$:


1.  оператор $\sigma_1$ переставляет спинорные компоненты $(\mu_0, \varphi_0) \leftrightarrow (\mu_1, \varphi_1)$, откуда $\sigma_1^2 = I$ и $\mu_0^2 + \mu_1^2$ инвариантно;
2.  оператор $\sigma_3$ сдвигает фазу второй компоненты на $\Phi_{\mathrm{Pauli}} = 256 \pmod{512}$, а $R_\pi$ — обе компоненты на $256 \pmod{512}$, откуда $\sigma_3^2 = I$, $R_\pi^2 = I$ и $\sigma_1 \sigma_3 = R_\pi \sigma_3 \sigma_1$;
3.  поскольку амплитуды $|\mu_0|, |\mu_1|$ и фазовые остатки сохраняются в пределах четверть-диска, предикат потолка $A_7$ инвариантен под действием $\sigma_1, \sigma_2, \sigma_3$.

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
