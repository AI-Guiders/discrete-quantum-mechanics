# Текстовое доказательство сохранения вихревого заряда

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [12g. Тождественное сохранение вихревого заряда без внешних источников](../claims/12g-discrete-charge-conservation.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. По свойству [кограничных операторов](../operators/coboundary-operators.md) комплекс де Рама точен на рёбрах и гранях: $d_1 \circ d_0 = 0$.
2. Переход к сопряжённым операторам даёт $d_0^\dagger \circ d_1^\dagger = (d_1 \circ d_0)^\dagger \equiv 0$. Применяя это тождество к $B_f = 512\,n_f$ из [12f](../claims/12f-discrete-ampere-gauss-electric.md), получаем $d_0^\dagger(d_1^\dagger B) \equiv 0$.
