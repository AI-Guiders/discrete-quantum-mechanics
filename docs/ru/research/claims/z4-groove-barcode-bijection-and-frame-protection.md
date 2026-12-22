# Биективность четырёхслотового оператора чтения-синтеза на Z_4 и защита стыков кодонов от внефазового старта

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `genetics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `180/181` · **Язык:** `ru-RU`

## Предпосылки

- [Физическое происхождение уравнения Каталана и единственность d = 3](03-catalan-equation.md)
- [Двухбитный регистр основания и октеты Румера на Z_4 / Z_16](../definitions/z4-base-register-and-rumer-octets.md)
- [Операторное замыкание 21 смыслового класса кода Румера на второй сфере S_2(3) = 42](rumer-21-classes-second-shell-catalan-equivalence.md)

На двухбитном регистре оснований $\mathbb{Z}_4$ (`0 = U/T`, `1 = C`, `2 = A`, `3 = G`, [регистр $\mathbb{Z}_4$](../definitions/z4-base-register-and-rumer-octets.md)) и пространстве $21$ смыслового класса кода ([замыкание 21 класса Румера](rumer-21-classes-second-shell-catalan-equivalence.md)) при $d = 3$ ([03](03-catalan-equation.md)) выполняются точные операторные тождества:

1.  **Точная обратимость операторов синтеза и чтения на $\mathbb{Z}_4$:** безветвевой оператор `grooveSynthOp` ($0 \mapsto 3$, $1 \mapsto 19$, $2 \mapsto 15$, $3 \mapsto 2$) и оператор распознавания `grooveReadOp` удовлетворяют для каждого $b \in \mathbb{Z}_4$:
    
    $$
    \mathrm{grooveSynthOp}(3, b) < 21, \qquad \mathrm{grooveReadOp}\bigl(3, \mathrm{grooveSynthOp}(3, b)\bigr) = b.
    $$

2.  **Обратимость по 20 кодирующим классам и защита рамки на всех $20 \times 20 = 400$ стыках:** канонический кодировщик `aminoAcidToTripletCodonOp`, выбирающий для каждого из $20$ аминокислотных классов триплет с нечётным младшим битом третьей позиции ($b_3 \bmod 2 = 1$, т.е. $b_3 \in \{1, 3\}$), является точным правым обратным к `tripletCodonToAminoAcidOp`, а на конкатенации любой пары таких триплетов $(b_1 b_2 b_3)(b_4 b_5 b_6)$ ни сдвиг рамки $+1$ $(b_2, b_3, b_4)$, ни сдвиг рамки $+2$ $(b_3, b_4, b_5)$ не образует старт-триплет `ATG` $ = (2, 0, 3)$.

## Доказательство (`Machine`): [Формальная верификация обратимости чтеца большой бороздки и защиты рамки в Lean 4](../proofs/b-dna-helix-geometry-and-major-groove-barcode-lean4.md)

*Lean 4:* [`lean/MtCarrier/OntogenyMutagenesis.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/OntogenyMutagenesis.lean) · `inverse_phenotype_to_genome_compiler_operator`

## Доказательство (`Text`): [Конечная проверка инверсии grooveReadOp(grooveSynthOp(b)) = b и отсутствия внефазового (2, 0, 3)](../proofs/z4-groove-barcode-bijection-and-frame-protection-text.md)

*Lean 4:* [`lean/MtCarrier/MendeleevPeriodicTable.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MendeleevPeriodicTable.lean)

1.  Четыре образа $\mathrm{grooveSynthOp}(3, b) \in \{3, 19, 15, 2\} \subset \{0, \dots, 20\}$ попарно различны, поэтому индикаторная сумма `grooveReadOp` восстанавливает $b$ на всех $b \in \{0, 1, 2, 3\}$.
2.  Старт-триплет в $\mathbb{Z}_4^3$ имеет вид $(2, 0, 3)$. Для появления $(2, 0, 3)$ при сдвиге $+1$ $(b_2, b_3, b_4) = (2, 0, 3)$ требуется $b_3 = 0$, а при сдвиге $+2$ $(b_3, b_4, b_5) = (2, 0, 3)$ требуется $b_3 = 2$. Поскольку в каноническом наборе из $20$ триплетов выполнено $b_3 \in \{1, 3\}$ ($b_3 \bmod 2 = 1$), оба условия невозможны ни на одной из $20 \times 20 = 400$ пар (`OntogenyMutagenesis.lean` и `MendeleevPeriodicTable.lean`).

## Следствия

- [Геометрия двойной спирали B-ДНК и обратимость штрихкода большой бороздки](../next-steps/b-dna-helix-geometry-and-major-groove-barcode.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
