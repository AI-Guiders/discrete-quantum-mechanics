# Теорема A3: дискретная унитарность (сохранение квадратичной нормы)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `18/187` · **Язык:** `ru-RU`

## Предпосылки

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](09a-a5-vacuum-floor.md)

## Утверждение

Действие одного $9$-битного слова $\Phi \in \mathbb{Z}_{512}$ на полярное состояние ячейки сохраняет квадратичную норму $\mu_0'^2 + \mu_1'^2 = \mu_0^2 + \mu_1^2$ ($A_3$).

## Доказательство (`Machine`): [Машинное доказательство A3 и A4 в Lean 4 (PolarVerletParabola.lean)](../proofs/09b-a3-unitarity-lean4.md)

*Lean 4:* [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean) · `a3_unitarity_from_single_9bit_word`

## Доказательство (`Text`): [Текстовое доказательство дискретной унитарности A3](../proofs/09b-a3-unitarity-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

По замку Каталана $1 + 2^3 = 3^2 = 9$ ([03](../claims/03-catalan-equation.md)) и разрядности кольца $\mathbb{Z}_{512}$ ([04a](../claims/04a-z512-phase-ring.md)) динамический канал ячейки за один такт передаёт одно групповое фазовое слово $\Phi \in \mathbb{Z}_{512}$.

В полярном представлении при вакуумном поле $\mu_c \ge 1$ ([09a](../claims/09a-a5-vacuum-floor.md)) действие фазового поворота $\Phi$ сдвигает только фазовые регистры $\varphi_c' \equiv \varphi_c + \Phi \pmod{512}$, оставляя обе амплитуды инвариантными ($\mu_0' = \mu_0$, $\mu_1' = \mu_1$). Следовательно, квадратичная норма состояния сохраняется точно:

$$
\mu_0'^2 + \mu_1'^2 = \mu_0^2 + \mu_1^2.
$$

## Следствия

- [Теорема A4: спинорная когерентность U(1) x SU(2)](09c-a4-spinor-coherence.md)
- [Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)
- [Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md)
- [Лемма: нулевой след безмассовой упругой волны Tr(h^wave) = 0](20-incompressible-traceless-wave-lemma.md)
- [Дискретная теорема Нётер на решётке O_2(3) x Z_512](21d-discrete-noether-theorem.md)
- [Шаг кольца mod 512: факты CL-1 – CL-8](cl-ring-step-eight-facts.md)
- [Несовместимость арифметики IEEE-754 с унитарностью A3 и обратимостью A13](float-arithmetic-axiom-violation.md)
- [Тепловая смерть M-слоя невозможна](heat-death-impossible-m-layer.md)
- [Алгебра Клиффорда–Паули на полярной ячейке](pauli-clifford-algebra-polar-cell.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
