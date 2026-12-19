# 12e. Полная система дискретных уравнений Максвелла на решётке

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

Для $1$-коцепи [калибровочной связности ($\mathcal{M}$)](../definitions/gauge-connection-m.md) $A_e \in (-256, +256]$, дискретного электрического поля на ребре $E_e := -\Delta_t A_e$ и [плакетной голономии ($\mathcal{M}$)](../definitions/holonomy-m.md) $B_f := (d_1 A)_f = 512\,n_f$ на каждой клетке комплекса $\Lambda_{\mathrm{FCC}}$ выполняются четыре точных дискретных уравнения:

1. **Закон Фарадея:** $\Delta_t B_f + (d_1 E)_f \equiv 0$.
2. **Закон Гаусса для магнитного потока:** $(d_2 B)_{\mathrm{cube}} = 512 \sum_{f \in \partial\mathrm{cube}} n_f \equiv 0$.
3. **Вторая пара Максвелла (как тождество скачков ветви $k_e$ и $n_f$):**

    $$
    (d_0^\dagger E)_x = -(d_0^\dagger d_0\,\Delta_t\varphi)_x + 512\,\Delta_t(d_0^\dagger k)_x, \qquad
    (d_1^\dagger B - \Delta_t E)_e = 512\,(d_1^\dagger n)_e + (\Delta_t^2 A)_e.
    $$

4. **Тождественное сохранение заряда:** $d_0^\dagger(d_1^\dagger B) = 512\,(d_0^\dagger d_1^\dagger n) \equiv 0$.

## Доказательство (`TextProof`)

1. Линейность [кограничных операторов](../operators/coboundary-operators.md) $d_1$ и разностного оператора $\Delta_t$ даёт перестановочность $\Delta_t (d_1 A)_f - (d_1\,\Delta_t A)_f = 0$, откуда $\Delta_t B_f + (d_1 E)_f \equiv 0$.
2. По [12a](12a-a10-flux-quantization.md) каждое ребро входит в границу замкнутой оболочки с противоположными ориентациями, поэтому $d_2 \circ d_1 = 0$ и $(d_2 B)_{\mathrm{cube}} \equiv 0$.
3. Подстановка $E_e = -(d_0\,\Delta_t\varphi)_e + 512\,\Delta_t k_e$ и $B_f = 512\,n_f$ в сопряжённые операторы $d_0^\dagger = -\operatorname{div}_{\mathrm{disc}}$ и $d_1^\dagger = \operatorname{curl}_{\mathrm{disc}}$ разлагает вторую пару на гладкую волновую часть и целочисленные источники $k_e, n_f$, а тождество $d_0^\dagger \circ d_1^\dagger = (d_1 \circ d_0)^\dagger \equiv 0$ гарантирует сохранение вихревого тока без внешних источников.

---

← [12d. Теорема A12: макроизотропия дискретного лапласиана](12d-a12-macro-isotropy.md) | [13. Сохранение информации, периодичность и возврат Пуанкаре](13-bijection-and-poincare-recurrence.md) →
