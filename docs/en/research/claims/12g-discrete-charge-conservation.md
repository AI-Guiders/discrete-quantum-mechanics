# 12g. Тождественное сохранение вихревого заряда без внешних источников

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [12f. Вторая пара Максвелла как тождество скачков ветви k_e и n_f](12f-discrete-ampere-gauss-electric.md)
- [Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)](../operators/coboundary-operators.md)

## Утверждение

На любой конфигурации поля $\varphi : \Lambda_{\mathrm{FCC}} \to \mathbb{Z}$ дивергенция вихревого тока $d_1^\dagger B$ тождественно обращается в нуль без привлечения внешних источников или граничных условий:

$$
d_0^\dagger(d_1^\dagger B) = 512\,(d_0^\dagger d_1^\dagger n) \equiv 0.
$$

## Доказательство (`TextProof`)

1. По свойству [кограничных операторов](../operators/coboundary-operators.md) комплекс де Рама точен на рёбрах и гранях: $d_1 \circ d_0 = 0$.
2. Переход к сопряжённым операторам даёт $d_0^\dagger \circ d_1^\dagger = (d_1 \circ d_0)^\dagger \equiv 0$. Применяя это тождество к $B_f = 512\,n_f$ из [12f](12f-discrete-ampere-gauss-electric.md), получаем $d_0^\dagger(d_1^\dagger B) \equiv 0$.

## Следствия (где используется)

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [12f. Вторая пара Максвелла как тождество скачков ветви k_e и n_f](12f-discrete-ampere-gauss-electric.md) | [13. Сохранение информации, периодичность и возврат Пуанкаре](13-bijection-and-poincare-recurrence.md) →
