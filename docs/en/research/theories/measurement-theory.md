# Теория измерений (двусортная: прибор B_N в M и классический предел в T)

!!! info "OKF / OSN Passport"
    - **Type:** `Theory` (`Theory`) · **Domain:** `model-theory` · **Sort:** `M->T` · **Status:** `stable` · **Language:** `ru-RU`
    - **Precondition `{P}`:** Конечная целочисленная решётка O_2(3), самосопряжённое ядро B_N = K^(2N) (N >= 1) в сорте M; переход к T при N >> 1
    - **Postcondition `{Q}`:** Точная коммутативность с d_0, d_1, d_2, Delta_t, сохранение секторов Ходжа, инвариантное ядро ker K и монотонность потери по апертуре N

## Prerequisites

- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)
- [Точная коммутативность оператора измерения B_N при конечном N >= 1](../claims/14-measurement-commutativity-bn.md)
- [Спектральная необратимость B_N и пятичастная классификация обратного оператора](../claims/14b-measurement-bn-inverse-decomposition.md)
- [Проективная теория обращения сжимающих операторов и вронскиан потери по апертуре](../claims/projective-measurement-inverse.md)
- [Дискретное разложение Ходжа и сохранение секторов под прибором B_N](../claims/discrete-hodge.md)
- [Конструктивная эргодическая оценка Чезаро на конечном окне и запрет глобальной транзитивности](../claims/finite-ergodic-cesaro.md)
- [Линейная динамика ФМТ в классе P и необратимость макропроекции](../claims/fmt-linear-dynamics-and-projection-irreversibility.md)
- [Окружная (пространственная) бесконечность (Q -> inf)](../definitions/circumferential-infinity-q.md)
- [Осевая (временная) бесконечность (T -> inf)](../definitions/axial-infinity-t.md)

**Теория измерений** в двусортной системе Мальцева — это **одна** теория с двумя сортами: классическая теория измерений сорта $\mathcal{T}$ возникает как макроскопический предел ($N \gg 1$) точного дискретного оператора $\mathcal{B}_N = \mathcal{K}^{2N}$ сорта $\mathcal{M}$.

- **Сорт $\mathcal{M}$ (точный дискретный прибор, без вероятностей и без $\mathbb{R}$):**
    
    - $\mathcal{B}_N$ — самосопряжённое неотрицательное сжатие с рациональными весами на $O_2(3)$ ([оператор $\mathcal{B}_N$](../operators/measurement-operator-bn.md)), точно коммутирующее с $d_0, d_1, d_2, \Delta_t$ ([14](../claims/14-measurement-commutativity-bn.md)) и сохраняющее все три сектора Ходжа ([дискретный Ходж](../claims/discrete-hodge.md));
    - инвариантное ядро $\ker \mathcal{B}_N = \ker \mathcal{K}$ не зависит от $N \ge 1$ ([14b](../claims/14b-measurement-bn-inverse-decomposition.md)), в $\mathbb{P}^1(\mathbb{Z})$ инволюция $\iota([w:d]) = [d:w]$ отправляет ядро в полюс $[1:0]$, а вронскиан потери $-W(L, D)(n) \ge 0$ монотонен по апертуре ([проективная теория обращения](../claims/projective-measurement-inverse.md));
    - временное усреднение подчиняется конечной оценке Чезаро $O(1/T)$ ([конечные средние Чезаро](../claims/finite-ergodic-cesaro.md)), а число неразличимых микросостояний в кубе $N^3$ равно $\ge 5184^{N^3}$ ([необратимость проекции](../claims/fmt-linear-dynamics-and-projection-irreversibility.md)).

- **Сорт $\mathcal{T}$ (классическая теория измерений, предел $N \gg 1$):**
    
    - гауссово ядро апертуры $\exp(-2N|k|^2/3)$ с погрешностью $O(N^{-1})$, непрерывные производные, вероятностное прочтение детерминированного счёта состояний (например, $81/512$) и некорректная обратная задача деконволюции (устойчивое обращение через Тихонова / Винера вместо усиления шума $9^N$).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
