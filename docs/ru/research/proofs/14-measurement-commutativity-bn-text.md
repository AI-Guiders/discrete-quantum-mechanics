# Текстовое доказательство коммутативности макроизмерения B_N

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `model-theory` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [14. Точная коммутативность оператора измерения B_N при конечном N >= 1](../claims/14-measurement-commutativity-bn.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. Оператор $\mathcal{B}_N[F]\,(x) = \sum_{y \in \Lambda_{\mathrm{FCC}}} W_N(x-y)\,F(y)$ является линейной конечной свёрткой с постоянными рациональными коэффициентами $W_N(z) = 12^{-2N} w_z$ ($w_z \in \mathbb{Z}_{\ge 0}$), не зависящими ни от $x$, ни от $t$.
2. Поскольку кограницы $d_0, d_1, d_2$ и шаг $\Delta_t$ также линейны и трансляционно-инвариантны на $\Lambda_{\mathrm{FCC}}$, конечная сумма по $y$ точно перестановочна с ними: $\mathcal{B}_N \circ d_k = d_k \circ \mathcal{B}_N$ и $\mathcal{B}_N \circ \Delta_t = \Delta_t \circ \mathcal{B}_N$.
3. Применение $\mathcal{B}_N$ к целочисленным тождествам [12a](../claims/12a-a10-flux-quantization.md) даёт точное сохранение монопольной свободы и закона Фарадея при любом $N \ge 1$, а положительность весов $W_N \ge 0$ ($\sum W_N = 1$) сохраняет строгую положительность знаменателя $D \ge 8192 > 0$.
