# 12e. Дискретный закон Фарадея на гранях решётки

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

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

## Доказательство (`TextProof`)

1. Кограничный оператор $d_1 : C^1 \to C^2$ ([оператор](../operators/coboundary-operators.md)) линеен и не зависит от дискретного времени $t \in \mathbb{Z}$, поэтому он перестановочен с конечной разностью $\Delta_t$: $\Delta_t (d_1 A)_f = (d_1\,\Delta_t A)_f$.
2. Подставляя $B_f = (d_1 A)_f$ и $E_e = -\Delta_t A_e$, получаем $\Delta_t B_f + (d_1 E)_f = \Delta_t(d_1 A)_f - (d_1\,\Delta_t A)_f \equiv 0$ (в терминах чисел намотки и электрической циркуляции: $\Delta_t n_f = -(d_1 E)_f / 512$).

## Следствия (где используется)

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [12d. Теорема A12: макроизотропия дискретного лапласиана](12d-a12-macro-isotropy.md) | [12f. Вторая пара Максвелла как тождество скачков ветви k_e и n_f](12f-discrete-ampere-gauss-electric.md) →
