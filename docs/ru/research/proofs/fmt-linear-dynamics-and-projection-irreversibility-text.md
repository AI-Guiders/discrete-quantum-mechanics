# Вывод линейной динамики ФМТ и вырождения прообраза 5184^(N^3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `model-theory` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Линейная динамика ФМТ в классе P и необратимость макропроекции](../claims/fmt-linear-dynamics-and-projection-irreversibility.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/books/book1-monograph/ch10.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch10.md)

1.  На каждом такте в каждом узле $x$ выполняется фиксированное число локальных операций по $12$ соседям $O_2(3)$, не зависящее от объёма $V$ и числа тактов $N$, что даёт $T_{\mathrm{sim}}(V, N) = O(V \cdot N)$.
2.  При нулевом отклике ворот на слое $\mathcal{T}$ прибор не различает $K_P = 64$ значений младших бит и $2\Delta\varphi_{\mathrm{disc}} - 1 = 81$ подпороговых сдвигов фазы от $-40$ до $+40$, что даёт $64 \cdot 81 = 5184$ неразличимых микросостояний на ячейку и $\ge 5184^{N^3}$ прообразов в кубе усреднения $N^3$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ФМТ]: Физическая машина Тьюринга
