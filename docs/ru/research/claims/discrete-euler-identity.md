# Дискретная экспонента Эйлера и тождество e^{i pi} + 1 = 0 на L^1-окружности

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `math` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `94/166` · **Язык:** `ru-RU`

## Предпосылки

- [Дискретный ротатор на кольце Z_4Q и целочисленные полярные координаты](../definitions/polar-rotator-zq.md)
- [Параметризация окружности Вейерштрасса и матричное обращение без деления в Q(i, sqrt(d-1))](26b-weierstrass-circle-and-division-free-fields.md)

Для дискретной экспоненты Эйлера $e_Q(\varphi) := \bigl(C_Q(\varphi),\, S_Q(\varphi)\bigr) \in S_{L^1}(Q)$ на циклическом носителе $\mathbb{Z}/4Q\mathbb{Z}$:


1.  сдвиг на четверть периода $\varphi \mapsto \varphi + Q$ реализует оператор мнимой единицы $J$ ($J^2 = -I$):


$$
e_Q(\varphi + Q) = \bigl(-S_Q(\varphi),\, C_Q(\varphi)\bigr) = i\,e_Q(\varphi);
$$


2.  сдвиг на полуоборот $\varphi \mapsto \varphi + 2Q$ удовлетворяет дискретному тождеству Эйлера:


$$
e_Q(\varphi + 2Q) + e_Q(\varphi) = (0, 0), \qquad e_Q(2Q) + (Q, 0) = (0, 0).
$$

## Доказательство (`Machine`): [Формальная верификация дискретного тождества Эйлера в Lean 4](../proofs/discrete-euler-identity-lean4.md)

*Lean 4:* [`lean/MtCarrier/RotatorQuadratureCarrier.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/RotatorQuadratureCarrier.lean) · `wronskian_cube_pi_brackets_verlet_sine_defect_and_euler_norm_scaling`

## Доказательство (`Text`): [Вывод дискретной экспоненты и тождества Эйлера на S_{L^1}(Q)](../proofs/discrete-euler-identity-text.md)

*Lean 4:* [`lean/MtCarrier/RotatorQuadratureCarrier.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/RotatorQuadratureCarrier.lean)

Из определения дискретного ротатора ([определение](../definitions/polar-rotator-zq.md "")) $S_Q(\varphi) = C_Q(\varphi - Q)$ и антипериодичности $C_Q(\varphi + 2Q) = -C_Q(\varphi)$:


1.  $C_Q(\varphi + Q) = -S_Q(\varphi)$ и $S_Q(\varphi + Q) = C_Q(\varphi)$, что совпадает с действием матрицы четвертьоборота $J = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ ($J^2 = -I$, [поле Q(i)](../claims/26b-weierstrass-circle-and-division-free-fields.md ""));
2.  $e_Q(\varphi + 2Q) = \bigl(C_Q(\varphi + 2Q), S_Q(\varphi + 2Q)\bigr) = \bigl(-C_Q(\varphi), -S_Q(\varphi)\bigr) = -e_Q(\varphi)$, откуда $e_Q(\varphi + 2Q) + e_Q(\varphi) = (0, 0)$, а при $\varphi = 0$ имеем $e_Q(2Q) + (Q, 0) = (0, 0)$.

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
