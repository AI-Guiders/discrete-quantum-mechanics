# Следствие: разрядность локального регистра ячейки m = 9 бит

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Corollary`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `6/199` · **Язык:** `ru-RU`

## Предпосылки

- [Неделимость ячейки и конечность локального регистра Z_{2^m}](02b-finite-cell-register.md)
- [Физическое происхождение уравнения Каталана и единственность d = 3](03-catalan-equation.md)

## Утверждение

Однооборотный локальный регистр ячейки без внешней памяти имеет разрядность

$$
m = d^2 = 9\text{ бит}.
$$

## Доказательство (`Text`): [Текстовое доказательство разрядности регистра m = 9](../proofs/04d-cell-register-bitwidth-text.md)

*Источник:* [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

1.  По утверждению [02b](../claims/02b-finite-cell-register.md) состояние каждой элементарной ячейки носителя $\mathcal{M}$ хранится в конечном двоичном регистре ширины $m \in \mathbb{N}_+$ бит, что задаёт фазовое кольцо размера $N_{\mathrm{ring}} = 2^m$.

2.  По теореме [03](../claims/03-catalan-equation.md) диофантово условие замыкания $1 + 2^d = d^2$ (частный случай уравнения Каталана–Михайлеску) имеет единственное решение в натуральных числах:
    
    - при $d = 1$: $1 + 2 = 3 \ne 1$;
    - при $d = 2$: $1 + 4 = 5 \ne 4$;
    - при $d = 3$: $1 + 8 = 9 = 3^2$;
    - при $d \ge 4$: показательная функция $2^d$ строго обгоняет $d^2 - 1$ (индукция: при $d = 4$ имеем $17 > 16$, и шаг $2^{d+1} = 2 \cdot 2^d \ge 2 d^2 > (d+1)^2 - 1$ при $d \ge 3$).

3.  Связь разрядности с размерностью пространства $m = d^2$ и числом граней кубооктаэдра $1 + |\triangle(d)| = 1 + 2^d$ при $d = 3$ однозначно фиксирует:
    $$m = d^2 = 1 + 2^d = 3^2 = 9, \qquad N_{\mathrm{ring}} = 2^9 = 512.$$

## Следствия

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Сверка разрядности регистра ячейки с пределом Бекенштейна: девять бит укладываются, ⌊B_V⌋ = 9](04e-cell-register-bekenstein-check.md)
- [Полное квантование фазового пространства и всех наблюдаемых в сорте M](complete-quantization-phase-space-and-observables.md)
- [Четыре физических барьера обращения причинного конуса внутренним вычислителем (невозможность демона Лапласа)](four-causal-cone-inversion-barriers-laplace-demon.md)
- [Размерности адронных мультиплетов (8, 10, 9) из инвариантов O_2(3)](hadron-multiplet-dimensions.md)
- [Расщепление масс нуклонов: древесное m_n = m_p + 2 m_e и одетое (m_n - m_p)/m_e = 81/32](neutron-mass-splitting-81-32.md)
- [Атомные номера благородных газов из инвариантов O_2(3) и 9-битного регистра](noble-gas-atomic-numbers.md)
- [Оболочечные зарядовые замыкания сверхпроводников и сплавов](../next-steps/superconductor-stoichiometric-shells.md)
- [Оператор расщепления фазового пространства Вейля–Швингера на Z_512 <-> Z_8 x Z_64](../operators/weyl-schwinger-phase-space-operator.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
