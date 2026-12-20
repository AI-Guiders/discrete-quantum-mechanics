# Вывод поперечности k_j A_ij = 0 из сохранения импульса div pi = 0

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `gravity` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [20e. Лемма: поперечность упругой волны k_j A_ij = 0 из сохранения импульса](../claims/20e-transverse-wave-momentum-lemma.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1. В линейном упругом приближении на однородном фоне ([20a](../claims/20a-gravity-elastic-regge-einstein.md), [19a](../claims/19a-navier-stokes-and-vortex-regularization.md)) плотность потока импульса без источников удовлетворяет локальному закону сохранения $\partial_t \pi_i + \partial_j \sigma_{ij} = 0$.
2. Для свободной сдвиговой безмассовой волны с $\omega = c|\mathbf{k}|$ и $\delta\rho = 0$ (статический поток через стационарную волну отсутствует, $\partial_t \pi_i$ на волновой гармонике сводится к продольному переносу $\partial_j \pi_{ij} = 0$ с $\pi_{ij} \propto \partial_t h_{ij}$). Подстановка плоской волны $h_{ij}(x, t) = \operatorname{Re}\bigl(A_{ij}\,e^{i(\mathbf{k}\cdot\mathbf{x} - \omega t)}\bigr)$ при $\omega \ne 0$ заменяет производные на множители $\partial_t \mapsto -i\omega$, $\partial_j \mapsto i k_j$:

    $$
    \partial_j \pi_{ij} = 0 \quad\Longrightarrow\quad \omega\,k_j A_{ij} = 0 \quad\stackrel{\omega \ne 0}{\Longrightarrow}\quad k_j A_{ij} = 0 \quad (i = 1, 2, 3).
    $$

3. Выбирая ось $z$ вдоль волнового вектора $\mathbf{k} = (0, 0, k)$ ($k \ne 0$), получаем три независимых линейных уравнения $k A_{i3} = 0$, откуда $A_{13} = A_{23} = A_{33} = 0$ (и по симметрии $A_{31} = A_{32} = 0$).
