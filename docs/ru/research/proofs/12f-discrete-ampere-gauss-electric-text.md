# Текстовое доказательство второй пары Максвелла на решётке

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [12f. Вторая пара Максвелла как тождество скачков ветви k_e и n_f](../claims/12f-discrete-ampere-gauss-electric.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. Из разложения связности $(d_0\varphi)_e = 512\,k_e + A_e$ ([определение](../definitions/gauge-connection-m.md)) следует $E_e = -\Delta_t A_e = -(d_0\,\Delta_t\varphi)_e + 512\,\Delta_t k_e$; применение линейного оператора $d_0^\dagger$ даёт первое тождество (дискретный закон Гаусса для $E_e$).
2. Подстановка $B_f = 512\,n_f$ ([12a](../claims/12a-a10-flux-quantization.md)) и $\Delta_t E_e = -\Delta_t^2 A_e$ в $d_1^\dagger B - \Delta_t E$ немедленно даёт $512\,(d_1^\dagger n)_e + (\Delta_t^2 A)_e$: в областях без вихрей ($n_f = 0$) правая волновая часть свободна от источников, а при $n_f \ne 0$ ротор $512\,(d_1^\dagger n)_e$ выступает источником тока.
