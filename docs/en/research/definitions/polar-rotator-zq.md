# Дискретный ротатор на кольце Z_4Q

!!! info "OKF / OSN Passport"
    - **Type:** `Definition` (`Definition`) · **Domain:** `foundations` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`

Пусть $Q \in \mathbb{N}_+$. **Окружность радиуса $Q$ в норме $L^1$** ($L^1$-ромб):

$$
S_{L^1}(Q) := \bigl\{(x, y) \in \mathbb{Z}^2 : |x| + |y| = Q\bigr\}.
$$

**Дискретный ротатор** $\mathbf{u}_Q : \mathbb{Z}/4Q\mathbb{Z} \to S_{L^1}(Q)$:

$$
\mathbf{u}_Q(\varphi) = \begin{pmatrix} \mathcal{C}_Q(\varphi) \\ \mathcal{S}_Q(\varphi) \end{pmatrix}, \qquad
\mathbf{u}_Q(\varphi) = \begin{pmatrix} Q - \varphi \\ \varphi \end{pmatrix} \quad (0 \le \varphi \le Q),
$$

$$
\mathbf{u}_Q(\varphi + Q) = J\,\mathbf{u}_Q(\varphi), \qquad
J = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} \in \mathrm{SL}_2(\mathbb{Z}), \qquad J^2 = -I_2.
$$

Целочисленные полярные координаты $(M, \varphi)$ на ротаторе вынесены в отдельную карточку: [целочисленные полярные координаты](integer-polar-coordinates.md).

## Dependents

- [Постоянный разностный вронскиан на Z_4Q и формула Ньютона–Лейбница](../claims/26a-constant-wronskian-and-newton-leibniz.md)
- [Голономия встречных волн Кэли–Вейерштрасса на Z_4q, поток вронскиана Коши–Римана и минимум энергии Парсеваля](../claims/cayley-weierstrass-counterwave-holonomy-and-parseval-minimum.md)
- [Дискретная экспонента Эйлера и тождество e^{i pi} + 1 = 0 на L^1-окружности](../claims/discrete-euler-identity.md)
- [Рациональные двусторонние вилки для числа pi на ротаторе](../claims/rational-pi-brackets.md)
- [Точная группа поворотов зависит от записи регистра](../claims/rotation-group-depends-on-record.md)
- [Окружная (пространственная) бесконечность (Q -> inf)](circumferential-infinity-q.md)
- [Целочисленные полярные координаты (M, phi) на L^1-ромбе](integer-polar-coordinates.md)
- [Проективные операторы логарифма и рациональной степени на Z_4Q](../operators/projective-log2-exp2mant-z4q.md)
- [Оператор башни разностных производных частного без полюсов D^n(f/g) = N_n / G_n](../operators/quotient-derivative-tower-operator.md)
- [Полярно-проективный оператор Вейерштрасса (M, phi) <-> [X : Y : R]](../operators/weierstrass-polar-projective-operator.md)

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
