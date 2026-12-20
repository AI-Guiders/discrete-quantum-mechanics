# 20e. Лемма: поперечность упругой волны k_j A_ij = 0 из сохранения импульса

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Lemma`) · **Домен:** `gravity` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [20a. Гравитация как упругая деформация океана и дискретный тензор Эйнштейна](20a-gravity-elastic-regge-einstein.md)
- [19a. Гидродинамический предел Навье–Стокса и снятие вихревой сингулярности](19a-navier-stokes-and-vortex-regularization.md)

## Утверждение

Если на однородном фоне кубооктаэдрического океана ([20a](20a-gravity-elastic-regge-einstein.md)) без внешних источников распространяется плоская линейная волна деформации $h_{ij}(x, t) = \operatorname{Re}\bigl(A_{ij}\,e^{i(\mathbf{k}\cdot\mathbf{x} - \omega t)}\bigr)$ с ненулевым волновым вектором $\mathbf{k} \ne 0$, то из макроскопического закона сохранения импульса ([19a](19a-navier-stokes-and-vortex-regularization.md)) следует $d = 3$ независимых условия поперечности:

$$
k_j A_{ij} = 0 \qquad (i = 1, 2, 3),
$$

которые исключают все $d = 3$ продольные компоненты тензора амплитуд (в системе координат с $\mathbf{k} = (0, 0, k)$ это $A_{13} = A_{23} = A_{33} = 0$).

## Доказательство (`Text`): [Вывод поперечности k_j A_ij = 0 из сохранения импульса div pi = 0](../proofs/20e-transverse-wave-momentum-lemma-text.md)

*Источник:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1. В линейном упругом приближении на однородном фоне ([20a](../claims/20a-gravity-elastic-regge-einstein.md), [19a](../claims/19a-navier-stokes-and-vortex-regularization.md)) плотность потока импульса без источников удовлетворяет локальному закону сохранения $\partial_t \pi_i + \partial_j \sigma_{ij} = 0$.
2. Для свободной сдвиговой безмассовой волны с $\omega = c|\mathbf{k}|$ и $\delta\rho = 0$ (статический поток через стационарную волну отсутствует, $\partial_t \pi_i$ на волновой гармонике сводится к продольному переносу $\partial_j \pi_{ij} = 0$ с $\pi_{ij} \propto \partial_t h_{ij}$). Подстановка плоской волны $h_{ij}(x, t) = \operatorname{Re}\bigl(A_{ij}\,e^{i(\mathbf{k}\cdot\mathbf{x} - \omega t)}\bigr)$ при $\omega \ne 0$ заменяет производные на множители $\partial_t \mapsto -i\omega$, $\partial_j \mapsto i k_j$:

    $$
    \partial_j \pi_{ij} = 0 \quad\Longrightarrow\quad \omega\,k_j A_{ij} = 0 \quad\stackrel{\omega \ne 0}{\Longrightarrow}\quad k_j A_{ij} = 0 \quad (i = 1, 2, 3).
    $$

3. Выбирая ось $z$ вдоль волнового вектора $\mathbf{k} = (0, 0, k)$ ($k \ne 0$), получаем три независимых линейных уравнения $k A_{i3} = 0$, откуда $A_{13} = A_{23} = A_{33} = 0$ (и по симметрии $A_{31} = A_{32} = 0$).

## Следствия (где используется)

- [20c. Две поперечные поляризации гравитационных волн (+, x)](20c-gravitational-waves-two-polarizations.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [20d. Отсутствие вакуумной катастрофы (Lambda_M = 0) и горизонтная кривизна пузыря](20d-vacuum-catastrophe-cancellation-and-horizon-lambda.md) | [20c. Две поперечные поляризации гравитационных волн (+, x)](20c-gravitational-waves-two-polarizations.md) →
