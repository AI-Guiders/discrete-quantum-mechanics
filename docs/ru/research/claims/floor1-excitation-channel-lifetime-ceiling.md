# Канальный потолок времени удержания возбуждений на Этаже 1

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `109/189` · **Язык:** `ru-RU`

## Предпосылки

- [Четыре канала кубооктаэдра на сферах S_k ГЦК и правила отбора](fcc-four-channels-and-selection-rules.md)
- [Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md)
- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)

На заполненной решётке $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$ одноузловое возбуждение на координационной сфере $k \ge 2$ с полуоборотом Паули $\Phi_{\mathrm{Pauli}} = 256$ и порогом $\Delta\varphi_{\mathrm{disc}} = 41$ сбрасывает избыток во внешнюю ванну через долю связей $d_{\mathrm{out}} / 12$, что даёт канальный потолок удержания:


$$
n_{\mathrm{ticks}}^{\max}(d_{\mathrm{out}})
= \left\lceil \frac{12}{d_{\mathrm{out}}} \cdot \frac{256}{41} \right\rceil
= \begin{cases}
11, & V\ (d_{\mathrm{out}} = 7), \\
15, & E\ (d_{\mathrm{out}} = 5), \\
19, & \square\ (d_{\mathrm{out}} = 4), \\
25, & \triangle\ (d_{\mathrm{out}} = 3).
\end{cases}
$$

## Доказательство (`Text`): [Вывод канального потолка удержания возбуждений на Этаже 1](../proofs/floor1-excitation-channel-lifetime-ceiling-text.md)

*Источник:* [`docs/ru/making-of/vol2-floors/ch03.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol2-floors/ch03.md)

При максимальном фазовом запасе $\Phi_{\mathrm{Pauli}} = 256$ ([11b](../claims/11b-a6-pauli-ceiling-mixing.md "")) и пороге сброса $\Delta\varphi_{\mathrm{disc}} = 41$ ([11c](../claims/11c-a8-heisenberg-deadband-41.md "")) доля выходных связей узла сферы $k \ge 2$ равна $d_{\mathrm{out}} / 12$ ([четыре канала](../claims/fcc-four-channels-and-selection-rules.md "")), откуда потолок числа тактов удержания равен $\lceil \frac{12}{d_{\mathrm{out}}} \cdot \frac{256}{41} \rceil$, что при $d_{\mathrm{out}} \in \{7, 5, 4, 3\}$ даёт $\{11, 15, 19, 25\}$.

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
