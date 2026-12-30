# Доказательство дискретного разложения Ходжа и коммутативности с B_N

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Дискретное разложение Ходжа и сохранение секторов под прибором B_N](../claims/discrete-hodge.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/Constructive/DiscreteHodge.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/DiscreteHodge.lean)

1.  **Положительная определённость:** $\langle v, v \rangle = \sum_{i < n} v_i^2$ есть сумма неотрицательных квадратов, поэтому она равна $0$ тогда и только тогда, когда $v_i = 0$ при всех $i < n$.

2.  **Тройная ортогональность:**
    
    - $\langle d_0 \alpha, d_1^* \beta \rangle = \langle d_1 d_0 \alpha, \beta \rangle = 0$ в силу $d_1 d_0 = 0$;
    - $\langle d_0 \alpha, h \rangle = \langle \alpha, d_0^* h \rangle = 0$ в силу $d_0^* h = 0$;
    - $\langle d_1^* \beta, h \rangle = \langle \beta, d_1 h \rangle = 0$ в силу $d_1 h = 0$.

3.  **Теорема Пифагора:** раскрывая $\langle d_0 \alpha + d_1^* \beta + h, d_0 \alpha + d_1^* \beta + h \rangle$ по билинейности, все $6$ перекрёстных членов обращаются в $0$.

4.  **Лапласиан Ходжа:** $\langle \omega, d_0 d_0^* \omega + d_1^* d_1 \omega \rangle = \langle d_0^* \omega, d_0^* \omega \rangle + \langle d_1 \omega, d_1 \omega \rangle$. Если $\Delta_1 h = 0$, то сумма двух неотрицательных норм равна $0$, значит $d_0^* h = 0$ и $d_1 h = 0$. Обратно, из $d_0^* h = 0$ и $d_1 h = 0$ следует $\langle \Delta_1 h, \Delta_1 h \rangle = \langle d_0^* \Delta_1 h, d_0^* h \rangle + \langle d_1 \Delta_1 h, d_1 h \rangle = 0$, откуда $\Delta_1 h = 0$.

5.  **Сохранение секторов под $B$:** по самосопряжённости и коммутативности $\langle \alpha, d_0^* B_1 \omega \rangle = \langle d_0 \alpha, B_1 \omega \rangle = \langle B_1 d_0 \alpha, \omega \rangle = \langle d_0 B_0 \alpha, \omega \rangle = \langle \alpha, B_0 d_0^* \omega \rangle$ (аналогично для $d_1^*$). Для гармонического $h$ получаем $\langle \beta, d_1 B_1 h \rangle = \langle B_2 \beta, d_1 h \rangle = 0$ и $\langle \alpha, d_0^* B_1 h \rangle = \langle B_0 \alpha, d_0^* h \rangle = 0$. Машинная проверка: `lean/Constructive/DiscreteHodge.lean` (`0 Mathlib`, `0 Classical.choice`, `0 sorryAx`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
