# Текстовое доказательство отсутствия внешнего наблюдателя

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `foundations` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Отсутствие внешнего наблюдателя (замкнутость природы по взаимодействиям)](../claims/01-no-external-observer.md)
    - **Proof kind:** `Text`
    - **File:** [`books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex)

1.  Пусть совокупная физическая природа $\mathfrak{U}$ определена как множество всех физически взаимодействующих подсистем (замкнутый по взаимодействиям граф).
2.  Предположим, что существует некоторая внешняя сущность $\mathcal{E}_{\mathrm{ext}}$, способная наблюдать систему (считывать её состояние) или воздействовать на её эволюцию. Любой такой обмен информацией представляет собой физическое причинное взаимодействие, следовательно, $\mathcal{E}_{\mathrm{ext}} \in \mathfrak{U}$ вопреки допущению «вне $\mathfrak{U}$».
3.  Напротив, если $\mathcal{E}_{\mathrm{ext}}$ не вступает в физическое взаимодействие с $\mathfrak{U}$, она лежит в ядре проекции $\ker\Pi$. В силу кограничной нильпотентности разностных операторов на решётке:
   
       $$
       D_1 D_0 = 0, \qquad D_2 D_1 = 0,
       $$
   
       любая степень свободы из $\ker\Pi$ даёт тождественно нулевой вклад во все наблюдаемые физические потоки.


Следовательно, описание системы обязано строиться строго изнутри $\mathfrak{U}$, без обращения к внешнему наблюдателю или внешнему оракулу.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
