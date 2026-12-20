# Вывод замка делимости Гейзенберга на d = 3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Замок делимости Гейзенберга на d = 3](../claims/heisenberg-divisibility-lock-d3.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)

1.  При $d = 3$: $N_{\mathrm{ring}}(3) = 512$, $N_\varphi(3) = 13$, $|\triangle(3)| = 8$, откуда сумма равна $512 + 13 + 8 = 533 = 13 \cdot 41$, делится нацело с частным $\Delta\varphi_{\mathrm{disc}}(3) = 41$.
2.  Для $d \in \{2, 4, 5, 6, 7\}$ остаток $(2^{d^2} + 1 + 2d(d-1) + 2^d) \bmod (1 + 2d(d-1))$ отличен от нуля. Следовательно, на $2 \le d \le 7$ условие эквивалентно $d = 3$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
