# Текстовое доказательство дискретной унитарности A3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [09b. Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](../claims/09b-a3-unitarity.md)
    - **Вид доказательства:** `Text`
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. По замку Каталана $1 + 2^3 = 3^2 = 9$ динамический канал ячейки за один такт переносит одно групповое слово $\Phi \in \mathbb{Z}_{512}$.
2. Групповой сдвиг на $\mathbb{Z}_{512}$ при вакуумном поле [09a](../claims/09a-a5-vacuum-floor.md) оставляет амплитуды $\mu_0, \mu_1$ инвариантными ($\mu_0' = \mu_0,\ \mu_1' = \mu_1$), откуда:

    $$
    \mu_0'^2 + \mu_1'^2 = \mu_0^2 + \mu_1^2.
    $$
