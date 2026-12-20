# Вывод четырёх каналов кубооктаэдра на сферах S_k и матрицы отбора

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Четыре канала кубооктаэдра на сферах S_k ГЦК и правила отбора](../claims/fcc-four-channels-and-selection-rules.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/making-of/vol2-floors/ch03.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol2-floors/ch03.md)

1.  Для узла $(a, b, c) \in \Lambda_{\mathrm{FCC}}$ ($a \ge b \ge c \ge 0$, $a + b + c \equiv 0 \pmod 2$) на сфере $k = \max(a, (a+b+c)/2)$ возможны ровно $4$ граничных типа: $a = b = k, c = 0$ ($V$, $12$ узлов), $a = k, b + c = k, c > 0$ ($E$, $24(k-1)$), $a = k, b + c < k$ ($\square$, $6(k-1)^2$) и $a < k, a + b + c = 2k$ ($\triangle$, $4(k-1)(k-2)$), их сумма равна $10k^2 + 2 = N_{\mathrm{shell}}(k)$.
2.  Перебор $12$ сдвигов $\pm\mathbf{e}_i \pm \mathbf{e}_j \in O_2(3)$ для каждого из $4$ типов даёт значения $(d_{\mathrm{in}}, d_{\mathrm{same}}, d_{\mathrm{out}})$ и распределение $d_{\mathrm{out}}$ по типам сферы $k$, где для типа $V$ все $7$ внешних рёбер имеют $a' = k+1$ ($1V + 4E + 2\square$) и ни одно не попадает в $\triangle$.

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
