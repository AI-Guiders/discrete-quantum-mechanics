# Калибровочная связность

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Entity` (`Entity`) · **Домен:** `electrodynamics` · **Сорт:** `M|T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Представление в сорте M:** [Калибровочная связность (сорт M)](../definitions/gauge-connection-m.md)
    - **Представление в сорте T:** [Калибровочная связность (сорт T)](../definitions/gauge-connection-t.md)
    - **Lean 4:** [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](../definitions/two-sorted-maltsev-model.md)

**Калибровочная связность** — геометрический объект (коцепь или дифференциальная форма), задающий правило параллельного переноса фазы поля при локальной калибровочной симметрии.

## Представления по сортам (сгенерировано из `sort_m` / `sort_t`)

- **Сорт $\mathcal{M}$:** [Калибровочная связность (сорт M)](../definitions/gauge-connection-m.md) — Целочисленная 1-коцепь A_e ∈ (-256, +256] на ориентированных рёбрах ГЦК-решётки, задаваемая сдвинутым остатком деления (d_0 φ)_e на 512.
- **Сорт $\mathcal{T}$:** [Калибровочная связность (сорт T)](../definitions/gauge-connection-t.md) — Калибровочный 4-потенциал A_μ(x) электромагнитного поля в пространстве-времени макроприбора — образ 1-коцепи A_e при проекции M -> T.
