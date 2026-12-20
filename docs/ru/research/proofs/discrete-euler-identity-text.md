# Вывод дискретной экспоненты и тождества Эйлера на S_{L^1}(Q)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `math` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Дискретная экспонента Эйлера и тождество e^{i pi} + 1 = 0 на L^1-окружности](../claims/discrete-euler-identity.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/RotatorQuadratureCarrier.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/RotatorQuadratureCarrier.lean)

Из определения дискретного ротатора ([определение](../definitions/polar-rotator-zq.md "")) $S_Q(\varphi) = C_Q(\varphi - Q)$ и антипериодичности $C_Q(\varphi + 2Q) = -C_Q(\varphi)$:


1.  $C_Q(\varphi + Q) = -S_Q(\varphi)$ и $S_Q(\varphi + Q) = C_Q(\varphi)$, что совпадает с действием матрицы четвертьоборота $J = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ ($J^2 = -I$, [поле Q(i)](../claims/26b-weierstrass-circle-and-division-free-fields.md ""));
2.  $e_Q(\varphi + 2Q) = \bigl(C_Q(\varphi + 2Q), S_Q(\varphi + 2Q)\bigr) = \bigl(-C_Q(\varphi), -S_Q(\varphi)\bigr) = -e_Q(\varphi)$, откуда $e_Q(\varphi + 2Q) + e_Q(\varphi) = (0, 0)$, а при $\varphi = 0$ имеем $e_Q(2Q) + (Q, 0) = (0, 0)$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
