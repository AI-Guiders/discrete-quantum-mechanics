# Вторая пара Максвелла как тождество скачков ветви k_e и n_f

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `31/183` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md)
- [Калибровочная связность (сорт M)](../definitions/gauge-connection-m.md)
- [Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)](../operators/coboundary-operators.md)
- [Сопряжённые кограничные операторы d_0^dagger, d_1^dagger (кодифференциалы)](../operators/codifferential-operators.md)

## Утверждение

При сопряжённых кограничных операторах $d_0^\dagger = -\operatorname{div}_{\mathrm{disc}}$ (сумма по звезде узла) и $d_1^\dagger = \operatorname{curl}_{\mathrm{disc}}$ (сумма по граням, примыкающим к ребру) поля $E_e = -\Delta_t A_e$ и $B_f = (d_1 A)_f = 512\,n_f$ удовлетворяют тождествам второй пары Максвелла, где роль источников играют скачки целого частного $k_e$ и числа намотки $n_f$:


$$
(d_0^\dagger E)_x = -(d_0^\dagger d_0\,\Delta_t\varphi)_x + 512\,\Delta_t(d_0^\dagger k)_x, \qquad
(d_1^\dagger B - \Delta_t E)_e = 512\,(d_1^\dagger n)_e + (\Delta_t^2 A)_e.
$$

## Доказательство (`Text`): [Текстовое доказательство второй пары Максвелла как тождества ветвей](../proofs/12f-discrete-ampere-gauss-electric-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1.  **Электрический закон Гаусса ($d_0^\dagger E$):** из расщепления кограницы фазы $(d_0\varphi)_e = 512\,k_e + A_e$ ([12a](../claims/12a-a10-flux-quantization.md "")) выражаем связность $A_e = (d_0\varphi)_e - 512\,k_e$. Применяя временну́ю разность $-\Delta_t$ и пользуясь перестановочностью $\Delta_t$ с пространственной кограницей $d_0$:
   
       $$
       E_e = -\Delta_t A_e = -\Delta_t(d_0\varphi)_e + 512\,\Delta_t k_e = -(d_0\,\Delta_t\varphi)_e + 512\,\Delta_t k_e.
       $$
   
       Действие линейного сопряжённого оператора $d_0^\dagger = -\operatorname{div}_{\mathrm{disc}}$ (суммирование по звезде узла $x$) даёт первое тождество:
   
       $$
       (d_0^\dagger E)_x = -(d_0^\dagger d_0\,\Delta_t\varphi)_x + 512\,\Delta_t(d_0^\dagger k)_x.
       $$
2.  **Дискретный закон Ампера–Максвелла ($d_1^\dagger B - \Delta_t E$):** по [12a](../claims/12a-a10-flux-quantization.md "") на каждой грани $B_f = (d_1 A)_f = 512\,n_f$, откуда действие сопряжённого оператора $d_1^\dagger = \operatorname{curl}_{\mathrm{disc}}$ на ребро $e$ даёт:
   
       $$
       (d_1^\dagger B)_e = 512\,(d_1^\dagger n)_e.
       $$
   
       С другой стороны, из $E_e = -\Delta_t A_e$ следует $-(\Delta_t E)_e = (\Delta_t^2 A)_e$. Складывая оба выражения, получаем второе тождество:
   
       $$
       (d_1^\dagger B - \Delta_t E)_e = 512\,(d_1^\dagger n)_e + (\Delta_t^2 A)_e.
       $$

## Следствия

- [Тождественное сохранение вихревого заряда без внешних источников](12g-discrete-charge-conservation.md)
- [Классическая электродинамика (уравнения Максвелла)](../theories/classical-electrodynamics.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
