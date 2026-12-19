# Текстовое доказательство дискретного закона Фарадея

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [12e. Дискретный закон Фарадея на гранях решётки](../claims/12e-discrete-faraday-law.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. Кограничный оператор $d_1 : C^1 \to C^2$ ([оператор](../operators/coboundary-operators.md)) линеен и не зависит от дискретного времени $t \in \mathbb{Z}$, поэтому он перестановочен с конечной разностью $\Delta_t$: $\Delta_t (d_1 A)_f = (d_1\,\Delta_t A)_f$.
2. Подставляя $B_f = (d_1 A)_f$ и $E_e = -\Delta_t A_e$, получаем $\Delta_t B_f + (d_1 E)_f = \Delta_t(d_1 A)_f - (d_1\,\Delta_t A)_f \equiv 0$ (в терминах чисел намотки и электрической циркуляции: $\Delta_t n_f = -(d_1 E)_f / 512$).
