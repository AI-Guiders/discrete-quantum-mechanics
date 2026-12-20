# 12e. Дискретный закон Фарадея на гранях решётки

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [12a. Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md)
- [Калибровочная связность (сорт M)](../definitions/gauge-connection-m.md)
- [Голономия (сорт M)](../definitions/holonomy-m.md)
- [Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)](../operators/coboundary-operators.md)

## Утверждение

Для $1$-коцепи [калибровочной связности ($\mathcal{M}$)](../definitions/gauge-connection-m.md) $A_e \in (-256, +256]$, дискретного электрического поля на ребре $E_e := -\Delta_t A_e$ и [плакетной голономии ($\mathcal{M}$)](../definitions/holonomy-m.md) $B_f := (d_1 A)_f = 512\,n_f$ на каждой грани $f \in 8\triangle \cup 6\square$ выполняется точный дискретный закон Фарадея:

$$
\Delta_t B_f + (d_1 E)_f \equiv 0.
$$

## Доказательство (`Machine`): [Машинное доказательство закона Фарадея (HolonomyMaxwell.lean)](../proofs/12e-discrete-faraday-law-lean4.md)

*Lean 4:* [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean) · `instrument_convolution_faraday_law_exact`

Формальная верификация дискретного закона Фарадея $\Delta_t B_f + (d_1 E)_f \equiv 0$ в целых числах.

## Доказательство (`Text`): [Текстовое доказательство дискретного закона Фарадея](../proofs/12e-discrete-faraday-law-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. Для каждой ориентированной грани $f \in 8\triangle \cup 6\square$ с границей $\partial f = \sum_{e \in \partial f} \sigma_{f,e}\,e$ ($\sigma_{f,e} \in \{+1, -1\}$) плакетная голономия на такте $t$ равна:

    $$
    B_f(t) = (d_1 A)_f(t) = \sum_{e \in \partial f} \sigma_{f,e}\,A_e(t).
    $$

2. Поскольку ориентация рёбер $\sigma_{f,e}$ фиксирована геометрией решётки и не зависит от такта $t$, временна́я разность $\Delta_t B_f(t) := B_f(t + 1) - B_f(t)$ перестановочна с суммированием по $\partial f$:

    $$
    \Delta_t B_f(t) = \sum_{e \in \partial f} \sigma_{f,e}\,\bigl(A_e(t + 1) - A_e(t)\bigr) = \sum_{e \in \partial f} \sigma_{f,e}\,(\Delta_t A)_e(t).
    $$

3. Подставляя определение дискретного электрического поля $E_e(t) := -(\Delta_t A)_e(t)$, получаем:

    $$
    \Delta_t B_f(t) = -\sum_{e \in \partial f} \sigma_{f,e}\,E_e(t) = -(d_1 E)_f(t) \quad\Longrightarrow\quad \Delta_t B_f(t) + (d_1 E)_f(t) \equiv 0.
    $$

## Следствия (где используется)

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [12d. Теорема A12: макроизотропия дискретного лапласиана](12d-a12-macro-isotropy.md) | [12f. Вторая пара Максвелла как тождество скачков ветви k_e и n_f](12f-discrete-ampere-gauss-electric.md) →
