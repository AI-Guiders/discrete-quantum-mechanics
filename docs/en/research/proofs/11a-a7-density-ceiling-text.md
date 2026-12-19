# Текстовое доказательство потолка плотности четверть-диска A7

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [11a. Теорема A7: потолок плотности четверть-диска rho_q <= 4096](../claims/11a-a7-density-ceiling.md)
    - **Вид доказательства:** `Text`
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. Из разбиения $9$-битного регистра ($3 + 6$ бит, [04a](../claims/04a-z512-phase-ring.md)) дробная мантисса амплитуды ограничена $K_P = 2^6 = 64$.
2. По [09b](../claims/09b-a3-unitarity.md) амплитуды $\mu_c$ сохраняются при эволюции, поэтому потолок четверть-диска инвариантен во времени:

    $$
    \rho_q = \mu_0^2 + \mu_1^2 \le K_P^2 = 4096.
    $$
