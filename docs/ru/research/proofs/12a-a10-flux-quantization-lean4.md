# Машинное доказательство A10 (HolonomyMaxwell.lean)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [12a. Теорема A10: целочисленное квантование потока и заряда](../claims/12a-a10-flux-quantization.md)
    - **Вид доказательства:** `Machine`
    - **Прувер / верификатор:** `Lean 4`
    - **Файл:** [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean)
    - **Теорема:** `plaquette_flux_eq_512_mul_winding, discrete_gauss_cube_divergence_zero`

Формальная верификация тождества $(d_1 A)_f = 512\,n_f$ и дискретного закона Гаусса $\operatorname{div}_{\mathrm{cube}} n_f = 0$ в целых числах (без вещественных чисел и `sorry`).
