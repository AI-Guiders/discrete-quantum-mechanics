# Машинное доказательство коммутативности B_N (HolonomyMaxwell.lean)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `model-theory` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [14. Точная коммутативность оператора измерения B_N при конечном N >= 1](../claims/14-measurement-commutativity-bn.md)
    - **Вид доказательства:** `Machine`
    - **Прувер / верификатор:** `Lean 4`
    - **Файл:** [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean)
    - **Теорема:** `instrument_convolution_plaquette_flux_exact, instrument_convolution_gauss_monopole_free_exact, instrument_convolution_faraday_law_exact`

Формальная верификация точной перестановочности конечной свёртки $\mathcal{B}_N$ с законами Гаусса, Фарадея и квантованием потока.
