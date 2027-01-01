# Линейная динамика ФМТ в классе P и необратимость макропроекции

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Theorem`) · **Domain:** `model-theory` · **Sort:** `M->T` · **Status:** `stable` · **DAG order:** `153/201` · **Language:** `ru-RU`

## Prerequisites

- [Функциональная полнота Поста на Z/512Z, редукция 3-SAT и ветвление 7^T](post-completeness-and-3sat-channel-branching.md)
- [Полное квантование фазового пространства и всех наблюдаемых в сорте M](complete-quantization-phase-space-and-observables.md)
- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)

В Физической машине Тьюринга (ФМТ) на носителе $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$ (в отличие от Абстрактной машины Тьюринга АМТ с внешней бесконечной лентой):

1.  **Класс $P$ прямой динамики:** на полном $72$-битном двухтактовом регистре $B_2(3)$ и прямой, и обратный шаги Верле требуют константного числа локальных операций на узел, поэтому симуляция области объёма $V$ за $N$ тактов имеет сложность:

$$
T_{\mathrm{sim}}(V, N) = O(V \cdot N);
$$

2.  **Односторонность макропроекции $\mathcal{M} \to \mathcal{T}$:** из-за усечения мантиссы ($K_P = 64$), мёртвой зоны ($2\Delta\varphi_{\mathrm{disc}} - 1 = 81$) и усреднения $\mathcal{B}_N$ каждая ячейка склеивает $64 \cdot 81 = 5184 = 72^2$ микросостояний, давая прообраз мощности

$$
\bigl|\mathcal{B}_N^{-1}(Y)\bigr| \ge 5184^{N^3},
$$

вследствие чего однозначное обращение макропроекции в ФМТ невозможно теоретико-информационно.

## Proof (`Text`): [Вывод линейной динамики ФМТ и вырождения прообраза 5184^(N^3)](../proofs/fmt-linear-dynamics-and-projection-irreversibility-text.md)

*Source:* [`docs/ru/books/book1-monograph/ch10.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch10.md)

1.  На каждом такте в каждом узле $x$ выполняется фиксированное число локальных операций по $12$ соседям $O_2(3)$, не зависящее от объёма $V$ и числа тактов $N$, что даёт $T_{\mathrm{sim}}(V, N) = O(V \cdot N)$.
2.  При нулевом отклике ворот на слое $\mathcal{T}$ прибор не различает $K_P = 64$ значений младших бит и $2\Delta\varphi_{\mathrm{disc}} - 1 = 81$ подпороговых сдвигов фазы от $-40$ до $+40$, что даёт $64 \cdot 81 = 5184$ неразличимых микросостояний на ячейку и $\ge 5184^{N^3}$ прообразов в кубе усреднения $N^3$.

## Dependents

- [Четыре физических барьера обращения причинного конуса внутренним вычислителем (невозможность демона Лапласа)](four-causal-cone-inversion-barriers-laplace-demon.md)
- [Барьер естественных доказательств (Razborov–Rudich)](../definitions/natural-proofs-barrier.md)
- [Теория измерений (двусортная: прибор B_N в M и классический предел в T)](../theories/measurement-theory.md)

*[DAG]: Directed Acyclic Graph
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
