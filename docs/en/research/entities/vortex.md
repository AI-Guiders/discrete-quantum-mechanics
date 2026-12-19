# Вихрь

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Entity` (`Entity`) · **Домен:** `electrodynamics` · **Сорт:** `M|T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Представление в сорте M:** [Вихрь (сорт M)](../definitions/vortex-m.md)
    - **Представление в сорте T:** [Вихрь (сорт T)](../definitions/vortex-t.md)
    - **Lean 4:** [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](../definitions/two-sorted-maltsev-model.md)

**Вихрь** — локализованный топологический дефект фазового поля с ненулевым циркуляционным квантом (числом намотки $n \in \mathbb{Z} \setminus \{0\}$), не сводимый к безысточниковой волне непрерывной деформацией.

## Представления по сортам (сгенерировано из `sort_m` / `sort_t`)

- **Сорт $\mathcal{M}$:** [Вихрь (сорт M)](../definitions/vortex-m.md) — Локализованный топологический дефект на плакетах ГЦК-решётки с n_f != 0, образующий замкнутую вихревую нить (кольцо) без концов.
- **Сорт $\mathcal{T}$:** [Вихрь (сорт T)](../definitions/vortex-t.md) — Квантованная вихревая трубка, вихревой солитон или локализованный носитель квантованного заряда Q = n e_0 в макроскопическом поле.

## Следствия (где используется)

- [2026-12-19: Разделение определений по сортам через Entity -> (M, T)](../diary/2026-12-19-entity-and-two-sorted-definitions.md)
