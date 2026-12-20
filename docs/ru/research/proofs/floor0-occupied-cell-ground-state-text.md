# Вывод основного состояния занятой ячейки (n_E = 0 при b = 1)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Основное состояние занятой ячейки (n_E = 0 при b = 1 и |n| = 1)](../claims/floor0-occupied-cell-ground-state.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/making-of/vol2-floors/ch02.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol2-floors/ch02.md)

Из устойчивости вихря $n = \pm 1$ ([12b](../claims/12b-a11-vortex-stability.md "")) следует наличие ненулевого топологического заряда на контуре и занятость центрального узла ($b = 1$). После релаксации надпороговых возбуждений ([16a](../claims/16a-floor0-energy-ladder-ne.md "")) оставшийся фазовый дефект на ядре лежит строго ниже порога $41$ ($|\Delta\varphi|_{\mathrm{core}} < 41$), откуда $n_E = \lfloor |\Phi|/41 \rfloor = 0$ при устойчивой спинорной оси $SU(2)$ ([09c](../claims/09c-a4-spinor-coherence.md "")).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
