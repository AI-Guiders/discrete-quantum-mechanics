# Операторное замыкание 21 смыслового класса кода Румера на второй сфере S_2(3) = 42

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `genetics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `169/171` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [генетический код (`Q180618`)](https://www.wikidata.org/wiki/Q180618)

## Предпосылки

- [Физическое происхождение уравнения Каталана и единственность d = 3](03-catalan-equation.md)
- [Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](07b-cuboctahedron-spheres-and-surface.md)
- [Двухбитный регистр основания и октеты Румера на Z_4 / Z_16](../definitions/z4-base-register-and-rumer-octets.md)
- [Водородно-стекинговый порог устойчивости динуклеотидного стебля и линейное разделение октетов Румера](codon-stem-hbond-stability-and-rumer-threshold.md)

При выполнении замка Каталана $1 + 2^d = d^2$, имеющего единственное решение $d = 3$ ([уравнение Каталана](03-catalan-equation.md)), операторы кодонного пространства, разбиения Румера, делителя водородной связи и второй координационной сферы кубооктаэдра ([07b](07b-cuboctahedron-spheres-and-surface.md)) связаны точными операторными тождествами:

1.  На двухбитном регистре оснований $\mathbb{Z}_4$ ([регистр $\mathbb{Z}_4$ и октеты Румера](../definitions/z4-base-register-and-rumer-octets.md)) мощность пространства триплетов совпадает с мантиссой амплитуды ячейки:
    
    $$
    \Omega_{\mathrm{codon}}(3) = d_{\mathrm{in}}(\square)^3 = 4^3 = 64 = K_P(3).
    $$

2.  В каноническом генетическом коде (NCBI-1) разбиение Румера ([порог устойчивости стебля](codon-stem-hbond-stability-and-rumer-threshold.md)) выделяет $|\triangle(3)| = 8$ нерасщеплённых четырёхкодонных семейных классов Октета I и $N_\varphi(3) = |O_2(3)| + 1 = 13$ расщеплённых классов Октета II ($12$ специализированных аминокислот и $1$ терминальный класс `Stop`), давая в сумме $21$ смысловой класс:
    
    $$
    |\triangle(3)| + N_\varphi(3) = 8 + 13 = 21.
    $$

3.  Удвоенное число смысловых классов $(c_0/c)^2\bigl(|\triangle(d)| + N_\varphi(d)\bigr)$ при $d = 3$ тождественно равно мощности второй координационной сферы кубооктаэдра $S_2(3) = 42$ и связано с делителем водородной связи $N_{\mathrm{HB}}(3) = K_P(3) - 1 = 63$:
    
    $$
    2\bigl(|\triangle(3)| + N_\varphi(3)\bigr) = 2 \cdot 21 = 42 = S_2(3), \qquad 2\,N_{\mathrm{HB}}(3) = 3\,S_2(3) = 126.
    $$

## Доказательство (`Machine`): [Формальная верификация операторного замыкания 21 класса Румера на S_2(3) = 42 в Lean 4](../proofs/rumer-21-classes-second-shell-catalan-equivalence-lean4.md)

*Lean 4:* [`lean/MtCarrier/OntogenyMutagenesis.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/OntogenyMutagenesis.lean) · `closed_form_organism_genesis_in_environment_operator`

## Доказательство (`Text`): [Вывод разбиения 8 + 13 = 21 и операторных тождеств второй сферы S_2(3) = 42](../proofs/rumer-21-classes-second-shell-catalan-equivalence-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch07.md)

1.  По теореме Каталана–Михэйлеску ([03](../claims/03-catalan-equation.md), `catalan_lock_iff_d3` в `Spec.lean`) уравнение $1 + 2^d = d^2$ на $\mathbb{N}$ имеет единственное решение $d = 3$.
2.  Подстановка $d = 3$ даёт $d_{\mathrm{in}}(\square)^3 = 4^3 = 64 = 2^{9-3} = K_P(3)$, $|\triangle(3)| = 2^3 = 8$, $|O_2(3)| = 2 \cdot 3 \cdot 2 = 12$, $N_\varphi(3) = 1 + 12 = 13$, $(c_0/c)^2 = d - 1 = 2$, $S_2(3) = 10 \cdot 2^2 + 2 = 42$ и $N_{\mathrm{HB}}(3) = 64 - 1 = 63$.
3.  В таблице канонического кода NCBI-1 $8$ стеблей Октета I не расщеплены по 3-й позиции ($8$ семейных классов), а $8$ стеблей Октета II расщеплены по 3-й позиции на $12$ аминокислотных классов и $1$ класс `Stop` (`UAA, UAG, UGA`), откуда $8 + 13 = 21$, $2 \cdot 21 = 42 = S_2(3)$ и $2 \cdot 63 = 126 = 3 \cdot 42$ (`Теорема 7.2(3)` Книги 1, `Теорема 4.3(ii)` Тома 6 и `OntogenyMutagenesis.lean`).

## Следствия

- [Биективность четырёхслотового оператора чтения-синтеза на Z_4 и защита стыков кодонов от внефазового старта](z4-groove-barcode-bijection-and-frame-protection.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
