# Вывод канального потолка удержания возбуждений на Этаже 1

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Канальный потолок времени удержания возбуждений на Этаже 1](../claims/floor1-excitation-channel-lifetime-ceiling.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/making-of/vol2-floors/ch03.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol2-floors/ch03.md)

При максимальном фазовом запасе $\Phi_{\mathrm{Pauli}} = 256$ ([11b](../claims/11b-a6-pauli-ceiling-mixing.md "")) и пороге сброса $\Delta\varphi_{\mathrm{disc}} = 41$ ([11c](../claims/11c-a8-heisenberg-deadband-41.md "")) доля выходных связей узла сферы $k \ge 2$ равна $d_{\mathrm{out}} / 12$ ([четыре канала](../claims/fcc-four-channels-and-selection-rules.md "")), откуда потолок числа тактов удержания равен $\lceil \frac{12}{d_{\mathrm{out}}} \cdot \frac{256}{41} \rceil$, что при $d_{\mathrm{out}} \in \{7, 5, 4, 3\}$ даёт $\{11, 15, 19, 25\}$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
