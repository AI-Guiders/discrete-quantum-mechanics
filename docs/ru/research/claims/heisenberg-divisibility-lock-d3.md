# Замок делимости Гейзенберга на d = 3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `99/136` · **Язык:** `ru-RU`

## Предпосылки

- [Физическое происхождение уравнения Каталана и единственность d = 3](03-catalan-equation.md)
- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)

Для $d \in \{2,\dots,7\}$ с $N_{\mathrm{ring}}(d) = 2^{d^2}$, $N_\varphi(d) = 1 + 2d(d-1)$ и $|\triangle(d)| = 2^d$:


$$
N_\varphi(d) \mid \bigl(N_{\mathrm{ring}}(d) + N_\varphi(d) + |\triangle(d)|\bigr) \quad\Longleftrightarrow\quad d = 3,
$$


причём при $d = 3$ частное равно порогу дискретности $\Delta\varphi_{\mathrm{disc}}(3) = 41$.

## Доказательство (`Machine`): [Формальная верификация замка делимости Гейзенберга на d = 3 в Lean 4](../proofs/heisenberg-divisibility-lock-d3-lean4.md)

*Lean 4:* [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean) · `heisenberg_divisibility_lock_unique_d3_up_to_8, heisenberg_divisibility_d3`

## Доказательство (`Text`): [Вывод замка делимости Гейзенберга на d = 3](../proofs/heisenberg-divisibility-lock-d3-text.md)

*Lean 4:* [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)

1.  При $d = 3$: $N_{\mathrm{ring}}(3) = 512$, $N_\varphi(3) = 13$, $|\triangle(3)| = 8$, откуда сумма равна $512 + 13 + 8 = 533 = 13 \cdot 41$, делится нацело с частным $\Delta\varphi_{\mathrm{disc}}(3) = 41$.
2.  Для $d \in \{2, 4, 5, 6, 7\}$ остаток $(2^{d^2} + 1 + 2d(d-1) + 2^d) \bmod (1 + 2d(d-1))$ отличен от нуля. Следовательно, на $2 \le d \le 7$ условие эквивалентно $d = 3$.

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
