# Дискретное разложение Ходжа и сохранение секторов под прибором B_N

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `108/199` · **Язык:** `ru-RU`
    - **Файл:** [`lean/Constructive/DiscreteHodge.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/DiscreteHodge.lean)

## Предпосылки

- [Окружная (пространственная) бесконечность (Q -> inf)](../definitions/circumferential-infinity-q.md)

На любом конечном целочисленном коцепном комплексе $C^0 \xrightarrow{d_0} C^1 \xrightarrow{d_1} C^2$ с $d_1 \circ d_0 = 0$, сопряжёнными $(d_0^*, d_1^*)$ и положительно определённым скалярным произведением `dot`:

1.  **Попарная ортогональность:** точный ($d_0 \alpha$), коточный ($d_1^* \beta$) и гармонический ($h$: $d_1 h = 0 \land d_0^* h = 0$) секторы попарно ортогональны.
2.  **Энергетическая теорема Пифагора:** $\|d_0 \alpha + d_1^* \beta + h\|^2 = \|d_0 \alpha\|^2 + \|d_1^* \beta\|^2 + \|h\|^2$.
3.  **Энергия лапласиана Ходжа $\Delta_1 = d_0 d_0^* + d_1^* d_1$:** $\langle \omega, \Delta_1 \omega \rangle = \|d_0^* \omega\|^2 + \|d_1 \omega\|^2$, откуда $\Delta_1 h = 0 \iff (d_1 h = 0 \land d_0^* h = 0)$.
4.  **Совместимость с прибором $\mathcal{B}_N$:** любой самосопряжённый оператор $(B_0, B_1, B_2)$, коммутирующий с $(d_0, d_1)$, коммутирует с $(d_0^*, d_1^*)$ на `dot`, переводит точные формы в точные и сохраняет ортогональность гармонических форм ко всем образам $d_0$ и $d_1^*$.

## Доказательство (`Text`): [Доказательство дискретного разложения Ходжа и коммутативности с B_N](../proofs/discrete-hodge-text.md)

*Lean 4:* [`lean/Constructive/DiscreteHodge.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/DiscreteHodge.lean)

1.  **Положительная определённость:** $\langle v, v \rangle = \sum_{i < n} v_i^2$ есть сумма неотрицательных квадратов, поэтому она равна $0$ тогда и только тогда, когда $v_i = 0$ при всех $i < n$.

2.  **Тройная ортогональность:**
    
    - $\langle d_0 \alpha, d_1^* \beta \rangle = \langle d_1 d_0 \alpha, \beta \rangle = 0$ в силу $d_1 d_0 = 0$;
    - $\langle d_0 \alpha, h \rangle = \langle \alpha, d_0^* h \rangle = 0$ в силу $d_0^* h = 0$;
    - $\langle d_1^* \beta, h \rangle = \langle \beta, d_1 h \rangle = 0$ в силу $d_1 h = 0$.

3.  **Теорема Пифагора:** раскрывая $\langle d_0 \alpha + d_1^* \beta + h, d_0 \alpha + d_1^* \beta + h \rangle$ по билинейности, все $6$ перекрёстных членов обращаются в $0$.

4.  **Лапласиан Ходжа:** $\langle \omega, d_0 d_0^* \omega + d_1^* d_1 \omega \rangle = \langle d_0^* \omega, d_0^* \omega \rangle + \langle d_1 \omega, d_1 \omega \rangle$. Если $\Delta_1 h = 0$, то сумма двух неотрицательных норм равна $0$, значит $d_0^* h = 0$ и $d_1 h = 0$. Обратно, из $d_0^* h = 0$ и $d_1 h = 0$ следует $\langle \Delta_1 h, \Delta_1 h \rangle = \langle d_0^* \Delta_1 h, d_0^* h \rangle + \langle d_1 \Delta_1 h, d_1 h \rangle = 0$, откуда $\Delta_1 h = 0$.

5.  **Сохранение секторов под $B$:** по самосопряжённости и коммутативности $\langle \alpha, d_0^* B_1 \omega \rangle = \langle d_0 \alpha, B_1 \omega \rangle = \langle B_1 d_0 \alpha, \omega \rangle = \langle d_0 B_0 \alpha, \omega \rangle = \langle \alpha, B_0 d_0^* \omega \rangle$ (аналогично для $d_1^*$). Для гармонического $h$ получаем $\langle \beta, d_1 B_1 h \rangle = \langle B_2 \beta, d_1 h \rangle = 0$ и $\langle \alpha, d_0^* B_1 h \rangle = \langle B_0 \alpha, d_0^* h \rangle = 0$. Машинная проверка: `lean/Constructive/DiscreteHodge.lean` (`0 Mathlib`, `0 Classical.choice`, `0 sorryAx`).

## Следствия

- [Теория измерений (двусортная: прибор B_N в M и классический предел в T)](../theories/measurement-theory.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
