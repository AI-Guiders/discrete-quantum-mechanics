# Текстовое доказательство конечности локального регистра Z_{2^m}

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Неделимость ячейки и конечность локального регистра Z_{2^m}](../claims/02b-finite-cell-register.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex)

1.  Запись произвольного $x \in \mathbb{R}$ требует актуально бесконечной последовательности независимых двоичных разрядов $\{b_k\}_{k=1}^\infty$.
2.  Хранение и обновление этого бесконечного хвоста разрядов требовало бы либо (а) бесконечной матрёшки физически независимых подъячеек внутри $\mathcal{S}_{\mathrm{cell}}$, либо (б) выноса разрядов во внешнее хранилище за пределами $\mathfrak{U}$.
3.  Вариант (а) исключён постулатом неделимости $\mathcal{S}_{\mathrm{cell}}$; вариант (б) исключён теоремой [02a](../claims/02a-no-external-memory.md ""). Следовательно, регистр ячейки конечен ($N = 2^m$ состояний на $\mathbb{Z}_{2^m}$).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
