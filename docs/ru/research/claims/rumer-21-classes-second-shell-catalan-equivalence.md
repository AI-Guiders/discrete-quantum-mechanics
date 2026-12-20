# Эквивалентность Каталана для замыкания 21 смыслового класса Румера на второй сфере S_2(3) = 42

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Hypothesis`) · **Домен:** `genetics` · **Сорт:** `M` · **Статус:** `draft` · **Порядок в DAG:** `162/189` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [генетический код (`Q180618`)](https://www.wikidata.org/wiki/Q180618)

## Предпосылки

- [Физическое происхождение уравнения Каталана и единственность d = 3](03-catalan-equation.md)
- [Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](07b-cuboctahedron-spheres-and-surface.md)
- [Двухбитный регистр основания и октеты Румера на Z_4 / Z_16](../definitions/z4-base-register-and-rumer-octets.md)

1.  На двухбитном регистре оснований $\mathbb{Z}_4$ пространство кодонных триплетов длины $d = 3$ совпадает с мантиссой амплитуды ячейки: $\Omega_{\mathrm{codon}}(3) = d_{\mathrm{in}}(\square)^3 = 4^3 = 64 = K_P(3)$.
2.  Разбиение Румера расщепляет код на $|\triangle(3)| = 8$ четырёхкратно вырожденных семейных аминокислот (Октет I) и $N_\varphi(3) = |O_2(3)| + 1 = 13$ классов одетого ядра (Октет II: $12$ специализированных аминокислот и $1$ класс обрыва цепи `Stop`), давая в сумме $21$ смысловой класс:


$$
|\triangle(3)| + N_\varphi(3) = 8 + 13 = 21 = \frac{S_2(3)}{2} = \frac{N_{\mathrm{HB}}(3)}{d}.
$$


3.  Условие замыкания спиновых пар этих классов на второй координационной сфере $(c_0/c)^2\,(|\triangle(d)| + N_\varphi(d)) = S_2(d)$ выполняется тогда и только тогда, когда выполняется замок Каталана $1 + 2^d = d^2$ ($d = 3$).


## Открытый шаг (причина статуса `draft`)

Само арифметическое равенство $2(|\triangle(d)| + N_\varphi(d)) = S_{d-1}(d)$ при $d = 3$ верифицировано в Lean 4, но остаётся вывести физический механизм молекулярного распознавания тРНК/аминоацил-тРНК-синтетаз, который отображает $21$ смысловой класс кода именно в $21$ спиновую пару второй сферы $S_2(3) = 42$.

## Доказательство (`Machine`): [Формальная верификация замыкания 21 класса Румера на S_2(3) = 42 в Lean 4](../proofs/rumer-21-classes-second-shell-catalan-equivalence-lean4.md)

*Lean 4:* [`lean/MtCarrier/OntogenyMutagenesis.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/OntogenyMutagenesis.lean) · `closed_form_organism_genesis_in_environment_operator`

## Доказательство (`Text`): [Вывод разбиения 8 + 13 = 21 и эквивалентности Каталана для второй сферы S_2(d)](../proofs/rumer-21-classes-second-shell-catalan-equivalence-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch07.md)

1.  Для произвольного $d \ge 2$ имеем $|\triangle(d)| = 2^d$, $|O_2(d)| = 2d(d-1)$, $N_\varphi(d) = 1 + 2d(d-1)$ и целочисленный множитель $(c_0/c)^2 = d - 1$.
2.  Подстановка $k = d - 1$ в формулу координационной сферы `cuboctShellSizeOp` даёт $S_{d-1}(d) = \bigl(2d(d-1) - (d-1)\bigr)(d-1)^2 + (d-1) = (d-1)\bigl((2d-1)(d-1)^2 + 1\bigr)$.
3.  Сокращая общий положительный множитель $(d - 1)$ в равенстве $(d - 1)\bigl(2^d + 1 + 2d(d - 1)\bigr) = S_{d-1}(d)$, получаем:


$$
1 + 2^d = (2d - 1)(d - 1)^2 + 1 - 2d(d - 1) = (d - 1)(2d^2 - 5d + 1) + 1.
$$


При $d = 3$ обе части равны $9 = 3^2$ ($2 \cdot (8 + 13) = 42 = S_2(3)$), тогда как при $d = 2$ имеем $9 \ne 4$ и при $d = 4$ — $17 \cdot 3 \ne 192$ (`Теорема 7.2(3)` и `OntogenyMutagenesis.lean`).

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
