# 12f. Вторая пара Максвелла как тождество скачков ветви k_e и n_f

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [12a. Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md)
- [Калибровочная связность (сорт M)](../definitions/gauge-connection-m.md)
- [Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)](../operators/coboundary-operators.md)

## Утверждение

При сопряжённых кограничных операторах $d_0^\dagger = -\operatorname{div}_{\mathrm{disc}}$ (сумма по звезде узла) и $d_1^\dagger = \operatorname{curl}_{\mathrm{disc}}$ (сумма по граням, примыкающим к ребру) поля $E_e = -\Delta_t A_e$ и $B_f = (d_1 A)_f = 512\,n_f$ удовлетворяют тождествам второй пары Максвелла, где роль источников играют скачки целого частного $k_e$ и числа намотки $n_f$:

$$
(d_0^\dagger E)_x = -(d_0^\dagger d_0\,\Delta_t\varphi)_x + 512\,\Delta_t(d_0^\dagger k)_x, \qquad
(d_1^\dagger B - \Delta_t E)_e = 512\,(d_1^\dagger n)_e + (\Delta_t^2 A)_e.
$$

## Доказательство (`TextProof`)

1. Из разложения связности $(d_0\varphi)_e = 512\,k_e + A_e$ ([определение](../definitions/gauge-connection-m.md)) следует $E_e = -\Delta_t A_e = -(d_0\,\Delta_t\varphi)_e + 512\,\Delta_t k_e$; применение линейного оператора $d_0^\dagger$ даёт первое тождество (дискретный закон Гаусса для $E_e$).
2. Подстановка $B_f = 512\,n_f$ ([12a](12a-a10-flux-quantization.md)) и $\Delta_t E_e = -\Delta_t^2 A_e$ в $d_1^\dagger B - \Delta_t E$ немедленно даёт $512\,(d_1^\dagger n)_e + (\Delta_t^2 A)_e$: в областях без вихрей ($n_f = 0$) правая волновая часть свободна от источников, а при $n_f \ne 0$ ротор $512\,(d_1^\dagger n)_e$ выступает источником тока.

## Следствия (где используется)

- [12g. Тождественное сохранение вихревого заряда без внешних источников](12g-discrete-charge-conservation.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [12e. Дискретный закон Фарадея на гранях решётки](12e-discrete-faraday-law.md) | [12g. Тождественное сохранение вихревого заряда без внешних источников](12g-discrete-charge-conservation.md) →
