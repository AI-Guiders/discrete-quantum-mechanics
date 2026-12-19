# Число намотки

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Entity` (`Entity`) · **Домен:** `electrodynamics` · **Сорт:** `M|T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Представление в сорте M:** [Число намотки (сорт M)](../definitions/winding-number-m.md)
    - **Представление в сорте T:** [Число намотки (сорт T)](../definitions/winding-number-t.md)
    - **Lean 4:** [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](../definitions/two-sorted-maltsev-model.md)

**Число намотки** — целочисленный топологический инвариант $n \in \mathbb{Z}$, подсчитывающий алгебраическое число полных ориентированных оборотов фазы при обходе замкнутого контура.

## Представления по сортам (сгенерировано из `sort_m` / `sort_t`)

- **Сорт $\mathcal{M}$:** [Число намотки (сорт M)](../definitions/winding-number-m.md) — Целочисленный топологический инвариант n_f = -(d_1 k)_f ∈ Z, равный взятой с обратным знаком когранице частных ветви k_e по границе плакета f.
- **Сорт $\mathcal{T}$:** [Число намотки (сорт T)](../definitions/winding-number-t.md) — Степень гладкого отображения контура в фазовую окружность n = (1 / 2π) ∮ d(arg z) ∈ Z, интерпретируемая как квантованный топологический заряд.

## Следствия (где используется)

- [2026-12-19: Разделение определений по сортам через Entity -> (M, T)](../diary/2026-12-19-entity-and-two-sorted-definitions.md)
