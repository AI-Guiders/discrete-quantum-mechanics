# Текстовое доказательство обратимости и двухтактовости эволюции

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Обратимость и двухтактовость локальной эволюции](../claims/02c-reversible-two-step-evolution.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex)

1.  В силу [02b](../claims/02b-finite-cell-register.md "") число состояний ячейки конечно. Необратимое схлопывание двух различных состояний в одно требует стирания минимум одного бита информации.
2.  По [02a](../claims/02a-no-external-memory.md "") внешнего резервуара для сброса стёртых битов не существует; следовательно, шаг эволюции является биекцией на пространстве состояний и точно обратим во времени.
3.  Поскольку состояние одного такта фиксирует лишь текущую фазу, для задания скорости (разности фаз) без обращения к внешней памяти необходимы и достаточны два последовательных такта $(t - 1, t)$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
