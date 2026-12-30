# Инвариант относительной спинорной фазы Δφ = φ₁ − φ₀ и заморозка срабатываний Паули

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `180/199` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)
- [Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md)
- [Полупорог плотности Паули P_Pauli(3) = 2048](../definitions/pauli-density-threshold.md)

## Утверждение

В текущем двухканальном обратимом шаге Верле (`c-physics/src/dqm.c`: `dqm_verlet_step`; `python-physics/mt_ca/carrier_core.py`: `polar_step_core`), где один и тот же скалярный импульс `gate` прибавляется к обеим фазам $(\varphi_0, \varphi_1)$:

1.  **Точное сокращение `gate`:**
    
    $$
    \Delta\varphi(t+1) = 2\,\Delta\varphi(t) - \Delta\varphi(t-1), \qquad \Delta\varphi(t) := \varphi_1(t) - \varphi_0(t).
    $$

2.  **Сохранение относительной фазовой скорости $v(t) := \Delta\varphi(t) - \Delta\varphi(t-1)$:**
    
    $$
    v(t+1) = v(t) \equiv v_0 \quad\text{при любой последовательности импульсов } g(t).
    $$

3.  **Замкнутый баллистический закон на $\mathbb{Z}_{512}$:**
    
    $$
    \Delta\varphi(t) \equiv \Delta\varphi(0) + t \cdot v_0 \pmod{512}.
    $$

4.  **Заморозка затвора Паули при $v_0 = 0$ (в т. ч. при старте `past = curr`):**
    поскольку $\mu_0, \mu_1$ также сохраняются шагом Верле, предикат срабатывания Паули в каждой отдельной ячейке (а значит, и полное число `pauli_cells`) строго инвариантен на всех тактах $t \in \mathbb{N}$.

## Следствие для кинетики и критерия Лоусона

Чтобы `pauli_cells` изменялся во времени (давал «дышащую» кинетику рождения/гашения активных ячеек), необходимо либо ненулевое $v_0 \ne 0$ (тогда ячейки периодически проходят через 81-состояние окна Паули с периодом, делящим `512`), либо несимметричная связь между спинорными каналами `p0` и `p1` (добавление разных `g0, g1`).

## Доказательство (`Lean4`): [Машинное доказательство инварианта относительной спинорной фазы (SpinorRelativePhaseInvariant.lean)](../proofs/spinor-relative-phase-invariant-lean4.md)

*Lean 4:* [`lean/MtCarrier/SpinorRelativePhaseInvariant.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/SpinorRelativePhaseInvariant.lean)

Файл: `lean/MtCarrier/SpinorRelativePhaseInvariant.lean` (зарегистрирован в `lean/MtCarrier.lean`, чистый контур 1B: `0 Mathlib`, `0 Classical.choice`, `0 sorryAx`).

Сборка: `lake -d lean build MtCarrier.SpinorRelativePhaseInvariant` — **`Build completed successfully (3 jobs)`**, 0 предупреждений.

| Теорема | Что доказывает | Аксиомы |
| --- | --- | --- |
| `verlet_gate_cancels_int` | `relP (stepPair s g) = 2 * relP s - relQ s` | `[propext, Quot.sound]` |
| `relVel_conserved` | `relVel (stepPair s g) = relVel s` | `[propext, Quot.sound]` |
| `relPhase_constant_velocity` | `Δφ(t) = Δφ(0) + t * v₀` для любой последовательности `gs` | `[propext, Quot.sound]` |
| `relPhase_frozen_of_v0_zero` | `v₀ = 0 ⇒ Δφ(t) = Δφ(0)` | `[propext, Quot.sound]` |
| `relPhase_constant_velocity_mod` | точное сравнение `mod M` (в т. ч. `M = 512`) | `[propext, Quot.sound]` |
| `pauli_firing_invariant_zero_v0` | строгая инвариантность предиката Паули при `v₀ = 0` | `[propext, Quot.sound]` |

## Доказательство (`Text`): [Текстовое доказательство инварианта относительной спинорной фазы Δφ](../proofs/spinor-relative-phase-invariant-text.md)

1.  По определению прямого шага Верле (`dqm_verlet_step`, `polar_step_core`):
    $$p_0' = 2 p_0 - q_0 + g, \qquad p_1' = 2 p_1 - q_1 + g, \qquad q_0' = p_0, \qquad q_1' = p_1.$$

2.  Вычитая первое уравнение из второго, получаем точное сокращение нелинейного импульса $g$:
    $$p_1' - p_0' = 2(p_1 - p_0) - (q_1 - q_0) \implies \Delta\varphi' = 2\,\Delta\varphi - \Delta\varphi_{\mathrm{past}}.$$

3.  Для относительной скорости $v = \Delta\varphi - \Delta\varphi_{\mathrm{past}}$:
    $$v' = \Delta\varphi' - \Delta\varphi = (2\Delta\varphi - \Delta\varphi_{\mathrm{past}}) - \Delta\varphi = \Delta\varphi - \Delta\varphi_{\mathrm{past}} = v.$$

4.  Индукцией по числу тактов $t$ получаем замкнутый закон $\Delta\varphi(t) = \Delta\varphi(0) + t \cdot v_0$ в $\mathbb{Z}$, а после взятия остатка — $\Delta\varphi(t) \equiv \Delta\varphi(0) + t \cdot v_0 \pmod{512}$.

5.  При $v_0 = 0$ (в частности при инициализации `past = curr`) имеем $\Delta\varphi(t) = \Delta\varphi(0)$ при любом $t$. Так как амплитуды $\mu_0, \mu_1$ не изменяются шагом Верле, любой предикат Паули, зависящий только от $(\mu_0, \mu_1, \Delta\varphi)$, строго инвариантен на всех тактах.

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
