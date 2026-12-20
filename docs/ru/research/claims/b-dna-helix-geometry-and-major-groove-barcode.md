# Геометрия двойной спирали B-ДНК и обратимость штрихкода большой бороздки

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Hypothesis`) · **Домен:** `genetics` · **Сорт:** `M->T` · **Статус:** `draft` · **Порядок в DAG:** `96/190` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [B-DNA (`Q10859466`)](https://www.wikidata.org/wiki/Q10859466)

## Предпосылки

- [Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](07b-cuboctahedron-spheres-and-surface.md)
- [Ковалентные радиусы первых трёх периодов и кратных связей](covalent-radii-periods-1-to-3.md)
- [Двухбитный регистр основания и октеты Румера на Z_4 / Z_16](../definitions/z4-base-register-and-rumer-octets.md)

1.  **Геометрия двойной спирали B-ДНК:** через ковалентный радиус водорода $r_{\mathrm{cov}}(\mathrm{H}) = \kappa\,a_0 \approx 0{,}37418\text{ \AA}$ ([ковалентные радиусы](covalent-radii-periods-1-to-3.md "")) и сферы $O_2(3)$ ([07b](07b-cuboctahedron-spheres-and-surface.md "")) вертикальный шаг стекинга, число пар на виток, гликозидный поперечник и диаметр спирали равны:


$$
h_{\mathrm{stack}} = \mathrm{mod\_bits}(3)\,\kappa a_0 = 9\,\kappa a_0 \approx 3{,}368\text{ \AA}, \qquad
n_{\mathrm{turn}} = |O_2(3)| - 2 = 10\text{ п.н./виток},
$$


$$
R(\mathrm{C1'\text{--}C1'}) = \bigl(1 + d_{\mathrm{in}}(\square)\,d_{\mathrm{out}}(V)\bigr)\kappa a_0 = 29\,\kappa a_0 \approx 10{,}851\text{ \AA}, \qquad
D_{\mathrm{DNA}} = \bigl(S_2(3) + |O_2(3)|\bigr)\kappa a_0 = 54\,\kappa a_0 \approx 20{,}21\text{ \AA}.
$$


2.  **Штрихкод большой бороздки и обратимый чтец со страховкой рамки:** на тыльном торце пар Уотсона–Крика выставлен четырёхслотовый штрихкод $\mathrm{A\text{--}T} \to [-,+,-,M]$, $\mathrm{T\text{--}A} \to [M,-,+,-]$, $\mathrm{G\text{--}C} \to [-,-,+,0]$, $\mathrm{C\text{--}G} \to [0,+,-,-]$; безветвевой синтез белкового чтеца ($\mathrm{T}\mapsto\mathrm{Ala}$, $\mathrm{C}\mapsto\mathrm{Glu}$, $\mathrm{A}\mapsto\mathrm{Gln}$, $\mathrm{G}\mapsto\mathrm{Arg}$) удовлетворяет $\mathrm{read} \circ \mathrm{synth} = \mathrm{id}_{\mathbb{Z}_4}$, а упаковка третьей позиции трёхсвязевым основанием ($b_3 \equiv 1 \pmod 2$, $\mathrm{C}/\mathrm{G}$) исключает внефазовые старт-кодоны на всех стыках.


## Открытый шаг (причина статуса `draft`)

Обратимость кодирования в $\mathbb{Z}_4$ и защита рамки считывания доказаны формально, однако геометрические множители $9, 29, 54$ перед $r_{\mathrm{cov}}(\mathrm{H})$ пока заданы комбинаторно: требуется вывести их из векторной суммы ковалентных радиусов $\mathrm{C, N, O, P}$ и равновесных углов дезоксирибозофосфатного остова на решётке $O_2(3)$.

## Доказательство (`Benchmark`): [Сверка геометрических параметров B-ДНК с рентгеноструктурными данными](../proofs/b-dna-helix-geometry-and-major-groove-barcode-benchmark.md)

*Источник:* [`docs/ru/books/book1-monograph/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch07.md)

*Погрешность / мера согласия:* 0.01% (C1'-C1'), 0.4%-0.9% (h_stack), 1.0% (D_DNA)

Сверка безпараметрических размеров B-ДНК ($r_{\mathrm{cov}}(\mathrm{H}) = 0{,}37418\text{ \AA}$) с кристаллографическими эталонами:


-  расстояние $\mathrm{C1'\text{--}C1'}$: $29\,r_{\mathrm{cov}}(\mathrm{H}) = 10{,}851\text{ \AA}$ против экспериментального $10{,}85\text{ \AA}$ ($+0{,}01\%$);
-  осевой шаг стекинга $h_{\mathrm{stack}}$: $9\,r_{\mathrm{cov}}(\mathrm{H}) = 3{,}368\text{ \AA}$ против $3{,}38\text{–}3{,}40\text{ \AA}$ ($-0{,}36\%\ldots-0{,}95\%$);
-  внешний диаметр спирали $D_{\mathrm{DNA}}$: $54\,r_{\mathrm{cov}}(\mathrm{H}) = 20{,}21\text{ \AA}$ против $20{,}0\text{ \AA}$ ($+1{,}0\%$);
-  число пар оснований на виток в растворе и волокне B-ДНК: $10$ ($10{,}0\text{–}10{,}5\text{ п.н./виток}$).

## Доказательство (`Machine`): [Формальная верификация обратимости чтеца большой бороздки и защиты рамки в Lean 4](../proofs/b-dna-helix-geometry-and-major-groove-barcode-lean4.md)

*Lean 4:* [`lean/MtCarrier/OntogenyMutagenesis.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/OntogenyMutagenesis.lean) · `inverse_phenotype_to_genome_compiler_operator`

## Доказательство (`Text`): [Вывод размеров B-ДНК и обратимости чтеца большой бороздки](../proofs/b-dna-helix-geometry-and-major-groove-barcode-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch07.md)

1.  Подстановка $r_{\mathrm{cov}}(\mathrm{H}) = a_0/\sqrt{2} \approx 0{,}37418\text{ \AA}$ ([ковалентные радиусы](../claims/covalent-radii-periods-1-to-3.md "")) в инварианты $\mathrm{mod\_bits}(3) = 9$, $1 + 4 \cdot 7 = 29$ и $S_2(3) + S_1(3) = 42 + 12 = 54$ даёт $h_{\mathrm{stack}} = 3{,}368\text{ \AA}$, $R(\mathrm{C1'\text{--}C1'}) = 10{,}851\text{ \AA}$ и $D_{\mathrm{DNA}} = 20{,}21\text{ \AA}$ при $n_{\mathrm{turn}} = 12 - 2 = 10\text{ п.н./виток}$.
2.  Четыре пары оснований различаются упорядоченным набором доноров/акцепторов и метильного шипа в большой бороздке, поэтому сопоставление вилок водородных связей $\mathrm{T}(0)\mapsto\mathrm{Ala}(3)$, $\mathrm{C}(1)\mapsto\mathrm{Glu}(19)$, $\mathrm{A}(2)\mapsto\mathrm{Gln}(15)$, $\mathrm{G}(3)\mapsto\mathrm{Arg}(2)$ на смещениях $6, 9, 12$ петли цинкового пальца ($12$ остатков при шаге $\mathrm{Cys}_2\text{--}\mathrm{His}_1 = N_\varphi = 13$) инъективно и имеет точный левый обратный `grooveReadOp`.
3.  Для возникновения внефазового старт-кодона `AUG` на сдвиге рамки $+1$ или $+2$ предшествующий триплет обязан оканчиваться на `A` или `AU`; фиксация нечётного младшего бита третьей позиции ($b_3 \in \{\mathrm{C}, \mathrm{G}\}$) делает оба случая невозможными (`Теоремы 7.2(1), 7.3(3)` в `book1-monograph/ch07.md`).

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
