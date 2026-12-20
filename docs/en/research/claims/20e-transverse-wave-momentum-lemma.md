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

## Доказательство (`Text`): [Вывод поперечности k_j A_ij = 0 из сохранения импульса и тензора напряжений](../proofs/20e-transverse-wave-momentum-lemma-text.md)

*Источник:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1. В макроскопической линейной теории упругости океана ([20a](../claims/20a-gravity-elastic-regge-einstein.md), [19a](../claims/19a-navier-stokes-and-vortex-regularization.md)) изотропный тензор напряжений выражается через деформацию $h_{ij}$ формулой Ламе $\sigma_{ij} = \lambda\,\delta_{ij}\operatorname{Tr}(h) + 2\mu\,h_{ij}$ с ненулевым модулем сдвига $\mu > 0$.
2. В свободной волне без внешних массовых источников и без продольного переноса импульса дивергенция сдвиговых напряжений на фронте равна нулю: $\partial_j \sigma_{ij} = 0$ (иначе возникало бы продольное ускорение $\partial_t \pi_i \ne 0$ вдоль $\mathbf{k}$). При $\operatorname{Tr}(h) = 0$ и $\mu > 0$ это сводится к $\partial_j h_{ij} = 0$.
3. Подстановка плоской волны $h_{ij}(x, t) = \operatorname{Re}\bigl(A_{ij}\,e^{i(\mathbf{k}\cdot\mathbf{x} - \omega t)}\bigr)$ заменяет $\partial_j$ на $i k_j$, что даёт $d = 3$ независимых линейных условия поперечности:

    $$
    k_j A_{ij} = 0 \qquad (i = 1, 2, 3).
    $$

    При выборе оси $z$ вдоль волнового вектора $\mathbf{k} = (0, 0, k)$ ($k \ne 0$) отсюда следует $A_{13} = A_{23} = A_{33} = 0$ (и $A_{31} = A_{32} = 0$).

## Следствия (где используется)

- [20c. Две поперечные поляризации гравитационных волн (+, x)](20c-gravitational-waves-two-polarizations.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [20d. Отсутствие вакуумной катастрофы (Lambda_M = 0) и горизонтная кривизна пузыря](20d-vacuum-catastrophe-cancellation-and-horizon-lambda.md) | [20f. Лемма: симметрия тензора деформации h_ij и 6 степеней свободы](20f-symmetric-strain-tensor-dof-lemma.md) →
