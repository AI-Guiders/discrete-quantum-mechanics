# Световой конус

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Entity` (`Entity`) · **Домен:** `quantum-dynamics` · **Сорт:** `M|T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Представление в сорте M:** [Световой конус (сорт M)](../definitions/light-cone-m.md)
    - **Представление в сорте T:** [Световой конус (сорт T)](../definitions/light-cone-t.md)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Wikidata / Справочники:** [световой конус (`Q1137903`)](https://www.wikidata.org/wiki/Q1137903) · [MathWorld](https://mathworld.wolfram.com/LightCone.html) · [nLab](https://ncatlab.org/nlab/show/light%20cone)

## Предпосылки (сгенерировано из `depends_on`)

- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](../definitions/two-sorted-maltsev-model.md)

**Световой конус** события $e_0 = (x_0, t_0)$ — множество событий пространства-времени (и ограничивающая его гиперповерхность), причинно связанных с $e_0$ посредством сигналов, скорость распространения которых не превышает предельную скорость $c_0$.

## Представления по сортам (сгенерировано из `sort_m` / `sort_t`)

- **Сорт $\mathcal{M}$:** [Световой конус (сорт M)](../definitions/light-cone-m.md) — Множество узлов-событий ГЦК-решётки с расстоянием Кэли d_FCC(x_0, x) <= |t - t_0| (предельная скорость 1 ребро O_2(3) за такт).
- **Сорт $\mathcal{T}$:** [Световой конус (сорт T)](../definitions/light-cone-t.md) — Гиперповерхность и область причинного влияния события в пространстве-времени Минковского (||x - x_0||_2 <= c_0 |t - t_0|), образ дискретного светового конуса при проекции M -> T.

## Следствия (где используется)

- [2026-12-19: Разделение определений по сортам через Entity -> (M, T)](../diary/2026-12-19-entity-and-two-sorted-definitions.md)
