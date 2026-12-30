# Доказательство безлогарифмовой адиабаты и условия Фробениуса в 3D

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Безлогарифмовый вывод адиабаты P^f V^(f+2) = const и условие Фробениуса в 3D](../claims/adiabat-isoprocess-and-frobenius.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/Constructive/AdiabatIsoProcess.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/AdiabatIsoProcess.lean)

1.  Возводя вириал $2U = f P V$ в степень $f$ и умножая обе части на $V^2$, получаем $2^f (V^2 U^f) = f^f P^f V^{f+2}$. Подстановка $V^2 U^f = C_0$ даёт $f^f (P^f V^{f+2}) = 2^f C_0$. Частные случаи $f = 3, 5, 6$ получаются прямой подстановкой ($3^3 = 27, 2^3 = 8$; $5^5 = 3125, 2^5 = 32$; $6^6 = 46656, 2^6 = 64$).
2.  При $p, q \ge 1$ раскрытие $P^{q-1} V^{p-1} (q V\,dP + p P\,dV)$ даёт $q P^{q-1} V^p\,dP + p P^q V^{p-1}\,dV = d(P^q V^p)$.
3.  Для $\omega = T \nabla f$ и $\operatorname{curl} \omega = \nabla T \times \nabla f$ смешанное произведение $T (\nabla f \cdot (\nabla T \times \nabla f)) = 0$ (два равных вектора $\nabla f$). Для $(1, 0, 0) \cdot (1, 0, 0) = 1 \ne 0$. Машинная проверка: `lean/Constructive/AdiabatIsoProcess.lean` (`0 Mathlib`, `0 Classical.choice`, `0 sorryAx`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
