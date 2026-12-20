# Доказательство изотропного конуса и жорданова семейства в SL_2(Z)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Изотропный дискриминантный конус и жордановы образующие в SL_2(Z)](../claims/27a-sl2z-isotropic-cone-and-jordan-triptych.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`books/book5-mathematics/ru/ch03.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch03.tex)

Выражая элементы матрицы $\widetilde{P}$ через полуслед $\tau = \frac{1}{2}\operatorname{Tr}\widetilde{P}$ и координаты $(X, Y, T)$, получаем:


$$
\det\widetilde{P} = (\tau + X)(\tau - X) - (Y + T)(Y - T) = \tau^2 - X^2 - Y^2 + T^2 = 1,
$$


что равносильно $\tau^2 - 1 = X^2 + Y^2 - T^2$. Для образующей $N_0$ прямое умножение даёт $N_0^2 = 0$ и $\operatorname{Tr}(N_0) = 0$, откуда $\det(\mp I_2 + k N_0) = (\mp 1)^2 = 1$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
