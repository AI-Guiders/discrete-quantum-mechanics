# 2026-12-19: Почему проваливается лобовая дискретизация и откуда берётся конечный регистр

!!! info "OKF / OSN Passport"
    - **Type:** `Note` (`Observation`) · **Status:** `stable` · **Language:** `ru-RU`
    - **File:** [`book/sources/chapters/00-axiom-rationale.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/00-axiom-rationale.tex)

## Prerequisites

- [Отсутствие внешнего наблюдателя (замкнутость природы по взаимодействиям)](../claims/01-no-external-observer.md)
- [Отсутствие внешней памяти у физической природы](../claims/02a-no-external-memory.md)
- [Неделимость ячейки и конечность локального регистра Z_{2^m}](../claims/02b-finite-cell-register.md)
- [Обратимость и двухтактовость локальной эволюции](../claims/02c-reversible-two-step-evolution.md)

Идея ядра началась не с попытки «оцифровать» готовые уравнения Максвелла или Шрёдингера на кубической сетке. Такая лобовая дискретизация сразу упирается в три тупика: численную диссипацию, потерю вращательной изотропии по осям и скрытое предположение, будто в каждой точке пространства хранится вещественное число с бесконечной разрядностью.


Когда мы убрали из картины внешний компьютер с бесконечной памятью и внешнего наблюдателя вне системы ([01](../claims/01-no-external-observer.md ""), [02a](../claims/02a-no-external-memory.md "")), правило оказалось жёстким: локальный узел обязан обходиться конечным регистром $\mathbb{Z}_{2^m}$ ([02b](../claims/02b-finite-cell-register.md "")), а шаг эволюции — быть обратимой биекцией без резервуара сброса ([02c](../claims/02c-reversible-two-step-evolution.md "")).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
