# Безлогарифмовый вывод адиабаты P^f V^(f+2) = const и условие Фробениуса в 3D

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `82/201` · **Язык:** `ru-RU`
    - **Файл:** [`lean/Constructive/AdiabatIsoProcess.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/AdiabatIsoProcess.lean)

Без обращения к логарифмам, вещественным степеням и $\mathbb{R}$:

1.  **Адиабата как главный идеал:** для любого $f \in \mathbb{N}$ из сохранения микросостояний $V^2 U^f = C_0$ и вириала $2U = f P V$ следует
    $$f^f \bigl(P^f V^{f+2}\bigr) = 2^f C_0.$$
    В частности:
    
    - $f = 3$ ($\gamma = 5/3$): $27 P^3 V^5 = 8 C_0$;
    - $f = 5$ ($\gamma = 7/5$): $3125 P^5 V^7 = 32 C_0$;
    - $f = 6$ ($\gamma = 4/3$): $46656 P^6 V^8 = 64 C_0$.

2.  **Полиномиальный интегрирующий множитель:** для любых $p, q \ge 1$ множитель $P^{q-1} V^{p-1}$ переводит пфаффову форму $q V\,dP + p P\,dV$ в полный полиномиальный дифференциал $d(P^q V^p)$.

3.  **Интегрируемость Фробениуса в 3D:** для любой перемасштабированной формы $\omega = T \nabla f$ ($\operatorname{curl} \omega = \nabla T \times \nabla f$) выполняется $\omega \cdot \operatorname{curl}\omega = 0$ тождественно; для контактной формы $(1, 0, y)$ с $\operatorname{curl} = (1, 0, 0)$ имеем $\omega \cdot \operatorname{curl}\omega = 1 \ne 0$.

## Доказательство (`Text`): [Доказательство безлогарифмовой адиабаты и условия Фробениуса в 3D](../proofs/adiabat-isoprocess-and-frobenius-text.md)

*Lean 4:* [`lean/Constructive/AdiabatIsoProcess.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/AdiabatIsoProcess.lean)

1.  Возводя вириал $2U = f P V$ в степень $f$ и умножая обе части на $V^2$, получаем $2^f (V^2 U^f) = f^f P^f V^{f+2}$. Подстановка $V^2 U^f = C_0$ даёт $f^f (P^f V^{f+2}) = 2^f C_0$. Частные случаи $f = 3, 5, 6$ получаются прямой подстановкой ($3^3 = 27, 2^3 = 8$; $5^5 = 3125, 2^5 = 32$; $6^6 = 46656, 2^6 = 64$).
2.  При $p, q \ge 1$ раскрытие $P^{q-1} V^{p-1} (q V\,dP + p P\,dV)$ даёт $q P^{q-1} V^p\,dP + p P^q V^{p-1}\,dV = d(P^q V^p)$.
3.  Для $\omega = T \nabla f$ и $\operatorname{curl} \omega = \nabla T \times \nabla f$ смешанное произведение $T (\nabla f \cdot (\nabla T \times \nabla f)) = 0$ (два равных вектора $\nabla f$). Для $(1, 0, 0) \cdot (1, 0, 0) = 1 \ne 0$. Машинная проверка: `lean/Constructive/AdiabatIsoProcess.lean` (`0 Mathlib`, `0 Classical.choice`, `0 sorryAx`).

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
